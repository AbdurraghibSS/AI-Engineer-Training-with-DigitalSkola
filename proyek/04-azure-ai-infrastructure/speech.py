"""Asisten hitung suara (percakapan): STT -> agent LangGraph + tools -> TTS.

Satu giliran percakapan:
  audio -> 1. cek audio (durasi, volume)
        -> 2. deteksi bahasa + VAD (faster-whisper)
        -> 3. transkrip + keyakinan (faster-whisper)
        -> 4. agent LangGraph dengan riwayat percakapan + tool hitung (agent.py)
        -> 5. teks jawaban -> suara (Piper)
        -> 6. verifikasi: transkrip ulang audio jawaban, bandingkan dengan teksnya

Setiap langkah menyimpan hasil antara di `Turn` supaya bisa diperiksa. Kalau audio tidak
layak (hening, bising, bahasa lain, transkrip ragu), asisten tidak menebak: ia menjawab
dengan suara "maaf, bisa diulang?" dan alasan teknisnya ditampilkan.
"""

from __future__ import annotations

import difflib
import io
import os
import re
import time
from dataclasses import dataclass, field
from math import gcd
from pathlib import Path

import numpy as np
import soundfile as sf
from num2words import num2words
from scipy.signal import resample_poly

SR = 16_000  # Whisper bekerja di 16 kHz mono

WHISPER_MODEL = os.getenv("WHISPER_MODEL", "small")
PIPER_VOICES = {
    "id": os.getenv("PIPER_VOICE_ID", "id/id_ID/news_tts/medium/id_ID-news_tts-medium"),
    "en": os.getenv("PIPER_VOICE_EN", "en/en_US/lessac/medium/en_US-lessac-medium"),
}
CPU_THREADS = int(os.getenv("CPU_THREADS", min(os.cpu_count() or 4, 8)))

# Ambang batas, dikalibrasi dari sampel uji (lihat README). Bisa diubah lewat env.
MIN_SEC = 0.5
MAX_SEC = 30.0
MIN_RMS_DBFS = float(os.getenv("MIN_RMS_DBFS", -45))  # lebih pelan = hening
MIN_LID_PROB = float(os.getenv("MIN_LID_PROB", 0.5))  # keyakinan bahasa (id+ms digabung)
MAX_NO_SPEECH = float(os.getenv("MAX_NO_SPEECH", 0.6))  # P(no speech) rata-rata segmen
MIN_ASR_CONF = float(os.getenv("MIN_ASR_CONF", 0.4))  # exp(rata-rata log-prob token)
MIN_ROUNDTRIP = float(os.getenv("MIN_ROUNDTRIP", 0.7))  # kemiripan teks jawaban vs audio jawaban

# Whisper sering tertukar Indonesia <-> Melayu, jadi "ms" dihitung sebagai "id".
LANGS = {
    "id": {"name": "Indonesia", "whisper": ("id", "ms")},
    "en": {"name": "Inggris", "whisper": ("en",)},
}

GREETING = {
    "id": "Halo! Saya asisten hitung suara. Saya bisa bantu hitung persen, diskon, pembagian, "
    "sampai konversi satuan. Mau hitung apa hari ini?",
    "en": "Hello! I'm a voice calculator assistant. I can help with percentages, discounts, "
    "division, and unit conversions. What would you like to calculate?",
}

# Alasan teknis (ditampilkan) dan kalimat singkat yang diucapkan asisten saat menolak.
REASONS = {
    "too_short": "Audio terlalu pendek (< {min:.1f} detik).",
    "too_long": "Audio terlalu panjang (> {max:.0f} detik).",
    "silent": "Audio terlalu pelan/hening ({rms:.0f} dBFS).",
    "no_speech": "Tidak terdeteksi ucapan (VAD kosong atau P(no speech) = {p:.2f}). Kemungkinan hanya bising.",
    "unsupported_language": "Bahasa terdeteksi: {lang} ({p:.0%}). Asisten hanya mengerti Indonesia & Inggris.",
    "uncertain_language": "Bahasa tidak bisa dipastikan (Indonesia {pid:.0%}, Inggris {pen:.0%}).",
    "low_confidence": "Transkrip tidak meyakinkan (keyakinan {c:.2f} < {t:.2f}).",
    "empty": "Tidak ada kata yang bisa ditranskripsi.",
    "agent_unavailable": "LLM_API_KEY belum diisi (jalankan container dengan --env-file .env).",
    "agent_error": "Agent gagal dipanggil: {err}",
    "invalid_audio": "Audio tidak bisa dibaca: {err}",
}
SPOKEN_REJECT = {
    "id": {
        "default": "Maaf, suaranya kurang jelas. Bisa diulang?",
        "unsupported_language": "Maaf, saya hanya mengerti bahasa Indonesia dan bahasa Inggris.",
        "too_long": "Maaf, rekamannya terlalu panjang. Coba satu pertanyaan saja.",
        "agent_unavailable": "Maaf, otak hitung saya belum tersambung.",
        "agent_error": "Maaf, sedang ada gangguan. Coba lagi sebentar ya.",
    },
    "en": {
        "default": "Sorry, I couldn't hear that clearly. Could you say it again?",
        "unsupported_language": "Sorry, I only understand Indonesian and English.",
        "too_long": "Sorry, that recording is too long. Try one question at a time.",
        "agent_unavailable": "Sorry, my calculator brain isn't connected yet.",
        "agent_error": "Sorry, something went wrong. Please try again.",
    },
}


