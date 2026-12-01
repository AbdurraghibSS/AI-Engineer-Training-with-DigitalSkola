<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 📚 Sesi 14 — RAG di Azure AI Foundry (LangChain)

<img src="https://img.shields.io/badge/Sesi-14%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-27%20November%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/RAG-8A2BE2?style=flat-square" alt="RAG"/> <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain"/> <img src="https://img.shields.io/badge/Vector%20DB-8A2BE2?style=flat-square" alt="Vector DB"/> <img src="https://img.shields.io/badge/Azure%20AI%20Foundry-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Azure AI Foundry"/>

<sub>🧠 Fase 2 · LLM, RAG & Agentic AI · <i>Phase 2 · LLM, RAG & Agentic AI</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Jumat, 27 November 2026** · 19.15 – 21.15 WIB<br>
*Friday, November 27, 2026 · 7:15 – 9:15 PM (UTC+7)*

<i>Retrieval-Augmented Generation</i>: kenapa LLM butuh sumber dari luar, komponen-komponen RAG, dan perbandingannya dengan <i>fine-tuning</i>.<br>
*Retrieval-Augmented Generation: why LLMs need outside sources, the components of RAG, and how it compares with fine-tuning.*

## 🧠 Yang Dipelajari · *What I Learned*

Kalau [Sesi 13](../sesi-13-azure-ai-search-semantic-search/) fokus pada sisi **pencarian**, sesi ini menyatukannya dengan sisi **pembangkitan**: bagaimana potongan dokumen yang ditemukan dimasukkan ke *prompt*, lalu LLM menyusun jawaban darinya. Ringkasnya: **RAG = LLM + sumber yang bisa dicek**.<br>
*Where [Session 13](../sesi-13-azure-ai-search-semantic-search/) focused on the **retrieval** side, this session joined it with the **generation** side: how retrieved passages get put into the prompt so the LLM can compose an answer from them. In short: **RAG = LLM + sources you can check**.*

### 🧠 1. LLM Secara Singkat · *LLMs in Brief*

LLM adalah model AI berukuran sangat besar yang dilatih awal (*pre-trained*) dengan data teks dalam jumlah masif, dibangun di atas arsitektur **Transformer** dengan mekanisme *self-attention*. Satu model yang sama bisa menjawab pertanyaan, meringkas, menerjemahkan, dan melengkapi kalimat. Kualitas data latih sangat menentukan, sehingga pengembang biasanya memakai *dataset* yang dikurasi.<br>
*An LLM is a very large AI model pre-trained on massive amounts of text, built on the **Transformer** architecture with self-attention. One model can answer questions, summarize, translate, and complete sentences. Training-data quality matters a lot, so developers usually use curated datasets.*

### ⚠️ 2. Enam Keterbatasan LLM · *Six LLM Limitations*

| # | Keterbatasan · *Limitation* | Contoh akibatnya · *Example consequence* |
|:-:|---|---|
| 1 | **Pengetahuan tidak terbaru** · *Not up to date* | Ditanya regulasi yang terbit setelah *training*, model menjawab dengan aturan lama · *Asked about a post-training regulation, it answers with the old rule* |
| 2 | **Halusinasi** · *Hallucination* | Jawaban rapi dan meyakinkan, tetapi faktanya salah · *Fluent, convincing, and factually wrong* |
| 3 | **Kurang spesifik domain** · *Too generic for a domain* | Ditanya kebijakan cuti perusahaan, model menjawab dengan aturan cuti "pada umumnya" · *Asked about company leave policy, it answers with "typical" rules* |
| 4 | **Tanpa sitasi** · *No citations* | Tidak jelas sumbernya, sulit diverifikasi dan tidak memberi kredit pada pemilik informasi · *Unclear source; hard to verify and no credit given* |
| 5 | **Retraining mahal** · *Retraining is expensive* | Informasi berubah cepat, melatih ulang butuh sumber daya dan waktu besar · *Information changes fast; retraining costs a lot of compute and time* |
| 6 | **Yakin walau salah** · *Confident even when wrong* | Tidak bilang "tidak tahu" saat memang tidak tahu · *Never says "I don't know" when it doesn't* |

