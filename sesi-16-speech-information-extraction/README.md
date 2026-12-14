<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 🎙️ Sesi 16 — Speech & Information Extraction

<img src="https://img.shields.io/badge/Sesi-16%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-2%20Desember%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/Azure%20AI%20Speech-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Azure AI Speech"/> <img src="https://img.shields.io/badge/Content%20Understanding-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Content Understanding"/> <img src="https://img.shields.io/badge/faster--whisper-FF6F00?style=flat-square" alt="faster-whisper"/> <img src="https://img.shields.io/badge/Piper%20TTS-4B8BBE?style=flat-square" alt="Piper TTS"/>

<sub>🚀 Fase 4 · Agentic AI, Container & Deployment · <i>Phase 4 · Agentic AI, Containers & Deployment</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Rabu, 2 Desember 2026** · 19.15 – 21.15 WIB<br>
*Wednesday, December 2, 2026 · 7:15 – 9:15 PM (UTC+7)*

Mengubah suara jadi teks (dan sebaliknya) serta mengekstrak informasi terstruktur dari dokumen, gambar, dan audio dengan Azure Content Understanding.<br>
*Speech-to-text and text-to-speech, plus extracting structured information from documents, images, and audio with Azure Content Understanding.*

## 🧠 Yang Dipelajari · *What I Learned*

Sesi ini membahas enam kemampuan "membaca dan bicara" di Azure AI Foundry Tools: Speech, *voice loop*, Content Understanding (dokumen sampai video), aplikasi ringan untuk ekstraksi, Translator, dan Document Intelligence. Konsepnya saya pelajari dari materi Azure; praktiknya saya kerjakan dengan padanan **open-source** (lihat tabel di bagian akhir).<br>
*This session covered six "read and speak" capabilities in Azure AI Foundry Tools: Speech, the voice loop, Content Understanding (documents to video), a lightweight extraction app, Translator, and Document Intelligence. I learned the concepts from the Azure material and practised them with **open-source** equivalents (see the table at the end).*

### 🗣️ 1. STT, TTS, dan Voice Loop · *STT, TTS, and the Voice Loop*

```
🎙️ suara ─▶ STT ─▶ teks ─▶ LLM ─▶ teks jawaban ─▶ TTS ─▶ 🔊 suara
```

- **STT** mengubah rekaman jadi tulisan, **TTS** sebaliknya. Di Azure keduanya ada dalam satu resource Speech.<br>
  ***STT** turns recordings into text, **TTS** does the reverse. On Azure both live in one Speech resource.*
- **Bahasa recognizer harus cocok dengan bahasa audio.** Kalau di-set `id-ID` tapi audionya bahasa Inggris, hasilnya tetap keluar tapi kacau, dan tidak ada error yang memberi tahu. Whisper menyelesaikan ini dengan **deteksi bahasa otomatis**, tapi skor deteksinya tetap perlu diperiksa.<br>
  ***The recognizer language must match the audio.** Set `id-ID` on English audio and you still get output, just garbled, with no error to warn you. Whisper solves this with **automatic language detection**, but its score still needs checking.*
- **Voice loop** = STT → model chat → TTS. Tantangan utamanya **latensi** (jeda harus terasa wajar) dan **akurasi STT**: kalau transkripnya salah, jawaban LLM ikut salah meskipun LLM-nya pintar.<br>
  ***Voice loop** = STT → chat model → TTS. The main challenges are **latency** (the pause must feel natural) and **STT accuracy**: a wrong transcript makes the LLM's answer wrong too, however smart the LLM is.*
- Model multimodal terbaru bisa **speech-to-speech** langsung tanpa teks di tengah. Saya mencobanya (SeamlessM4T) di Mini Project 4: teks terjemahannya benar, tapi suara bahasa Indonesia yang dihasilkan sulit dipahami, jadi saya kembali ke rantai STT → LLM → TTS.<br>
  *Newer multimodal models can do **speech-to-speech** directly, with no text in between. I tried this (SeamlessM4T) in Mini Project 4: the translated text was right, but the Indonesian speech it produced was hard to understand, so I went back to the STT → LLM → TTS chain.*

### 📄 2. Content Understanding: Analyzer → JSON

