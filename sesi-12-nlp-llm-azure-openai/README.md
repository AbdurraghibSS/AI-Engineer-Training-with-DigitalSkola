<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 💬 Sesi 12 — NLP & LLM di Azure OpenAI

<img src="https://img.shields.io/badge/Sesi-12%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-23%20November%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/Azure%20AI%20Language-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Azure AI Language"/> <img src="https://img.shields.io/badge/Azure%20OpenAI-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Azure OpenAI"/> <img src="https://img.shields.io/badge/LLM-412991?style=flat-square" alt="LLM"/> <img src="https://img.shields.io/badge/NLP-412991?style=flat-square" alt="NLP"/>

<sub>🐍 Fase 1 · Fondasi Python, Data & Azure · <i>Phase 1 · Python, Data & Azure Foundations</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Senin, 23 November 2026** · 19.15 – 21.15 WIB<br>
*Monday, November 23, 2026 · 7:15 – 9:15 PM (UTC+7)*

Dasar NLP dan LLM, serta cara memilih layanan Azure AI yang tepat untuk teks, suara, dan tanya-jawab dari dokumen.<br>
*NLP and LLM fundamentals, and how to pick the right Azure AI service for text, speech, and document Q&A.*

## 🧠 Yang Dipelajari · *What I Learned*

Pertanyaan pembuka sesi ini sederhana: ada pesan pelanggan yang berisi keluhan dan alamat email. Layanan apa yang dipakai untuk menemukan email-nya, menerjemahkan pesannya, atau meringkas keluhannya? Jawabannya ternyata **tiga layanan berbeda**, dan itulah inti sesi ini: **tentukan dulu keluaran yang dibutuhkan, baru pilih layanannya**. Setiap keluaran AI juga harus punya satu langkah **pengecekan** sebelum dipakai.<br>
*The opening question was simple: a customer message contains a complaint and an email address. Which service finds the email, translates the message, or summarizes the complaint? The answer is **three different services**, and that is the core of this session: **define the output you need first, then pick the service**. Every AI output also needs one **check** before it gets used.*

```
Input (teks · suara · dokumen) ──▶ Layanan yang cocok dengan OUTPUT ──▶ Output ──▶ ✔ Cek sebelum dipakai
Input (text · speech · document)   Service that fits the OUTPUT                     Check before use
```

### 🧩 1. NLP, LLM, dan Foundry: Tiga Hal yang Berbeda · *Three Different Things*

| Istilah · *Term* | Jenisnya · *What it is* | Penjelasan · *Explanation* |
|---|---|---|
| **NLP** | Bidang ilmu · *A field* | Cabang AI tentang cara komputer memproses bahasa manusia: deteksi bahasa, mengenali entitas, klasifikasi, dsb.<br>*The branch of AI about how computers process human language: language detection, entity recognition, classification, etc.* |
| **LLM** | Jenis model · *A type of model* | Model yang mempelajari pola bahasa dan **membangkitkan** jawaban dari instruksi + konteks. Bisa merangkum, menerjemahkan, menjawab, tetapi juga bisa mengarang klaim yang tidak didukung sumber.<br>*A model that learns language patterns and **generates** responses from instructions + context. It can summarize, translate, and answer, but it can also make claims the source doesn't support.* |
| **Microsoft Foundry** | Platform | Tempat membangun, mengelola, dan mengevaluasi aplikasi AI dalam bentuk *project*.<br>*Where AI applications are built, managed, and evaluated as projects.* |

💡 Satu tugas NLP bisa diselesaikan dengan model khusus (*task-specific*), dengan LLM, atau kombinasi keduanya. Pilihannya tergantung pekerjaan, bukan tren.<br>
*An NLP task can be solved with a task-specific model, an LLM, or both. The choice depends on the job, not the hype.*

### 🗺️ 2. Peta Layanan Azure AI · *Azure AI Service Map*