💡 Analogi dari materi: LLM itu seperti **karyawan baru yang terlalu bersemangat**, tidak mengikuti berita terbaru tetapi selalu menjawab semua pertanyaan dengan penuh percaya diri. RAG mengarahkannya untuk **membaca dulu dari sumber resmi** yang sudah ditentukan sebelum menjawab.<br>
*The analogy from the material: an LLM is like an **over-enthusiastic new employee** who doesn't follow current events but answers every question with total confidence. RAG redirects it to **read from approved, authoritative sources first** before answering.*

### 🕵️ 3. Analogi Detektif & Pencerita · *Detective & Storyteller*

| Komponen · *Component* | Peran · *Role* | Analoginya · *Analogy* |
|---|---|---|
| **Retriever** | Mencari potongan informasi yang relevan dari basis pengetahuan · *Finds relevant passages in the knowledge base* | 🕵️ Detektif yang mengumpulkan petunjuk dan barang bukti · *The detective gathering clues and evidence* |
| **Generator** (LLM) | Menyusun jawaban yang runtut dari bukti tersebut · *Composes a coherent answer from that evidence* | ✍️ Pencerita yang merangkai fakta jadi cerita utuh · *The storyteller weaving facts into a narrative* |

Analogi versi saya: retriever itu seperti **pustakawan** yang mengambilkan halaman buku yang tepat, sedangkan generator seperti **penulis ringkasan** yang hanya boleh menulis dari halaman yang diberikan.<br>
*My own version: the retriever is like a **librarian** fetching the right book pages, and the generator is like a **summary writer** who may only write from the pages handed over.*

### ⛓️ 4. Rantai Komponen RAG · *The RAG Component Chain*

```
                              ┌──────────── JALUR INDEXING · Indexing path ────────────┐
External data ──▶ Chunking ──▶ Embedding model ──▶ Vector DB  (Chroma, Pinecone, Weaviate, Qdrant, Azure AI Search, …)
(PDF, API, DB)    (potong)     (teks → vektor)     (vektor + teks + metadata)
                                                        ▲
                              ┌─ JALUR TANYA · Query ───┼──────────────────────────────┐
Pertanyaan ──▶ Embedding ──▶ Retriever (cari top-k) ──▶ Ranker (urutkan ulang) ──▶ Augment prompt ──▶ Generator (LLM) ──▶ Jawaban + sumber
```

| Komponen · *Component* | Fungsinya · *What it does* |
|---|---|
| **External data** | Data di luar data latih LLM: API, *database*, repositori dokumen; formatnya bisa berkas, *record*, atau teks panjang.<br>*Data outside the LLM's training set: APIs, databases, document stores; files, records, or long text.* |
| **Embedding** | Model ML butuh angka, jadi teks diubah jadi vektor multi-dimensi. Teks bermakna mirip menghasilkan vektor yang berdekatan.<br>*ML models need numbers, so text becomes multi-dimensional vectors. Similar meaning → nearby vectors.* |
| **Vector DB** | Menyimpan *embedding* + ID-nya dan mendukung pencarian kemiripan yang cepat dan skalabel. Sebelum disimpan, data dipotong jadi ***chunk***.<br>*Stores embeddings + IDs and supports fast, scalable similarity search. Data is split into **chunks** before storing.* |
| **Retriever** | Mengubah pertanyaan jadi vektor, lalu mencari *chunk* terdekat di *vector DB*.<br>*Embeds the question and finds the nearest chunks in the vector DB.* |
| **Ranker** | Memberi skor/peringkat ulang pada hasil *retriever* agar yang paling relevan berada di atas (lihat *semantic ranking* di Sesi 13).<br>*Re-scores the retriever's results so the most relevant come first (see semantic ranking in Session 13).* |
| **Augment prompt** | Menempelkan *chunk* terpilih ke *prompt* bersama pertanyaan, dengan teknik *prompt engineering* (mis. "jawab hanya dari konteks").<br>*Puts the chosen chunks into the prompt with the question, using prompt engineering (e.g. "answer only from the context").* |
| **Generator** | LLM (mis. GPT) yang menyusun jawaban akhir sesuai pertanyaan dan fakta dari sumber.<br>*The LLM (e.g. GPT) composing the final answer from the question and source facts.* |