@dataclass
class Turn:
    kind: str = "audio"  # greeting | audio | text
    status: str = "ok"  # ok | rejected
    reason: str | None = None
    message: str | None = None  # alasan teknis penolakan
    input_audio: bytes | None = None
    audio: dict = field(default_factory=dict)
    lid: dict = field(default_factory=dict)
    lang: str = "id"
    transcript: str | None = None
    asr_conf: float | None = None
    segments: list = field(default_factory=list)
    reply: str | None = None
    spoken: str | None = None  # teks yang dibacakan (angka -> kata)
    speech: np.ndarray | None = None
    speech_sr: int = 22_050
    agent: dict | None = None  # jejak tool, jumlah panggilan LLM, menolak?
    roundtrip: str | None = None
    roundtrip_sim: float | None = None
    warnings: list = field(default_factory=list)
    timings: dict = field(default_factory=dict)

    def reject(self, reason: str, **fmt) -> "Turn":
        self.status, self.reason = "rejected", reason
        self.message = REASONS[reason].format(**fmt)
        spoken = SPOKEN_REJECT[self.lang]
        self.reply = spoken.get(reason, spoken["default"])
        return self

    def speech_wav(self) -> bytes | None:
        if self.speech is None:
            return None
        buf = io.BytesIO()
        sf.write(buf, self.speech, self.speech_sr, format="WAV", subtype="PCM_16")
        return buf.getvalue()

    def summary(self) -> dict:
        d = {k: v for k, v in self.__dict__.items() if k not in ("speech", "input_audio")}
        d["speech_sec"] = None if self.speech is None else round(len(self.speech) / self.speech_sr, 2)
        return d


# --------------------------------------------------------------------------- audio & teks


def load_audio(src: bytes | str | Path) -> np.ndarray:
    """Baca WAV/FLAC/OGG -> float32 mono 16 kHz."""
    data, sr = sf.read(io.BytesIO(src) if isinstance(src, bytes) else src, dtype="float32", always_2d=True)
    return resample(data.mean(axis=1), sr, SR)