| Layanan · *Service* | Input → Output | Contoh tugas · *Example task* |
|---|---|---|
| **Azure Language** | Teks → label / entitas / kategori data pribadi<br>*Text → label / entity / PII category* | Menemukan email di pesan pelanggan · *Find an email in a customer message* |
| **Azure Translator** | Teks/dokumen → teks dalam bahasa target<br>*Text/document → target-language text* | Menerjemahkan keluhan dari Indonesia ke Inggris · *Translate a complaint ID → EN* |
| **Azure Speech** | Suara ↔ teks, atau suara → terjemahan<br>*Speech ↔ text, or speech → translation* | Membuat transkrip rapat · *Transcribe a meeting* |
| **Foundry Models** | Instruksi + konteks → teks / data terstruktur<br>*Instruction + context → text / structured data* | Meringkas ulasan, mengubah ulasan jadi JSON · *Summarize reviews, turn a review into JSON* |
| **Foundry IQ (Azure AI Search)** | Pertanyaan → potongan sumber yang relevan<br>*Question → relevant source passages* | Mencari pasal kebijakan cuti · *Find the leave-policy clause* |

### 🏷️ 3. Azure Language: Mengambil Nilai dari Teks Bebas · *Pulling Values Out of Free Text*

Dipakai ketika aplikasi butuh **nilai atau label tertentu** dari teks bebas (pesan, catatan, transkrip). Beberapa fitur bisa dijalankan pada teks yang sama.<br>
*Used when an application needs **specific values or labels** from free text (messages, notes, transcripts). Several features can run on the same text.*

| Fitur inti · *Core features* | Fitur *legacy* (untuk sistem lama) · *Legacy features* |
|---|---|
| *Language detection*, *Prebuilt NER* (orang, tempat), *Custom NER* (entitas khusus domain sendiri), *PII detection* (email, no. telepon), *Text Analytics for health* | *Sentiment analysis*, *key phrase extraction*, *custom text classification*, Q&A & *summarization* (fitur khusus) |

Contoh buatan saya · *My own example*:

```
Pesan  : "Halo, saya Budi dari Surabaya. Paket saya belum sampai. Hubungi saya di budi@contoh.id"
NER    : Person → Budi        Location → Surabaya
PII    : Email  → budi@contoh.id   ⟶ bisa disamarkan (redact) sebelum pesan diteruskan ke tim lain
```

⚠️ Untuk proyek baru, mulai dari fitur inti dan cek *lifecycle* fiturnya. Selalu uji pada teks yang realistis (bahasa Indonesia, singkatan, salah ketik), bukan contoh yang terlalu rapi.<br>
*For new projects, start with the core features and check the feature lifecycle. Always test on realistic text (Indonesian, abbreviations, typos), not overly clean examples.*

### 🌐 4. Translator & Speech

- **Translator** punya dua mode: *text translation* (pesan, kolom formulir) dan *document translation* (seluruh berkas, perhatikan format dan tata letak). Yang dicek: istilah domain, nama produk, **angka, dan tanggal** harus sama di kedua versi. Penerjemah tidak boleh "menambahkan" fakta, misalnya permintaan "kirim jadwal pengiriman terbaru" tidak boleh berubah jadi tanggal tertentu.<br>
  ***Translator** has two modes: text translation (messages, form fields) and document translation (whole files; mind formats and layout). What to check: domain terms, product names, **numbers, and dates** must match in both versions. A translation must not "add" facts; a request for "the latest delivery schedule" must not turn into a specific date.*
- **Speech** punya tiga arah: *speech to text* (rapat → transkrip), *text to speech* (pesan → suara), dan *speech translation* (percakapan multibahasa). Untuk notulen rapat, transkrip **diteruskan ke langkah peringkasan terpisah** (Foundry Models), bukan langsung jadi notulen.<br>
  ***Speech** goes three ways: speech to text (meeting → transcript), text to speech (message → audio), and speech translation (multilingual conversations). For meeting notes, the transcript **goes to a separate summarization step** (Foundry Models); it isn't the notes itself.*

💡 Latihan transkrip di kelas mengajarkan hal kecil yang penting: dari kalimat "kami sepakat rilis minggu depan, tim marketing menyiapkan materi publikasi", *deadline* yang disebut hanya untuk **rilis**, bukan untuk materi publikasi. Notulen yang baik menulis *deadline* materi sebagai "perlu dikonfirmasi", bukan menebaknya.<br>
*The transcript exercise taught a small but important point: in "we agreed to launch next week; marketing will prepare the publicity materials", the stated deadline applies to the **launch**, not to the materials. Good notes record the materials' deadline as "to be confirmed" instead of guessing.*