Content Understanding "membaca" berkas lalu mengembalikan informasi terstruktur. Intinya adalah **analyzer**, yaitu daftar *field* yang ingin diambil:<br>
*Content Understanding "reads" a file and returns structured information. The core is the **analyzer**, a list of fields to extract:*

```
buat analyzer (skema field) ─▶ kirim berkas ─▶ tunggu (asinkron) ─▶ hasil JSON ─▶ database / sistem lain
```

| Jenis berkas · *File type* | Contoh *field* · *Example fields* |
|---|---|
| Dokumen / form · *Document / form* | nama, tanggal, total invoice · *name, date, invoice total* |
| Gambar · *Image* | nama & NIK dari foto KTP, deskripsi objek · *ID-card name & number, object description* |
| Audio | ringkasan percakapan, transkrip · *conversation summary, transcript* |
| Video | transkrip + deskripsi adegan · *transcript + scene descriptions* |

Polanya sama untuk semua jenis berkas; yang berbeda hanya **analyzer dasar** (`baseAnalyzerId`) dan *field*-nya. Satu analyzer bisa dipakai berulang untuk banyak dokumen sejenis, jadi input data manual bisa dihapus.<br>
*The pattern is the same for every file type; only the **base analyzer** (`baseAnalyzerId`) and the fields differ. One analyzer can be reused across many similar documents, removing manual data entry.*

💡 **Aplikasi ringan untuk semua jenis berkas · *One app for every file type*:** *backend* mendeteksi tipe berkas yang diunggah, memilih analyzer yang sesuai, mengirimnya ke Content Understanding, lalu menampilkan hasilnya. Pengguna cukup mengunggah, tanpa perlu tahu analyzer mana yang dipakai.<br>
*The backend detects the uploaded file type, picks the matching analyzer, sends it to Content Understanding, and shows the result. Users just upload, without knowing which analyzer runs.*

### 🌐 3. Translator vs Document Intelligence

| | Azure AI Translator | Document Intelligence (*custom model*) | Content Understanding |
|---|---|---|---|
| Fungsi · *Purpose* | Terjemahan teks, atau dokumen utuh dengan format tetap terjaga · *Translate text, or whole documents keeping their format* | Ekstraksi dari dokumen **berformat tetap** · *Extraction from **fixed-layout** documents* | Ekstraksi berbasis skema untuk format yang **bervariasi** · *Schema-based extraction for **varied** formats* |
| Cara melatih · *How it learns* | Tidak perlu · *None* | Minimal 5 contoh, **dilabeli manual** di Studio, lalu *training* · *≥5 samples, **hand-labelled** in Studio, then trained* | Cukup definisikan *field* · *Just define the fields* |
| Cocok untuk · *Good for* | Konten multibahasa · *Multilingual content* | Struk dari satu toko yang sama · *Receipts from the same shop* | Invoice dari banyak vendor · *Invoices from many vendors* |

Terjemahan dokumen utuh butuh Blob Storage sebagai tempat berkas sumber dan hasil, sedangkan terjemahan teks cukup satu panggilan API.<br>
*Whole-document translation needs Blob Storage for source and output files, while text translation is a single API call.*

### ☁️ 4. Menyiapkan Azure for Students · *Setting Up Azure for Students*

Bagian praktik dimulai dari nol: subscription → *resource group* → *project* Foundry → empat resource (Speech, Azure AI services untuk Content Understanding, Translator, Document Intelligence) → *key* & *endpoint* disimpan di `.env`. Dua hal yang patut diingat:<br>
*The practice started from scratch: subscription → resource group → Foundry project → four resources → keys & endpoints stored in `.env`. Two things worth remembering:*

- **Tidak semua resource punya tier gratis.** Speech, Translator, dan Document Intelligence punya **F0**; Azure AI services (untuk Content Understanding) hanya **S0**, jadi pemakaiannya langsung memotong saldo.<br>
  ***Not every resource has a free tier.** Speech, Translator, and Document Intelligence have **F0**; Azure AI services (for Content Understanding) only offers **S0**, so usage is billed straight away.*
