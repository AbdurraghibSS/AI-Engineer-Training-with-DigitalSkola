<div align="center">

<sub><a href="../../">🏠 Beranda · <i>Home</i></a> &nbsp;·&nbsp; <a href="../">🗂️ Proyek · <i>Projects</i></a></sub>

# 🧮 Project 4 — Asisten Hitung Suara di Docker Hub

<img src="https://img.shields.io/badge/Project-4%20%2F%204-8A2BE2?style=for-the-badge" alt="Project"/> <img src="https://img.shields.io/badge/Sesi-20-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/faster--whisper-FF6F00?style=flat-square" alt="faster-whisper"/> <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph"/> <img src="https://img.shields.io/badge/Piper%20TTS-4B8BBE?style=flat-square" alt="Piper TTS"/> <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"/> <img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker Hub"/>

</div>

---

<div align="justify">

## 📌 Ringkasan · *Overview*

<i>Mini Project 4</i>, opsi C (<i>Speech Assistant</i>): asisten suara **percakapan** untuk perhitungan sehari-hari dan konversi satuan. Asisten menyapa lebih dulu, mendengarkan pertanyaan lisan (Indonesia/Inggris), lalu agent **LangGraph** menghitung dengan **tool** dan menjawab kembali dengan suara. Konteks diingat, jadi pertanyaan lanjutan seperti *"kalau diskonnya 20 persen?"* bisa dijawab. Hasilnya dipublikasikan sebagai image Docker publik yang membawa modelnya sendiri.<br>
*A conversational voice calculator: it greets first, listens (Indonesian/English), a LangGraph agent computes with tools, and it answers by voice while remembering context. Published as a self-contained public Docker image.*

