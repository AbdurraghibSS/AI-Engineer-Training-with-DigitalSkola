<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 🔎 Sesi 13 — Azure AI Search & Semantic Search

<img src="https://img.shields.io/badge/Sesi-13%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-25%20November%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/Azure%20AI%20Search-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Azure AI Search"/> <img src="https://img.shields.io/badge/Vector%20Search-8A2BE2?style=flat-square" alt="Vector Search"/> <img src="https://img.shields.io/badge/Embedding-8A2BE2?style=flat-square" alt="Embedding"/> <img src="https://img.shields.io/badge/Hybrid%20Search-8A2BE2?style=flat-square" alt="Hybrid Search"/>

<sub>🧠 Fase 2 · LLM, RAG & Agentic AI · <i>Phase 2 · LLM, RAG & Agentic AI</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Rabu, 25 November 2026** · 19.15 – 21.15 WIB<br>
*Wednesday, November 25, 2026 · 7:15 – 9:15 PM (UTC+7)*

Bagaimana AI memakai informasi: <i>retrieval</i>, <i>embedding</i>, pencarian <i>keyword</i>/<i>vector</i>/<i>hybrid</i>, <i>semantic ranking</i>, dan <i>grounding</i>.<br>
*How AI uses information: retrieval, embeddings, keyword/vector/hybrid search, semantic ranking, and grounding.*

## 🧠 Yang Dipelajari · *What I Learned*

[Sesi 12](../sesi-12-nlp-llm-azure-openai/) memperkenalkan RAG sebagai satu baris di tabel layanan. Sesi ini membongkar baris itu: bagaimana dokumen disiapkan jadi indeks, bagaimana "kemiripan" dihitung, kenapa pencarian kata dan pencarian makna saling melengkapi, dan kenapa jawaban yang **berdasar sumber** belum tentu **benar**. Materinya mengikuti kisi-kisi ujian **AI-901** bagian *knowledge*.<br>
*[Session 12](../sesi-12-nlp-llm-azure-openai/) introduced RAG as one row in the services table. This session took that row apart: how documents become an index, how "similarity" is computed, why word search and meaning search complement each other, and why a **grounded** answer isn't necessarily a **correct** one. The material follows the knowledge section of the **AI-901** exam guide.*

| Proses · *Process* | Pertanyaannya · *The question* | Contoh · *Example* |
|---|---|---|
| 🔍 **Find** (*retrieval*) | Informasi mana yang relevan? · *Which information is relevant?* | Pasal kebijakan mana yang mendukung jawaban ini? |
| 🧠 **Interpret** (*analysis*) | Apa makna dan buktinya? · *What does it mean?* | Fitur produk apa yang paling sering dikeluhkan? |
| 🧾 **Extract** (*extraction*) | *Field* apa yang bisa dipakai aplikasi? · *Which usable fields?* | Berapa jumlah dan mata uang di struk ini? |
| ✅ **Check** | Apa yang didukung sumber, dan apa batasnya? · *What's supported, what are the limits?* | Apakah angka di jawaban benar-benar ada di sumber? |

### 📥 1. Retrieval: Pengetahuan Saat Request · *Knowledge at Request Time*

| | Parameter model · *Model parameters* | Materi hasil *retrieval* · *Retrieved material* |
|---|---|---|
| **Isinya** · *Contains* | Pola yang dipelajari saat *training* · *Patterns learned in training* | Potongan dokumen eksternal yang dipilih · *Selected external passages* |
| **Kelebihan** · *Strength* | Kemampuan umum · *General capability* | Fakta terbaru atau privat · *Recent or private facts* |
| **Batasan** · *Limit* | Terbatas pada data latih · *Bounded by training data* | Terbatas pada kualitas sumber dan pencarian · *Bounded by source & retrieval quality* |

💡 Menambahkan dokumen ke konteks **tidak mengubah bobot model**. Model tidak "belajar"; ia hanya diberi bahan bacaan untuk satu *request*. Inilah beda mendasar RAG dengan *fine-tuning* (dibahas di [Sesi 14](../sesi-14-rag-azure-ai-foundry-langchain/)).<br>
*Adding documents to the context **doesn't change the model's weights**. The model doesn't "learn"; it's just given reading material for one request. This is the fundamental difference between RAG and fine-tuning (covered in [Session 14](../sesi-14-rag-azure-ai-foundry-langchain/)).*