**Ukuran *chunk* · *Chunk size*.** Terlalu kecil → satu aturan terpecah dan konteksnya hilang. Terlalu besar → satu *chunk* berisi banyak topik, vektornya jadi "rata-rata" yang kabur, dan konteks LLM cepat penuh. *Overlap* (tumpang-tindih beberapa token antar-*chunk*) menjaga kalimat di perbatasan agar tidak terpotong maknanya.<br>
*Too small → a rule gets split and loses context. Too large → one chunk covers many topics, its vector becomes a blurry "average", and the LLM's context fills up fast. **Overlap** (a few tokens shared between chunks) keeps sentences at the boundary from losing their meaning.*

**Memperbarui data · *Keeping data current*.** Dokumen dan *embedding*-nya diperbarui secara *asynchronous*, baik **real-time** (langsung saat ada informasi baru) maupun **batch berkala** (harian/mingguan, lebih efisien untuk data besar). Inilah keunggulan utama RAG: pengetahuan diperbarui **tanpa melatih ulang model**.<br>
*Documents and their embeddings are updated asynchronously, either **real-time** (as soon as new info arrives) or in **periodic batches** (daily/weekly; more efficient for large data). This is RAG's key advantage: knowledge updates **without retraining the model**.*

### 💬 5. Alur Aplikasi Chat RAG · *RAG Chat App Flow*

```
User          Chat App              RAG (Retriever)          LLM
 │ 1. kirim pertanyaan ─▶│                     │                  │
 │                       │ 2. teruskan query ─▶│                  │
 │                       │                     │ 3. cari konteks, │
 │                       │                     │    kirim prompt ▶│
 │                       │◀──────────────────── 4. jawaban ───────│
 │◀─ 5. tampilkan jawaban│                     │                  │
```

### 🆚 6. RAG vs Fine-Tuning

| Aspek · *Aspect* | Fine-tuning | RAG |
|---|---|---|
| **Tujuan** · *Goal* | Menyesuaikan model ke tugas/domain tertentu dengan mengubah parameternya · *Adapt the model to a task/domain by changing its parameters* | Meningkatkan relevansi jawaban dengan menyisipkan informasi dari luar saat menjawab · *Improve answers by injecting outside info at answer time* |
| **Data latih** · *Training data* | Butuh data berlabel khusus tugas → lebih mahal dan lama · *Needs task-specific labelled data → more time & cost* | Cukup LLM *pre-trained* + basis pengetahuan · *Just a pre-trained LLM + a knowledge base* |
| **Adaptabilitas** · *Adaptability* | Makin spesialis untuk satu tugas · *More specialised for one task* | Tetap umum, bisa dipakai untuk banyak tugas · *Stays general across many tasks* |
| **Arsitektur** · *Architecture* | Parameter berubah, arsitektur tetap · *Parameters change, architecture stays* | Ditambah komponen *retrieval* di depan LLM standar · *Adds a retrieval component in front of a standard LLM* |
| **Pembaruan pengetahuan** · *Knowledge updates* | Latih ulang · *Retrain* | Perbarui dokumen/indeks · *Update documents/index* |

💡 Keduanya tidak saling meniadakan: *fine-tuning* cocok untuk mengubah **gaya/format** keluaran, RAG cocok untuk menambah **pengetahuan** yang sering berubah atau privat.<br>
*They aren't mutually exclusive: fine-tuning suits changing output **style/format**; RAG suits adding **knowledge** that changes often or is private.*

