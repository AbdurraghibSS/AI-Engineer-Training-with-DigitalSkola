"""UI Streamlit: percakapan suara dengan asisten hitung (STT -> agent LangGraph + tools -> TTS)."""

import pandas as pd
import streamlit as st

import agent as A
import speech as S

st.set_page_config(page_title="Asisten Hitung Suara", page_icon="🧮", layout="centered")


@st.cache_resource(show_spinner="Memuat model STT (faster-whisper) + TTS (Piper)...")
def get_assistant() -> S.VoiceAssistant:
    return S.VoiceAssistant()


va = get_assistant()

with st.sidebar:
    st.header("⚙️ Pengaturan")
    autoplay = st.toggle("Putar jawaban otomatis", value=True)
    roundtrip = st.toggle(
        "Verifikasi audio jawaban",
        value=True,
        help="Transkrip ulang suara jawaban lalu bandingkan dengan teksnya (+±1.5 detik).",
    )
    if st.button("🔄 Mulai percakapan baru", width="stretch"):
        for k in ("turns", "history", "lang"):
            st.session_state.pop(k, None)
    st.divider()
    st.caption(
        f"**STT**: faster-whisper `{S.WHISPER_MODEL}` (int8)  \n"
        f"**Agent**: LangGraph + `{A.MODEL_NAME}`  \n"
        f"**Tools**: {', '.join(A.tools_by_name)}  \n"
        f"**TTS**: Piper (`id_ID-news_tts`, `en_US-lessac`)  \n"
        f"**Gerbang input**: {S.MIN_SEC}–{S.MAX_SEC:.0f} s · RMS ≥ {S.MIN_RMS_DBFS:.0f} dBFS · "
        f"bahasa ≥ {S.MIN_LID_PROB} · no-speech ≤ {S.MAX_NO_SPEECH} · keyakinan ≥ {S.MIN_ASR_CONF}"
    )
    if not A.ENABLED:
        st.warning("LLM_API_KEY belum diisi: asisten hanya bisa menyapa. Jalankan dengan `--env-file .env`.")

st.title("🧮 Asisten Hitung Suara")
st.caption("Bicara (🎙️) atau ketik dalam Bahasa Indonesia / Inggris. Contoh: *“berapa 15 persen dari 250 ribu?”*, lalu *“kalau 20 persen?”*")

# Percakapan baru: asisten menyapa lebih dulu
if "turns" not in st.session_state:
    greet = va.greet()
    st.session_state.turns = [greet]
    st.session_state.history = [A.greeting_message(greet.reply)]
    st.session_state.lang = "id"


def user_bubble(t: S.Turn) -> None:
    with st.chat_message("user"):
        if t.kind == "audio":
            st.markdown(t.transcript or "_(tidak ada ucapan yang dikenali)_")
            if t.input_audio:
                st.audio(t.input_audio)
            with st.expander("🔍 STT: hasil antara"):
                if t.audio:
                    st.dataframe(pd.DataFrame([t.audio]), width="stretch", hide_index=True)
                if t.lid:
                    st.markdown(f"**Deteksi bahasa** · Indonesia `{t.lid['id']}` · Inggris `{t.lid['en']}`")
                    st.bar_chart(pd.Series(t.lid["top5"], name="probabilitas"), horizontal=True, height=160)
                if t.segments:
                    st.markdown(f"**Segmen VAD** · keyakinan transkrip `{t.asr_conf}` (ambang {S.MIN_ASR_CONF})")
                    st.dataframe(pd.DataFrame(t.segments), width="stretch", hide_index=True)
                if t.timings:
                    st.caption("Waktu (detik): " + " · ".join(f"{k} {v}" for k, v in t.timings.items() if k in ("lid", "stt")))
        else:
            st.markdown(t.transcript)


def assistant_bubble(t: S.Turn, latest: bool) -> None:
    with st.chat_message("assistant"):
        if t.status == "rejected":
            st.warning(f"{t.reply}\n\n⚙️ _{t.message}_", icon="🙉")
        else:
            st.markdown(t.reply)
        if t.speech is not None:
            st.audio(t.speech_wav(), format="audio/wav", autoplay=autoplay and latest)
        for w in t.warnings:
            st.caption(f"⚠️ {w}")
        if t.kind != "greeting" and t.status == "ok":
            with st.expander("🔍 Agent & TTS: hasil antara"):
                if t.agent:
                    st.markdown(
                        f"**Agent LangGraph** · {t.agent['llm_calls']} panggilan LLM"
                        + (" · **menolak** (di luar cakupan)" if t.agent["refused"] else "")
                    )
                    if t.agent["trace"]:
                        st.dataframe(pd.DataFrame(t.agent["trace"]), width="stretch", hide_index=True)
                    else:
                        st.caption("Tidak ada tool yang dipanggil.")
                if t.spoken != t.reply:
                    st.markdown("**Teks yang dibacakan** (angka → kata)")
                    st.code(t.spoken, language=None)
                if t.roundtrip is not None:
                    st.markdown(f"**Verifikasi** · kemiripan `{t.roundtrip_sim}` (ambang {S.MIN_ROUNDTRIP})")
                    st.code(t.roundtrip, language=None)
                st.caption("Waktu (detik): " + " · ".join(f"{k} {v}" for k, v in t.timings.items() if k not in ("lid", "stt")))


turns = st.session_state.turns
for i, t in enumerate(turns):
    if t.kind != "greeting":
        user_bubble(t)
    assistant_bubble(t, latest=i == len(turns) - 1)

msg = st.chat_input("Ketik pertanyaan, atau tekan 🎙️ untuk bicara...", accept_audio=True)
if msg and (msg.audio or msg.text.strip()):
    with st.spinner("Mendengarkan & menghitung..."):
        turn, st.session_state.history = va.respond(
            st.session_state.history,
            audio=msg.audio.getvalue() if msg.audio else None,
            text=None if msg.audio else msg.text,
            roundtrip=roundtrip,
            last_lang=st.session_state.lang,
        )
    st.session_state.lang = turn.lang
    turns.append(turn)
    st.rerun()