### 🗂️ 2. Dari Sumber ke Indeks · *From Source to Index*

```
JALUR INDEXING (sekali, atau berkala)            JALUR RAG (setiap pertanyaan)
Source ──▶ Passages ──▶ Index ──▶ Results        Retrieve ──▶ Augment ──▶ Generate
dokumen    potongan     teks +     kandidat       cari         tempel      susun jawaban
/record    bermakna     vektor +   untuk query    potongan     potongan    dari konteks
                        metadata                  relevan      ke prompt
```

Indeks adalah **representasi sumber yang sudah disiapkan**, bukan sumber itu sendiri. Kualitas pencarian sangat bergantung pada cara dokumen dipotong (*chunking*): potongan yang memisahkan aturan dari pengecualiannya membuat konteks hilang, dan tidak ada tahap setelahnya yang bisa memulihkan itu.<br>
*An index is a **prepared representation of the sources**, not the sources themselves. Search quality depends heavily on how documents are split (chunking): a chunk that separates a rule from its exception loses context, and no later stage can restore it.*

### 📐 3. Embedding & Cosine Similarity

*Embedding* adalah representasi numerik (vektor) yang dihasilkan model. Teks yang maknanya mirip akan berada di posisi yang berdekatan dalam ruang vektor itu, sehingga kemiripan bisa **dihitung**. Ukuran yang umum dipakai adalah *cosine similarity*:<br>
*An embedding is a numeric representation (vector) produced by a model. Texts with similar meaning sit near each other in that space, so similarity becomes **computable**. A common measure is cosine similarity:*

$$\cos\theta = \frac{A \cdot B}{\lVert A\rVert\,\lVert B\rVert}$$

| Sudut · *Angle* | cos θ | Artinya · *Meaning* |
|:-:|:-:|---|
| θ ≈ 0° | ≈ 1 | Sangat searah: *query* dan *passage* membahas hal yang sama · *Same direction: same topic* |
| θ = 90° | 0 | Tidak berhubungan · *Unrelated* |
| θ = 180° | −1 | Berlawanan arah (jarang muncul pada *embedding* teks) · *Opposite (rare in text embeddings)* |

⚠️ **Mirip ≠ lengkap.** *Passage* dengan skor tertinggi bisa saja membahas topik yang sama tetapi **tidak memuat fakta** yang ditanyakan. Skor kemiripan menggambarkan hubungan antar-representasi, bukan jaminan jawaban.<br>
***Similar ≠ complete.** The top-scoring passage can be on the same topic yet **lack the fact** being asked about. A similarity score describes a relationship between representations, not a guarantee of an answer.*

### 🔀 4. Keyword, Vector, Hybrid

| | Keyword search | Vector search |
|---|---|---|
| **Sinyal** · *Signal* | Kecocokan kata (leksikal) · *Word matches (lexical)* | Kemiripan makna (semantik) · *Meaning similarity (semantic)* |
| **Unggul untuk** · *Good for* | Kode produk, nomor pasal, nama persis (mis. `ZX-204`, "Pasal 5") | Parafrase, mis. "parkir tamu" ≈ "area kendaraan pengunjung" |
| **Lemah di** · *Weak at* | Sinonim dan parafrase · *Synonyms & paraphrases* | Kode/angka persis; bergantung kualitas model *embedding* · *Exact codes; depends on embedding quality* |

**Hybrid search** menjalankan kedua *query* secara paralel dalam satu *request*, lalu menggabungkan **posisi** hasil dari kedua daftar (*rank fusion*, di Azure AI Search memakai *Reciprocal Rank Fusion*) menjadi satu urutan.<br>
***Hybrid search** runs both queries in parallel in one request, then merges the **positions** from both lists (rank fusion; Azure AI Search uses Reciprocal Rank Fusion) into a single ranking.*