def resample(wav: np.ndarray, sr: int, target: int) -> np.ndarray:
    if sr == target:
        return wav.astype(np.float32)
    g = gcd(sr, target)
    return resample_poly(wav, target // g, sr // g).astype(np.float32)


def _dbfs(x: np.ndarray) -> float:
    return float(20 * np.log10(np.sqrt(np.mean(x**2)) + 1e-10))


def audio_stats(wav: np.ndarray) -> dict:
    return {
        "duration_sec": round(len(wav) / SR, 2),
        "rms_dbfs": round(_dbfs(wav), 1),
        "peak": round(float(np.abs(wav).max()) if len(wav) else 0.0, 3),
        "clipped_pct": round(float(np.mean(np.abs(wav) > 0.99) * 100), 2),
    }


_SYMBOLS = {
    "id": {"%": " persen", "°C": " derajat Celsius", "°F": " derajat Fahrenheit", "Rp": " rupiah ", "×": " kali", "÷": " dibagi"},
    "en": {"%": " percent", "°C": " degrees Celsius", "°F": " degrees Fahrenheit", "Rp": " rupiah ", "×": " times", "÷": " divided by"},
}


def spoken_text(text: str, lang: str) -> str:
    """Angka & simbol -> kata, supaya TTS membacanya benar (37500 -> tiga puluh tujuh ribu lima ratus)."""

    def num(m: re.Match) -> str:
        s = m.group(0)
        if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", s):  # pemisah ribuan (37.500 / 37,500)
            s = re.sub(r"[.,]", "", s)
        s = s.replace(",", ".")
        try:
            return " " + num2words(float(s) if "." in s else int(s), lang=lang) + " "
        except (ValueError, NotImplementedError, OverflowError):
            return s

    for sym, word in _SYMBOLS[lang].items():
        text = text.replace(sym, word)
    text = re.sub(r"\d+(?:[.,]\d+)*", num, text)
    text = re.sub(r"\s+", " ", text)
    return re.sub(r"\s+([.,!?;:])", r"\1", text).strip()


def text_similarity(a: str, b: str, lang: str) -> float:
    """Kemiripan kata setelah keduanya dinormalisasi (Whisper menulis '37.500', TTS mengucap kata)."""

    def norm(s: str) -> list[str]:
        return re.sub(r"[^\w\s]", " ", spoken_text(s, lang).lower().replace("-", " ")).split()

    return round(difflib.SequenceMatcher(None, norm(a), norm(b)).ratio(), 3)


_ID_WORDS = set("berapa dari yang dan saya aku kamu kalau apa ini itu jadi bisa tolong halo terima kasih persen "
                "diskon kali bagi tambah kurang ubah ke dalam harga ribu juta ya dong nggak tidak".split())


def guess_text_lang(text: str, fallback: str = "id") -> str:
    """Bahasa untuk input ketikan (tanpa audio): heuristik kata umum Indonesia."""
    words = re.findall(r"[a-z]+", text.lower())
    if not words:
        return fallback
    return "id" if sum(w in _ID_WORDS for w in words) / len(words) >= 0.15 else "en"


# --------------------------------------------------------------------------- model


def download_models() -> None:
    """Unduh semua model ke cache HF (dipakai saat docker build supaya image siap offline)."""
    from faster_whisper.utils import download_model
    from huggingface_hub import hf_hub_download

    download_model(WHISPER_MODEL)
    for path in PIPER_VOICES.values():
        hf_hub_download("rhasspy/piper-voices", path + ".onnx")
        hf_hub_download("rhasspy/piper-voices", path + ".onnx.json")


class VoiceAssistant:
    def __init__(self):
        from faster_whisper import WhisperModel
        from huggingface_hub import hf_hub_download
        from piper_tts import PiperVoice

        t0 = time.time()
        self.whisper = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8", cpu_threads=CPU_THREADS)
        self.voices = {}
        for lang, path in PIPER_VOICES.items():
            onnx = hf_hub_download("rhasspy/piper-voices", path + ".onnx")
            hf_hub_download("rhasspy/piper-voices", path + ".onnx.json")
            self.voices[lang] = PiperVoice.load(onnx)
        self.load_sec = round(time.time() - t0, 1)

    # ---- langkah 2: bahasa (Whisper, 30 detik pertama)
    def detect_language(self, wav: np.ndarray) -> dict:
        _, _, probs = self.whisper.detect_language(wav)
        probs = dict(probs)
        top5 = {k: round(v, 4) for k, v in sorted(probs.items(), key=lambda kv: -kv[1])[:5]}
        lang_p = {lang: round(sum(probs.get(w, 0.0) for w in cfg["whisper"]), 4) for lang, cfg in LANGS.items()}
        return {"top5": top5, **lang_p}

    # ---- langkah 3: transkrip (VAD membuang bagian tanpa ucapan)
    def transcribe(self, wav: np.ndarray, lang: str) -> tuple[str, float, list[dict]]:
        segments, _ = self.whisper.transcribe(
            wav, language=lang, beam_size=5, vad_filter=True, condition_on_previous_text=False
        )
        segs = [
            {
                "start": round(s.start, 2),
                "end": round(s.end, 2),
                "text": s.text.strip(),
                "avg_logprob": round(s.avg_logprob, 3),
                "no_speech": round(s.no_speech_prob, 3),
            }
            for s in segments
        ]
        text = " ".join(s["text"] for s in segs).strip()
        if not segs:
            return "", 0.0, segs
        dur = np.array([max(s["end"] - s["start"], 0.1) for s in segs])
        conf = float(np.exp(np.average([s["avg_logprob"] for s in segs], weights=dur)))
        return text, round(conf, 3), segs

    # ---- langkah 5: suara jawaban
    def tts(self, text: str, lang: str) -> tuple[np.ndarray, int]:
        from piper_tts import SynthesisConfig

        voice = self.voices[lang]
        chunks = [c.audio_float_array for c in voice.synthesize(text, SynthesisConfig(sentence_silence=0.15))]
        wav = np.concatenate(chunks) if chunks else np.zeros(1, np.float32)
        return wav.astype(np.float32), voice.config.sample_rate

    def _speak(self, turn: Turn, roundtrip: bool) -> Turn:
        t = time.time()
        turn.spoken = spoken_text(turn.reply, turn.lang)
        turn.speech, turn.speech_sr = self.tts(turn.spoken, turn.lang)
        turn.timings["tts"] = round(time.time() - t, 2)
        if roundtrip:  # langkah 6
            t = time.time()
            turn.roundtrip, _, _ = self.transcribe(resample(turn.speech, turn.speech_sr, SR), turn.lang)
            turn.roundtrip_sim = text_similarity(turn.spoken, turn.roundtrip, turn.lang)
            turn.timings["roundtrip"] = round(time.time() - t, 2)
            if turn.roundtrip_sim < MIN_ROUNDTRIP:
                turn.warnings.append(f"Audio jawaban kurang cocok dengan teksnya (kemiripan {turn.roundtrip_sim:.2f}).")
        return turn

    def greet(self, lang: str = "id") -> Turn:
        turn = Turn(kind="greeting", lang=lang, reply=GREETING[lang])
        return self._speak(turn, roundtrip=False)

    # ---- satu giliran percakapan
    def respond(
        self,
        history: list,
        audio: bytes | str | Path | np.ndarray | None = None,
        text: str | None = None,
        roundtrip: bool = True,
        last_lang: str = "id",
    ) -> tuple[Turn, list]:
        """Proses input pengguna (audio ATAU teks). Mengembalikan giliran + riwayat agent terbaru."""
        turn = Turn(kind="text" if audio is None else "audio", lang=last_lang)
        if audio is not None:
            if not self._listen(turn, audio):
                return self._speak(turn, roundtrip=False), history
        else:
            turn.transcript = (text or "").strip()
            turn.lang = guess_text_lang(turn.transcript, last_lang)

        # langkah 4: agent LangGraph
        import agent

        t = time.time()
        if not agent.ENABLED:
            turn.reject("agent_unavailable")
            return self._speak(turn, roundtrip=False), history
        try:
            res = agent.ask(turn.transcript, turn.lang, history)
        except Exception as e:  # jaringan / kuota LLM
            turn.reject("agent_error", err=str(e)[:200])
            return self._speak(turn, roundtrip=False), history
        turn.timings["agent"] = round(time.time() - t, 2)
        turn.reply = res["reply"]
        turn.agent = {k: res[k] for k in ("trace", "llm_calls", "refused")}
        return self._speak(turn, roundtrip), res["messages"]

    def _listen(self, turn: Turn, audio) -> bool:
        """Langkah 1-3. False = ditolak (alasan di turn)."""
        t = time.time()
        try:
            if isinstance(audio, np.ndarray):
                wav = audio
            else:
                turn.input_audio = audio if isinstance(audio, bytes) else Path(audio).read_bytes()
                wav = load_audio(turn.input_audio)
        except Exception as e:  # file rusak / format tidak didukung
            turn.reject("invalid_audio", err=str(e)[:200])
            return False
        turn.audio = s = audio_stats(wav)
        if s["clipped_pct"] > 1:
            turn.warnings.append(f"Audio clipping {s['clipped_pct']}%: suara pecah, transkrip bisa kurang akurat.")
        if s["rms_dbfs"] < MIN_RMS_DBFS:
            return not turn.reject("silent", rms=s["rms_dbfs"])
        if s["duration_sec"] < MIN_SEC:
            return not turn.reject("too_short", min=MIN_SEC)
        if s["duration_sec"] > MAX_SEC:
            return not turn.reject("too_long", max=MAX_SEC)

        turn.lid = lid = self.detect_language(wav)
        turn.timings["lid"] = round(time.time() - t, 2)
        top_lang, top_p = next(iter(lid["top5"].items()))
        supported = {w for cfg in LANGS.values() for w in cfg["whisper"]}
        guess = max(LANGS, key=lambda k: lid[k])
        if top_lang not in supported and top_p >= 0.5:
            return not turn.reject("unsupported_language", lang=top_lang, p=top_p)

        # Bahasa tebakan baru dipakai setelah semua gerbang lolos; penolakan memakai bahasa percakapan.
        t = time.time()
        turn.transcript, turn.asr_conf, turn.segments = self.transcribe(wav, guess)
        turn.timings["stt"] = round(time.time() - t, 2)
        if not turn.segments:  # VAD tidak menemukan ucapan
            return not turn.reject("no_speech", p=1.0)
        no_speech = float(np.mean([seg["no_speech"] for seg in turn.segments]))
        if no_speech > MAX_NO_SPEECH:
            return not turn.reject("no_speech", p=no_speech)
        if lid[guess] < MIN_LID_PROB:
            return not turn.reject("uncertain_language", pid=lid["id"], pen=lid["en"])
        if not re.search(r"\w", turn.transcript):
            return not turn.reject("empty")
        if turn.asr_conf < MIN_ASR_CONF:
            return not turn.reject("low_confidence", c=turn.asr_conf, t=MIN_ASR_CONF)
        turn.lang = guess
        return True