### ✅ 7. Manfaat & Penerapan · *Benefits & Applications*

- **Manfaat · *Benefits*:** jawaban lebih relevan dan akurat, fleksibel lintas domain tanpa *fine-tuning*, memanfaatkan basis pengetahuan yang sudah ada, bisa diperbarui kapan saja, meningkatkan **kepercayaan** pengguna karena ada sumbernya, organisasi bisa **mengontrol** sumber mana yang boleh dipakai, dan lebih hemat biaya.<br>
  *More relevant, accurate answers; works across domains without fine-tuning; reuses existing knowledge bases; updatable any time; builds user **trust** through sources; organisations **control** which sources are used; more cost-effective.*
- **Penerapan · *Applications*:** *chatbot* / *conversational AI*, sistem tanya-jawab dokumen, pembuatan konten yang butuh fakta dan statistik, serta kesehatan (akses literatur dan pedoman medis terbaru).<br>
  *Chatbots / conversational AI, document Q&A, content generation that needs facts and statistics, and healthcare (access to the latest medical literature and guidelines).*

### 🦜 8. Peta ke LangChain · *Mapping to LangChain*

Setiap komponen di atas punya padanan langsung di LangChain, yang kemudian dipraktikkan di [Sesi 15](../sesi-15-project-3-ai-chatbot-rag-azure/):<br>
*Each component above maps directly to a LangChain building block, put into practice in [Session 15](../sesi-15-project-3-ai-chatbot-rag-azure/):*

| Komponen RAG | LangChain |
|---|---|
| External data → teks | *Document loader* (mis. PDF) → objek `Document` (`page_content` + `metadata`) |
| Chunking | `RecursiveCharacterTextSplitter` (`chunk_size`, `chunk_overlap`) |
| Embedding | `HuggingFaceEmbeddings` / `AzureOpenAIEmbeddings` |
| Vector DB | `QdrantVectorStore`, `AzureSearch`, `Chroma`, … |
| Retriever | `vector_store.similarity_search_with_score(q, k=…)` / `.as_retriever()` |
| Augment prompt | `ChatPromptTemplate` |
| Generator | `AzureChatOpenAI` / `ChatOpenAI`, dirangkai dengan operator `\|` (LCEL) |

🎯 **Kapan dipakai · *When to use*:** pilih RAG ketika jawaban harus bersandar pada **dokumen spesifik** (kebijakan, regulasi, manual) yang bisa berubah, dan ketika pengguna perlu **melihat sumbernya**. Pastikan juga sistem bisa berkata "tidak ditemukan di dokumen" alih-alih menebak.<br>
*Choose RAG when answers must rest on **specific documents** (policies, regulations, manuals) that can change, and when users need to **see the source**. Make sure the system can say "not found in the documents" instead of guessing.*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | Mengikuti materi dan demo RAG di kelas<br>*Following the RAG lecture and in-class demo* | Dibahas di kelas · *Discussed in class*<br><sub>slide dari tutor tidak diunggah · *tutor slides not uploaded*</sub> | ✅ |

## 💡 Catatan & Referensi · *Notes & References*

- [Lewis et al. (2020): Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- [Microsoft Learn: RAG and generative AI in Azure AI Search](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview)
- [Microsoft Learn: RAG in Azure AI Foundry](https://learn.microsoft.com/azure/ai-foundry/concepts/retrieval-augmented-generation)
- [LangChain: Build a RAG app (tutorial)](https://python.langchain.com/docs/tutorials/rag/)
- [LangChain: Text splitters](https://python.langchain.com/docs/concepts/text_splitters/)
- [AWS: What is RAG?](https://aws.amazon.com/what-is/retrieval-augmented-generation/)

</div>

---

<div align="center">

<a href="../sesi-13-azure-ai-search-semantic-search/">← Sesi 13</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-15-project-3-ai-chatbot-rag-azure/">Sesi 15 →</a>

</div>