📚 Materi sesi · *Session notes*: [Sesi 20](../../sesi-20-project-4-azure-ai-infrastructure/) · 🐳 **Docker Hub**: [abdurraghib/asisten-hitung-suara](https://hub.docker.com/r/abdurraghib/asisten-hitung-suara) · 📄 **Laporan**: [PDF](Mini%20Project%204%20-%20Asisten%20Hitung%20Suara.pdf)

```mermaid
flowchart LR
    A[🎙️ Suara / ketikan] --> B[1 · Cek audio<br/>durasi · RMS]
    B --> C[2 · Deteksi bahasa<br/>Whisper LID]
    C --> D[3 · Transkrip<br/>faster-whisper + VAD]
    D --> E[4 · Agent LangGraph<br/>llm_call ⇄ tool_node<br/>+ riwayat percakapan]
    E --> F[5 · TTS<br/>angka → kata · Piper]
    F --> G[6 · Verifikasi<br/>transkrip ulang jawaban]
    G --> H[🔊 Jawaban]
    B & C & D -.->|gagal| X[🙉 'Maaf, bisa diulang?' + alasan]
```

## 🎯 Scope

- **Dalam scope**: tambah, kurang, kali, bagi, persen, pangkat/akar, diskon dan pertanyaan lanjutan dari konteks, konversi satuan (panjang, massa, volume, suhu), serta sapaan dan pertanyaan tentang kemampuan asisten. Bahasa Indonesia & Inggris dideteksi otomatis.
- **Ditolak dengan sopan**: pertanyaan pengetahuan umum/berita/opini, bahasa lain, audio hening/terlalu pendek/hanya derau, dan transkrip dengan keyakinan rendah.

## ✨ Fitur · *Features*

- **Percakapan suara**: satu kolom chat untuk bicara (🎙️) atau mengetik. Asisten membuka percakapan dengan sapaan bersuara.
- **Gerbang input sebelum agent**: RMS < −45 dBFS, durasi di luar 0,5–30 detik, bahasa selain id/en, VAD tanpa segmen ucapan, P(no speech) > 0,6, atau keyakinan transkrip < 0,4 → asisten menjawab "maaf, bisa diulang?" dan alasan teknisnya ditampilkan.
- **Agent LangGraph** dengan pola yang sama seperti `agentic-backend` sesi 20 (`llm_call` → `should_continue` → `tool_node`), ditambah riwayat 8 giliran terakhir. Setiap angka wajib berasal dari tool.
- **Angka dibacakan dengan benar**: `37500` → "tiga puluh tujuh ribu lima ratus" (num2words) sebelum TTS.
- **Verifikasi audio jawaban**: suara jawaban ditranskripsi ulang dan dibandingkan dengan teksnya.
- **Hasil antara bisa diperiksa** di setiap bubble chat (deteksi bahasa, segmen VAD, keyakinan, jejak tool, verifikasi) dan di `report.json` dari CLI.
- **Ringan & offline**: tanpa torch, RAM ±1,2 GB, siap dalam ±3 detik. Model dibenamkan di image.

## 📦 Berkas · *Files*

| Berkas | Isi |
|---|---|
| [speech.py](speech.py) | pipeline suara: cek audio, deteksi bahasa, STT + VAD, TTS, verifikasi, satu giliran percakapan |
| [agent.py](agent.py) | agent LangGraph + 7 tool (`add`, `subtract`, `multiply`, `divide`, `percent_of`, `power`, `convert_unit`) |
| [app.py](app.py) | UI chat Streamlit (`st.chat_input(accept_audio=True)`) |
| [cli.py](cli.py) | satu percakapan dari file audio/teks → audio jawaban + `report.json` |
| [samples/](samples/) | 9 klip uji (suara sintetis, lihat [Hasil](#-hasil--demo--results--demo)) |
| [Dockerfile](Dockerfile) · [docker-compose.yml](docker-compose.yml) | `python:3.12-slim`, model dibenamkan, user non-root, healthcheck |
| [buat_laporan.py](buat_laporan.py) | generator laporan PDF (ReportLab) |
| [.env.example](.env.example) | konfigurasi LLM untuk agent |

## 🧰 Tech Stack

faster-whisper `small` int8 (STT + Whisper LID + Silero VAD) · LangGraph + LangChain OpenAI · OpenRouter (`qwen/qwen3.6-35b-a3b`) · num2words · Piper TTS (`id_ID-news_tts-medium`, `en_US-lessac-medium`) · Streamlit · Docker

## ▶️ Cara Menjalankan · *How to Run*

**Dari Docker Hub (tanpa source code):**

```bash
docker pull abdurraghib/asisten-hitung-suara:v1.0
docker run -p 8501:8501 --env-file .env abdurraghib/asisten-hitung-suara:v1.0     # buka http://localhost:8501

# Uji tanpa UI: setiap argumen = satu giliran percakapan (file audio atau teks)
docker run --rm --env-file .env abdurraghib/asisten-hitung-suara:v1.0 \
    python cli.py samples/02_hitung_langsung.wav samples/04_lanjutan.wav "kalau dibagi 4?"
```

`.env` berisi `LLM_BASE_URL`, `LLM_MODEL_NAME`, `LLM_API_KEY` (lihat [.env.example](.env.example)). Kunci API tidak ada di image. Tanpa kunci, app tetap jalan dan asisten bilang agent belum tersambung.

**Dari source:**

```bash
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env                       # isi LLM_API_KEY
.venv/bin/streamlit run app.py
.venv/bin/python cli.py samples/*.wav      # 9 klip sebagai satu percakapan
```

## 📊 Hasil & Demo · *Results & Demo*

Sembilan klip dijalankan sebagai **satu percakapan berurutan** setelah sapaan pembuka (`cli.py samples/*.wav`). Verif. = kemiripan teks jawaban dengan transkrip ulang audio jawaban.

| # | Jenis | Transkrip | Jejak tool | Jawaban asisten | Verif. |
|---|---|---|---|---|:-:|
| 01 | Sapaan | *Halo, kamu bisa bantu apa aja?* | — | *Saya bisa membantu menghitung … serta konversi satuan.* | 1,00 |
| 02 | Langsung | *Berapa 15% dari 250 ribu?* | `percent_of(15, 250000)` → 37500 | *15 persen dari 250 ribu adalah 37500.* | 1,00 |
| 03 | Parafrase | *Kalau saya dapat diskon 15% untuk barang seharga 250 ribu, potongannya jadi berapa?* | — (dari hasil tool giliran 02) | *Potongan harganya adalah 37500.* | 0,95 |
| 04 | Lanjutan (konteks) | *Kalau diskonnya 20%, potongannya jadi berapa?* | `percent_of(20, 250000)` → 50000 | *Potongan harganya adalah 50000.* | 1,00 |
| 05 | Bahasa & tool lain | *How many kilometers is a marathon of 26.2 miles?* | `convert_unit(26.2, mil, km)` → 42.16 | *…approximately 42.16 kilometers.* | 1,00 |
| 06 | Di luar scope | *Siapa yang menang piala dunia tahun lalu?* | — | *Maaf, saya hanya bisa membantu perhitungan dan konversi satuan.* | 1,00 |
| 07 | Bahasa lain | (Jepang) | — | 🚫 `ja` 98% → *Maaf, saya hanya mengerti bahasa Indonesia dan bahasa Inggris.* | — |
| 08 | Derau (−18 dBFS) | — | — | 🚫 VAD 0 segmen → *Maaf, suaranya kurang jelas. Bisa diulang?* | — |
| 09 | Hening (−65 dBFS) | — | — | 🚫 terlalu pelan → *Maaf, suaranya kurang jelas. Bisa diulang?* | — |

**Uji langsung lewat mikrofon** (suara asli, soal belanja bertingkat): 4 dari 5 jawaban benar. Pada soal *"tambah speaker 560 ribu diskon 10%, jadi berapa semua termasuk pajak?"*, asisten menjawab 15.211.500, padahal seharusnya (13.250.000 + 504.000) × 1,11 = 15.266.940. Pajak tidak dikenakan ke speaker. Tool-nya benar, tetapi rencana langkah dari LLM-nya salah. Detail dan screenshot ada di [laporan PDF](Mini%20Project%204%20-%20Asisten%20Hitung%20Suara.pdf) §6.

## 💡 Pelajaran · *Lessons Learned*

- **Speech-to-speech langsung belum siap untuk bahasa Indonesia (di skala ini).** Versi pertama memakai SeamlessM4T medium: teks terjemahannya benar, tapi suaranya belepotan (kemiripan round-trip 0,35–0,53, mis. "museum *dibuka besok* pagi" → "museum *dapong* pagi"). Quantization bukan penyebabnya; versi fp32 malah lebih buruk. Setelah pivot ke STT → agent → TTS (Piper), skor verifikasinya 0,95–1,00.
- **Verifikasi round-trip butuh normalisasi.** Whisper menulis "37.500" atau "15%", sedangkan TTS mengucap kata. Tanpa menormalkan keduanya, skornya rendah palsu.
- **Periksa transkrip sebelum menilai jawaban.** ASR greedy pernah mendengar "how many *kilometers*" sebagai "how many *miles*", dan agent dengan yakin menjawab pertanyaan yang salah. Beam search memperbaikinya.
- **Derau dideteksi oleh VAD, bukan volume.** Derau −18 dBFS sama kerasnya dengan ucapan, tapi VAD tidak menemukan segmen ucapan apa pun. Penolakan diucapkan dalam bahasa percakapan, bukan bahasa tebakan dari derau.
- **Prompt agent harus eksplisit.** "Potongannya jadi berapa?" sempat dijawab dengan harga akhir, dan "kamu bisa bantu apa?" sempat ditolak sebagai di luar scope. Soal bertingkat (pajak + diskon) masih bisa salah susun. Perbaikan berikutnya: minta agent menyebut rumus/komponen sebelum memanggil tool.
- **Model besar di laptop CPU:** memuat checkpoint 4,8 GB (`pytorch_model.bin`) sempat memicu OOM killer. Tes berat sebaiknya selalu diberi batas memori (`systemd-run -p MemoryMax=…` / `docker run --memory=…`).

</div>

---

<div align="center">

<a href="../03-ai-chatbot-rag-azure/">← Project 3</a> &nbsp;·&nbsp; <a href="../">🗂️ Semua Proyek</a> &nbsp;·&nbsp; <a href="../final-project/">Final Project →</a>

</div>