💡 Menggabungkan peringkat tidak mengubah relevansi menjadi kepastian. Cara terbaik memilih metode adalah menguji dengan **jenis pertanyaan yang benar-benar diajukan pengguna**.<br>
*Merging rankings doesn't turn relevance into certainty. The best way to choose is to test with **the kinds of questions users actually ask**.*

### 🥇 5. Semantic Ranking: Tahap Kedua · *A Second Stage*

```
Initial retrieval (keyword / vector / hybrid) ──▶ 50 kandidat ──▶ Semantic reranker ──▶ #1 #2 #3
"cari kandidat sebanyak mungkin yang relevan"                      "nilai ulang & urutkan ulang"
```

*Reranker* membaca ulang kandidat dan menaikkan yang paling relevan. Batasannya jelas: ia **hanya bisa mengurutkan apa yang diterimanya**. Dokumen yang tidak lolos tahap pertama tidak akan pernah muncul, sebagus apa pun *reranker*-nya.<br>
*The reranker re-reads the candidates and promotes the most relevant. Its limit is clear: it **can only reorder what it receives**. A document that missed the first stage will never appear, however good the reranker is.*

### ⚖️ 6. Grounded ≠ Benar · *Grounded ≠ Correct*

**Kasus "relevan tapi tidak cukup".** Pertanyaan: *berapa batas maksimal penggantian hotel per malam?* Sumber yang ditemukan hanya berbunyi "karyawan dapat mengklaim biaya akomodasi yang wajar selama perjalanan dinas". Klaim yang didukung: biaya hotel bisa diganti. Klaim yang **tidak** didukung: angka batasnya. Jawaban yang benar menyatakan angkanya **tidak diketahui dari sumber**, bukan mengarang "Rp2 juta per malam".<br>
***The "relevant but insufficient" case.** Question: what's the maximum hotel reimbursement per night? The retrieved source only says "employees may claim reasonable accommodation costs during business travel". Supported claim: hotel costs can be reimbursed. **Unsupported** claim: the amount. The right answer says the amount **can't be determined from the source**, instead of inventing one.*

| Groundedness | Correctness |
|---|---|
| Apakah klaim mengikuti bukti yang diberikan?<br>*Does the claim follow from the supplied evidence?* | Apakah faktanya sendiri akurat?<br>*Is the underlying fact accurate?* |
| Apakah syarat/pengecualian ikut dipertahankan?<br>*Were qualifications preserved?* | Apakah sumbernya masih berlaku dan relevan?<br>*Is the source current and applicable?* |
| Bisakah potongan pendukungnya ditunjuk?<br>*Can the supporting passage be located?* | Apakah jawabannya menjawab pertanyaan yang sebenarnya?<br>*Does it answer the actual question?* |

⚠️ Jawaban bisa **sangat grounded** pada dokumen yang **sudah kedaluwarsa**. Karena itu evaluasi melihat dua hal: jawabannya *dan* sumbernya.<br>
*An answer can be **perfectly grounded** in a document that is **out of date**. So evaluation looks at both the answer and its source.*

### 🏷️ 7. Analisis Teks & Ekstraksi Terstruktur · *Text Analysis & Structured Extraction*

Satu kalimat bisa dianalisis dengan beberapa pertanyaan: entitas apa yang disebut, topik apa yang menonjol, sikap apa yang diungkapkan, dan ringkasan apa yang menjaga maknanya. Contoh: "Sari di Medan: pengirimannya cepat, tapi kemasannya penyok." Satu label sentimen "positif" akan **menghilangkan separuh pesan**. Yang benar: orang = Sari, lokasi = Medan, topik = pengiriman (pujian) **dan** kemasan (keluhan).<br>
*One sentence can be analysed with several questions: which entities are mentioned, which topics stand out, what attitude is expressed, and what summary keeps the meaning. Example: "Sari in Medan: delivery was fast, but the packaging was dented." A single "positive" label **drops half the message**. Correct: person = Sari, location = Medan, topics = delivery (praise) **and** packaging (complaint).*