### 🤖 5. Foundry Models & Azure OpenAI

| Istilah · *Term* | Posisinya · *Where it sits* |
|---|---|
| **Microsoft Foundry** | Platformnya · *The platform* |
| **Foundry Models** (katalog) | Daftar model dari berbagai penyedia; aplikasi memanggil model yang dipilih untuk tugasnya<br>*A catalog of models from many providers; the app calls whichever fits the task* |
| **Azure OpenAI** | Salah satu penawaran model di dalam ekosistem Foundry<br>*One of the model offerings inside the Foundry ecosystem* |

Saat *setup*, yang perlu dicek adalah *resource*, *endpoint*, dan dokumentasi API yang sesuai dengan model dan *deployment*-nya.<br>
*During setup, check which resource, endpoint, and API docs apply to the model and its deployment.*

**Keluaran terstruktur (JSON) sebagai kontrak · *Structured output as a contract*.** Untuk menghitung jumlah keluhan pengiriman, ringkasan bebas tidak berguna; yang dibutuhkan satu *record* per ulasan dengan *field* yang jelas:<br>
*To count delivery complaints, a free-form summary is useless; what's needed is one record per review with well-defined fields:*

```jsonc
// "Paketnya telat dua hari, tapi barangnya bagus."
{ "category": "delivery", "issue": "telat dua hari" }
```

- `category` wajib dan hanya boleh salah satu dari `delivery` / `quality` / `payment`. Kategori di luar daftar (misalnya `logistics`) harus **ditolak**.<br>
  *`category` is required and must be one of `delivery` / `quality` / `payment`. Anything outside the list (e.g. `logistics`) must be **rejected**.*
- `issue` wajib berupa *string*. *Record* yang kurang satu *field* atau bertipe salah juga ditolak.<br>
  *`issue` is a required string. A record missing a field or with the wrong type is rejected too.*
- Aplikasi yang menghitung *record* yang valid; tim tetap meninjau pola sebelum bertindak. Ini mirip dengan `response_model` Pydantic di [Sesi 11](../sesi-11-project-2-end-to-end-data-pipeline/): kontrak keluaran ditulis dulu, lalu keluaran divalidasi terhadapnya.<br>
  *The application counts valid records; the team still reviews the patterns before acting. This mirrors the Pydantic `response_model` from [Session 11](../sesi-11-project-2-end-to-end-data-pipeline/): write the output contract first, then validate output against it.*

**Membandingkan model · *Comparing models*** dengan kasus uji dan kriteria yang **sama**:<br>
*Compare models with the **same** test cases and criteria:*

| Kriteria · *Criterion* | Yang diukur · *What's measured* |
|---|---|
| **Kualitas** · *Quality* | Akurasi, kelengkapan, kepatuhan format (mis. % JSON valid) · *Accuracy, completeness, format compliance (e.g. % valid JSON)* |
| **Latensi** · *Latency* | Waktu respons dibanding kebutuhan pengguna · *Response time vs. user needs* |
| **Biaya** · *Cost* | Panjang input, panjang output, volume *request* · *Input length, output length, request volume* |
| **Governance** | Lokasi pemrosesan data, hak akses, perlindungan data · *Processing location, access, data protection* |

### 📚 6. Sekilas Retrieval & RAG · *A First Look at Retrieval & RAG*

LLM tidak tahu kebijakan internal perusahaan. Solusinya: **ambil dulu** potongan dokumen yang relevan, lalu berikan ke model sebagai konteks. Itulah *Retrieval-Augmented Generation* (RAG), yang dibahas mendalam di [Sesi 13](../sesi-13-azure-ai-search-semantic-search/) dan [Sesi 14](../sesi-14-rag-azure-ai-foundry-langchain/). Di Azure, Foundry IQ (Azure AI Search) menyediakan dua cara: **query langsung ke indeks** atau lewat **knowledge base** terkelola.<br>
*An LLM doesn't know a company's internal policies. The fix: **retrieve** the relevant passages first, then hand them to the model as context. That is Retrieval-Augmented Generation (RAG), covered in depth in [Session 13](../sesi-13-azure-ai-search-semantic-search/) and [Session 14](../sesi-14-rag-azure-ai-foundry-langchain/). On Azure, Foundry IQ (Azure AI Search) offers two ways: **direct index queries** or a managed **knowledge base**.*

