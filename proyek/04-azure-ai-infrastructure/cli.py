"""Jalankan satu percakapan dari terminal (tanpa UI), cocok untuk tes yang bisa diulang.

Setiap argumen = satu giliran pengguna, berurutan, dengan riwayat yang dibawa:
file audio (WAV/FLAC/OGG) diproses lewat STT, selain itu dianggap pesan ketikan.

    python cli.py samples/*.wav --out outputs/
    python cli.py "berapa 12 kali 8?" "kalau dibagi 3?"
    docker run --rm -v "$PWD/rekaman:/data" --env-file .env <image> python cli.py /data/*.wav --out /data/out
"""

import argparse
import json
from pathlib import Path

from speech import VoiceAssistant, Turn


def show(turn: Turn, title: str) -> None:
    print(f"=== {title}")
    if turn.kind == "audio":
        a = turn.audio
        if a:
            print(f"  audio      : {a['duration_sec']} s, {a['rms_dbfs']} dBFS, clipping {a['clipped_pct']}%")
        if turn.lid:
            print(f"  bahasa     : top-5 {turn.lid['top5']}")
        if turn.segments:
            ns = max(s["no_speech"] for s in turn.segments)
            print(f"  segmen VAD : {len(turn.segments)} (max P(no speech) {ns})")
    if turn.transcript is not None:
        label = "transkrip " if turn.kind == "audio" else "ketikan   "
        conf = f" (keyakinan {turn.asr_conf})" if turn.asr_conf is not None else ""
        print(f"  {label} : [{turn.lang}] {turn.transcript!r}{conf}")
    if turn.status == "rejected":
        print(f"  ❌ DITOLAK  : {turn.reason} — {turn.message}")
    if turn.agent:
        for c in turn.agent["trace"]:
            print(f"  tool       : {c['tool']}({c['args']}) -> {c.get('result')}")
        print(f"  llm_calls  : {turn.agent['llm_calls']}" + (" (MENOLAK: di luar cakupan)" if turn.agent["refused"] else ""))
    print(f"  asisten    : {turn.reply!r}")
    if turn.spoken and turn.spoken != turn.reply:
        print(f"  dibacakan  : {turn.spoken!r}")
    if turn.roundtrip is not None:
        print(f"  round-trip : {turn.roundtrip!r} (kemiripan {turn.roundtrip_sim})")
    for w in turn.warnings:
        print(f"  ⚠️  {w}")
    print(f"  waktu (s)  : {turn.timings}\n")


def main() -> None:
    ap = argparse.ArgumentParser(description="Asisten hitung suara: STT -> agent LangGraph + tools -> TTS")
    ap.add_argument("inputs", nargs="+", help="file audio atau teks, satu per giliran")
    ap.add_argument("--out", type=Path, default=Path("outputs"), help="folder audio jawaban + report.json")
    ap.add_argument("--fresh", action="store_true", help="kosongkan riwayat di setiap giliran")
    ap.add_argument("--no-roundtrip", action="store_true", help="lewati verifikasi audio jawaban")
    args = ap.parse_args()

    print("Memuat model STT + TTS...", flush=True)
    va = VoiceAssistant()
    print(f"Siap dalam {va.load_sec} s\n")
    args.out.mkdir(parents=True, exist_ok=True)

    greet = va.greet()
    show(greet, "sapaan pembuka")
    (args.out / "00_sapaan.wav").write_bytes(greet.speech_wav())

    import agent

    fresh = [agent.greeting_message(greet.reply)]
    history, lang, report = list(fresh), "id", []
    for i, item in enumerate(args.inputs, 1):
        path = Path(item)
        audio = path if path.is_file() else None
        turn, history = va.respond(
            list(fresh) if args.fresh else history,
            audio=audio,
            text=None if audio else item,
            roundtrip=not args.no_roundtrip,
            last_lang=lang,
        )
        lang = turn.lang
        name = path.stem if audio else f"{i:02d}_teks"
        show(turn, path.name if audio else f"ketikan: {item}")
        (args.out / f"{name}.jawaban.wav").write_bytes(turn.speech_wav())
        report.append({"input": item, **turn.summary()})

    (args.out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"Laporan: {args.out / 'report.json'}")


if __name__ == "__main__":
    main()