**Ekstraksi** mengubah konten jadi struktur yang sudah didefinisikan lewat skema: **Define → Extract → Validate**. Idenya sama untuk berbagai media (Azure Content Understanding):<br>
***Extraction** turns content into a structure defined by a schema: **Define → Extract → Validate**. The idea spans media (Azure Content Understanding):*

| Media | Contoh *field* · *Example fields* |
|---|---|
| 📄 Dokumen (faktur) | *supplier*, total, mata uang |
| 🖼️ Gambar (label alat) | nomor seri, model |
| 🎙️ Audio (rapat) | keputusan, pemilik *action item* |
| 🎬 Video (inspeksi) | kejadian + *timestamp* |

💡 Struktur yang valid **tidak menjamin nilainya benar**. JSON yang lolos validasi tipe tetap bisa berisi angka yang salah baca. Simpan juga **asal nilai** (halaman, detik ke berapa) agar bisa dicek.<br>
*A valid structure **doesn't guarantee correct values**. JSON that passes type validation can still hold a misread number. Keep **where each value came from** (page, timestamp) so it can be checked.*

### 🎚️ 8. Takaran Konteks · *How Much Context*

| Terlalu sedikit · *Too little* | Terlalu banyak · *Too much* |
|---|---|
| Syarat penting tidak ikut terambil · *A required condition is missing* | Potongan tak relevan memakan konteks · *Irrelevant passages eat context* |
| Pengecualian terpisah dari aturannya · *An exception gets separated* | Versi dokumen yang bertentangan perlu diselesaikan · *Conflicting versions need resolving* |
| Jawaban terpaksa *abstain* · *The answer must abstain* | Fakta kunci makin sulit ditemukan · *The key fact gets harder to find* |

🎯 **Kapan dipakai · *When to use*:** kualitas jawaban bertumpuk dalam empat lapis: **sumber** (akurat, terbaru, boleh diakses) → **retrieval** (kandidat relevan dengan konteks utuh) → **interpretasi** (klaim tidak melampaui bukti) → **output** (struktur dan detail yang dibutuhkan pengguna). Saat *chatbot* RAG di [Sesi 15](../sesi-15-project-3-ai-chatbot-rag-azure/) menjawab salah, lapisan inilah yang diperiksa satu per satu dari bawah. Yang dicari adalah **bukti yang berguna, bukan jumlah hasil**.<br>
*Answer quality stacks in four layers: **source** (accurate, current, accessible) → **retrieval** (relevant candidates with intact context) → **interpretation** (claims don't exceed the evidence) → **output** (the structure and detail the user needs). When the RAG chatbot in [Session 15](../sesi-15-project-3-ai-chatbot-rag-azure/) answers wrongly, these layers get checked one by one from the bottom. The goal is **useful evidence, not result count**.*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | Diskusi kelas: memilih antara *retrieval*, analisis, atau ekstraksi untuk tiga permintaan dengan media input yang sama<br>*Class discussion: choosing retrieval, analysis, or extraction for three requests that share an input medium* | Dibahas di kelas · *Discussed in class*<br><sub>slide dari tutor tidak diunggah · *tutor slides not uploaded*</sub> | ✅ |

## 💡 Catatan & Referensi · *Notes & References*

- [Microsoft Learn: Retrieval-augmented generation in Azure AI Search](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview)
- [Microsoft Learn: Vector search in Azure AI Search](https://learn.microsoft.com/azure/search/vector-search-overview)
- [Microsoft Learn: Hybrid search](https://learn.microsoft.com/azure/search/hybrid-search-overview)
- [Microsoft Learn: Relevance scoring in hybrid search (RRF)](https://learn.microsoft.com/azure/search/hybrid-search-ranking)
- [Microsoft Learn: Semantic ranking](https://learn.microsoft.com/azure/search/semantic-search-overview)
- [Microsoft Learn: Azure Content Understanding](https://learn.microsoft.com/azure/ai-services/content-understanding/overview)
- [Microsoft Learn: Study guide for Exam AI-901](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-901)

</div>

---

<div align="center">

<a href="../sesi-12-nlp-llm-azure-openai/">← Sesi 12</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-14-rag-azure-ai-foundry-langchain/">Sesi 14 →</a>

</div>