- **Error `RequestDisallowedByAzure` bukan soal region yang salah ketik.** Subscription Azure for Students memasang *policy* "Allowed resource deployment regions". Daftar region yang diizinkan bisa dilihat di Subscription → Policies → parameter `listOfAllowedLocations`. Cek daftar ini dulu, lalu pakai satu region yang sama untuk semua resource.<br>
  ***`RequestDisallowedByAzure` isn't a typo in the region.** Azure for Students subscriptions carry an "Allowed resource deployment regions" policy. The allowed list is under Subscription → Policies → the `listOfAllowedLocations` parameter. Check it first, then use one region for every resource.*

### 🔁 5. Padanan Open-Source yang Saya Pakai · *Open-Source Equivalents I Used*

Saya tidak mengerjakan praktik di Azure. Konsep yang sama saya terapkan dengan alat open-source di proyek sendiri:<br>
*I didn't do the practice on Azure. I applied the same concepts with open-source tools in my own projects:*

| Materi Azure · *Azure topic* | Padanan yang saya pakai · *What I used* | Di mana · *Where* |
|---|---|---|
| Azure Speech STT | **faster-whisper** `small` (int8, CPU) + VAD | [Project 4](../proyek/04-azure-ai-infrastructure/) |
| Azure Speech TTS | **Piper** (`id_ID-news_tts`, `en_US-lessac`) | [Project 4](../proyek/04-azure-ai-infrastructure/) |
| *Voice loop* + model chat | STT → agent LangGraph → TTS, dengan riwayat percakapan | [Project 4](../proyek/04-azure-ai-infrastructure/) |
| *Speech-to-speech* | **SeamlessM4T** medium (dicoba, lalu ditinggalkan · *tried, then dropped*) | [Project 4](../proyek/04-azure-ai-infrastructure/) |
| Content Understanding / Document Intelligence (dokumen) | **PyMuPDF** + **Tesseract OCR** (`ind`) untuk halaman PDF berupa gambar | [Project 3](../proyek/03-ai-chatbot-rag-azure/) |

🎯 **Pelajaran utama · *Main lesson*:** di pipeline suara, **hasil antara harus diperiksa** sebelum jawaban dipercaya: skor deteksi bahasa, keyakinan transkrip, dan apakah suara jawaban benar-benar mengucapkan teksnya. Volume suara saja tidak cukup untuk membedakan ucapan dari derau; VAD bisa.<br>
*In a speech pipeline, **check the intermediate results** before trusting the answer: language-detection score, transcript confidence, and whether the spoken answer really says its text. Volume alone can't tell speech from noise; VAD can.*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | Praktik Azure Speech (STT/TTS + aplikasi ringan) dan Translator<br>*Azure Speech (STT/TTS + lightweight app) and Translator practice* | Tidak dikerjakan di Azure; konsepnya diterapkan dengan faster-whisper + Piper di Project 4<br><sub>modul & kode praktik dari tutor tidak diunggah · *tutor modules & practice code not uploaded*</sub> | ➖ |
| 2 | *Voice loop* STT → LLM → TTS (dikerjakan sebagai Mini Project 4)<br>*Voice loop STT → LLM → TTS (done as Mini Project 4)* | [proyek/04-azure-ai-infrastructure](../proyek/04-azure-ai-infrastructure/) | ✅ |

## 💡 Catatan & Referensi · *Notes & References*

- [Microsoft Learn: Azure AI Speech](https://learn.microsoft.com/azure/ai-services/speech-service/)
- [Microsoft Learn: Azure AI Content Understanding](https://learn.microsoft.com/azure/ai-services/content-understanding/)
- [Microsoft Learn: Azure AI Translator](https://learn.microsoft.com/azure/ai-services/translator/)
- [Microsoft Learn: Azure AI Document Intelligence](https://learn.microsoft.com/azure/ai-services/document-intelligence/)
- [faster-whisper (SYSTRAN)](https://github.com/SYSTRAN/faster-whisper)
- [Piper TTS](https://github.com/OHF-Voice/piper1-gpl)

</div>

---

<div align="center">

<a href="../sesi-15-project-3-ai-chatbot-rag-azure/">← Sesi 15</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-17-agentic-ai-foundry-agent-service/">Sesi 17 →</a>

</div>