⚠️ Jika tidak ada sumber yang cocok, jawaban yang benar adalah **jawaban terbatas atau eskalasi ke staf**, bukan tebakan.<br>
*If no suitable source is found, the right answer is a **limited answer or escalation to a staff member**, not a guess.*

### 🏗️ 7. Studi Kasus & Arsitektur · *Case Studies & Architecture*

| Kasus · *Case* | Urutan langkah · *Step order* | Titik rawan · *Where errors hurt most* |
|---|---|---|
| Analisis *feedback* pelanggan | (opsional) Language: samarkan PII → Foundry Models: ekstrak topik ke JSON → aplikasi menghitung frekuensi | Satu ulasan bisa punya **lebih dari satu topik** (telat **dan** barang bagus) |
| Tanya-jawab kebijakan | *Backend* cek identitas & hak akses → AI Search ambil pasal → model menjawab + sumber | Dokumen yang tidak boleh diakses user ikut terambil |
| Notulen rapat | Speech: rekaman → transkrip → Foundry Models: keputusan & *action item* | Model menebak *deadline* yang tidak disebut |
| Dukungan multibahasa | Translator: pesan → terjemahan yang menjaga fakta → (opsional) LLM merapikan nada | Tanggal pasti harus diambil dari sistem pesanan, bukan dari terjemahan |

```
Kanal (web/app) ─▶ Backend (identitas + aturan bisnis) ─┬─▶ Foundry Models ──────────────▶ output   (langsung, tanpa dokumen)
                                                        └─▶ Foundry IQ (AI Search) ─▶ Foundry Models ─▶ output   (RAG klasik)
                    Opsional di depan: Language · Speech · Translator
                    Di sekeliling semuanya: validasi output · kontrol akses · human review · metrik
```

🎯 **Kapan dipakai · *When to use*:** sebelum menulis kode, tulis tiga hal: **output apa** yang dibutuhkan aplikasi, **layanan apa** yang menghasilkannya, dan **apa yang dicek** terhadap sumber aslinya. Pola ini dipakai lagi saat memilih komponen untuk *chatbot* RAG di [Sesi 15](../sesi-15-project-3-ai-chatbot-rag-azure/).<br>
*Before writing code, write down three things: **what output** the app needs, **which service** produces it, and **what to check** against the original source. This pattern comes back when choosing components for the RAG chatbot in [Session 15](../sesi-15-project-3-ai-chatbot-rag-azure/).*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | Latihan kelas: membaca transkrip simulasi lalu memisahkan keputusan, *action item*, dan informasi yang belum ada<br>*Class exercise: reading a simulated transcript and separating decisions, action items, and missing information* | Dibahas di kelas · *Discussed in class* | ✅ |
| 2 | Latihan kelas (60 detik): merancang *workflow* ulasan untuk menghitung keluhan pengiriman (output → layanan → verifikasi)<br>*Class exercise (60 seconds): designing a review workflow to count delivery complaints (output → service → verification)* | Dibahas di kelas · *Discussed in class*<br><sub>slide dari tutor tidak diunggah · *tutor slides not uploaded*</sub> | ✅ |

## 💡 Catatan & Referensi · *Notes & References*

- [Microsoft Learn: What is Azure AI Language?](https://learn.microsoft.com/azure/ai-services/language-service/overview)
- [Microsoft Learn: PII detection](https://learn.microsoft.com/azure/ai-services/language-service/personally-identifiable-information/overview)
- [Microsoft Learn: What is Azure AI Translator?](https://learn.microsoft.com/azure/ai-services/translator/translator-overview)
- [Microsoft Learn: What is the Speech service?](https://learn.microsoft.com/azure/ai-services/speech-service/overview)
- [Microsoft Learn: Microsoft Foundry documentation](https://learn.microsoft.com/azure/ai-foundry/)
- [Microsoft Learn: Structured outputs (Azure OpenAI)](https://learn.microsoft.com/azure/ai-services/openai/how-to/structured-outputs)

</div>

---

<div align="center">

<a href="../sesi-11-project-2-end-to-end-data-pipeline/">← Sesi 11</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-13-azure-ai-search-semantic-search/">Sesi 13 →</a>

</div>
