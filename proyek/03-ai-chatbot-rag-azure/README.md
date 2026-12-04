<div align="center">

<sub><a href="../../">🏠 Beranda · <i>Home</i></a> &nbsp;·&nbsp; <a href="../">🗂️ Proyek · <i>Projects</i></a></sub>

# 🤖 Project 3 — AI-Powered Chatbot (RAG) di Azure

<img src="https://img.shields.io/badge/Project-3%20%2F%204-8A2BE2?style=for-the-badge" alt="Project"/> <img src="https://img.shields.io/badge/Sesi-15-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/RAG-8A2BE2?style=flat-square" alt="RAG"/> <img src="https://img.shields.io/badge/Azure%20OpenAI-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Azure OpenAI"/> <img src="https://img.shields.io/badge/Qdrant-DC244C?style=flat-square" alt="Qdrant"/>

</div>

---

<div align="justify">

## 📌 Ringkasan · *Overview*

<i>Mini Project 3</i>: asisten RAG sederhana yang menjawab pertanyaan siaga bencana **hanya** dari 4 bab buku saku BNPB, menyebut sumber (bab + halaman), dan menolak menjawab kalau bukti di dokumen tidak cukup.<br>
*A simple RAG assistant that answers disaster-preparedness questions only from four chapters of a BNPB pocket guide, cites chapter + page, and abstains when the evidence is insufficient.*

📚 Materi sesi · *Session notes*: [Sesi 15](../../sesi-15-project-3-ai-chatbot-rag-azure/)

`Dokumen → Load & Split → Embeddings → Index (Qdrant) → Question → Retrieve → Grounded Answer`

## ✨ Fitur · *Features*

- **Dataset 4 dokumen**: bab Gempa Bumi, Tsunami, Banjir, dan Tanah Longsor (24 halaman). Detail sumber di [data/README.md](data/README.md).
- **Ekstraksi + OCR**: 3 halaman PDF berupa gambar (termasuk "Saat Bencana" gempa) dibaca dengan Tesseract `ind`. Header/footer berulang dibuang.
- **Chunking per halaman**: ±700 karakter dengan overlap 1 paragraf, jadi setiap chunk punya satu nomor halaman yang pasti (39 chunk).
- **Retrieval Top-4 dari Qdrant lokal**, dievaluasi (hit@k) sebelum LLM dipanggil.
- **Jawaban grounded** dengan sitasi `[Judul, hal. N]`, dan kalimat penolakan baku kalau konteks tidak cukup.
- **LLM fleksibel**: endpoint OpenAI-compatible (default Gemini, bisa Azure OpenAI), dengan fallback model saat 429/503/timeout.

## 📦 Berkas · *Files*

| Berkas | Isi |
|---|---|
| [extract_pages.py](extract_pages.py) | PDF → `data/processed/pages.jsonl` (teks per halaman + metadata) |
| [rag_siaga_bencana.ipynb](rag_siaga_bencana.ipynb) | Step 1–6 brief: dataset, chunk, index, retrieve, generate, uji |
| [data/processed/pages.jsonl](data/processed/pages.jsonl) | 24 halaman hasil ekstraksi |
| [.env.example](.env.example) | konfigurasi LLM + Qdrant |

## 🧰 Tech Stack

PyMuPDF · Tesseract OCR · fastembed (`paraphrase-multilingual-MiniLM-L12-v2`, 384 dim) · Qdrant · OpenAI SDK (Gemini / Azure OpenAI) · pandas · Jupyter

## ▶️ Cara Menjalankan · *How to Run*

```bash
pip install -r requirements.txt          # + apt install tesseract-ocr tesseract-ocr-ind (hanya untuk ekstraksi ulang)
cp .env.example .env                     # isi LLM_API_KEY

# Qdrant lokal (service dari docker-compose SIAGA-NUSA)
(cd ../../../SIAGA-NUSA && docker compose up -d qdrant)

python extract_pages.py                  # opsional: pages.jsonl sudah tersedia
jupyter lab rag_siaga_bencana.ipynb      # Run All
```

Notebook membangun ulang koleksi `mp3-siaga-bencana` setiap dijalankan. Koleksi lain di Qdrant tidak disentuh.

## 📊 Hasil & Demo · *Results & Demo*

| # | Jenis | Pertanyaan | Top-1 (skor) | Hasil |
|---|---|---|---|---|
| 1 | Langsung | Apa yang harus dilakukan saat gempa ketika di dalam gedung? | Gempa Bumi hal. 17 (0.81) | ✅ dijawab, sitasi hal. 16–17 |
| 2 | Parafrase | Lagi di pantai, air laut tiba-tiba surut jauh. Harus ngapain? | Tsunami hal. 20 (0.57) | ✅ dijawab, sitasi hal. 20 |
| 3 | Bagian lain | Cara mengurangi risiko longsor di lereng dekat rumah? | Tanah Longsor hal. 43 (0.58) | ✅ dijawab, sitasi hal. 42–43 |
| 4 | Tidak didukung | Berapa korban jiwa gempa Cianjur 2022? | Gempa Bumi hal. 15 (0.52) | ✅ menolak |
| 5 | Tidak didukung | Apa yang dilakukan saat gunung api meletus? (bab tidak diindeks) | Gempa Bumi hal. 16 (0.58) | ✅ menolak |

Output lengkap (chunk contoh, Top-k, jawaban) tersimpan di notebook.

## 💡 Pelajaran · *Lessons Learned*

- **Periksa data sebelum chunking.** Bagian terpenting bab gempa ternyata gambar tanpa teks. Tanpa OCR, pertanyaan no. 1 tidak akan pernah menemukan jawabannya.
- **Skor similarity bukan tanda jawaban ada.** Pertanyaan yang tidak didukung (0.52–0.58) mendapat skor setara pertanyaan yang didukung (0.57–0.58), jadi ambang skor tidak bisa memisahkan keduanya. Penolakan harus diputuskan dari isi konteks oleh LLM.
- **Judul bab di teks embedding** membantu membedakan paragraf generik ("segera evakuasi ke tempat tinggi") antar-jenis bencana.
- **Retrieval masih bisa bocor**: Top-4 pertanyaan longsor ikut memuat chunk banjir & tsunami (bagian "Pascabencana" yang mirip). LLM tetap hanya mengutip chunk longsor, tapi ini kandidat perbaikan (filter metadata / reranker).

</div>

---

<div align="center">

<a href="../02-end-to-end-data-pipeline/">← Project 2</a> &nbsp;·&nbsp; <a href="../">🗂️ Semua Proyek</a> &nbsp;·&nbsp; <a href="../04-azure-ai-infrastructure/">Project 4 →</a>

</div>
