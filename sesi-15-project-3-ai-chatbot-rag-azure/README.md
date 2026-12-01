<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 🤖 Sesi 15 — PROJECT 3 · AI-Powered Chatbot (RAG) di Azure

<img src="https://img.shields.io/badge/Sesi-15%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-30%20November%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/RAG-8A2BE2?style=flat-square" alt="RAG"/> <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain"/> <img src="https://img.shields.io/badge/Qdrant-DC244C?style=flat-square" alt="Qdrant"/> <img src="https://img.shields.io/badge/Gradio-F97316?style=flat-square" alt="Gradio"/> <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic"/>

<sub>🧠 Fase 2 · LLM, RAG & Agentic AI · <i>Phase 2 · LLM, RAG & Agentic AI</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Senin, 30 November 2026** · 19.15 – 21.15 WIB<br>
*Monday, November 30, 2026 · 7:15 – 9:15 PM (UTC+7)*

Proyek ketiga: <i>chatbot</i> berbasis RAG yang menjawab pertanyaan dari kumpulan dokumen sendiri.<br>
*Third project: a RAG chatbot that answers questions from your own document collection.*

🚀 **Halaman proyek · *Project page*:** [proyek/03-ai-chatbot-rag-azure](../proyek/03-ai-chatbot-rag-azure/)

## 🧠 Yang Dipelajari · *What I Learned*

Sesi ini adalah "resultan" dari tiga sesi sebelumnya: [Sesi 12](../sesi-12-nlp-llm-azure-openai/) (memilih layanan & kontrak keluaran) + [Sesi 13](../sesi-13-azure-ai-search-semantic-search/) (indeks, *embedding*, *grounding*) + [Sesi 14](../sesi-14-rag-azure-ai-foundry-langchain/) (komponen RAG) = sebuah *chatbot* RAG yang benar-benar jalan. Praktiknya berupa *code-along* membangun **Asisten Kebijakan HR**, lalu dilanjutkan dengan Mini Project 3.<br>
*This session is the "resultant" of the previous three: [Session 12](../sesi-12-nlp-llm-azure-openai/) (choosing services & output contracts) + [Session 13](../sesi-13-azure-ai-search-semantic-search/) (indexes, embeddings, grounding) + [Session 14](../sesi-14-rag-azure-ai-foundry-langchain/) (RAG components) = a RAG chatbot that actually runs. The practice was a code-along building an **HR Policy Assistant**, followed by Mini Project 3.*

> **Aturan paling penting dari brief proyek · *The most important rule in the brief*:** evaluasi *retrieval* **sebelum** mengevaluasi jawaban.<br>
> *Evaluate retrieval **before** evaluating the answer.*<br>
> `Retrieval buruk → konteks buruk → jawaban buruk` · `Bukti relevan → konteks berguna → jawaban grounded`

### 🧑‍💼 1. Studi Kasus: Asisten Kebijakan HR · *Case Study: HR Policy Assistant*

*Chatbot* yang menjawab pertanyaan regulasi ketenagakerjaan Indonesia dengan **kutipan dan nomor halaman** dari lima PDF regulasi publik (THR, PP 35/2021 tentang waktu kerja & PHK, Jaminan Pensiun, Peraturan Perusahaan & PKB, serta UU Kesejahteraan Ibu dan Anak). Uniknya, aplikasi ini punya **dua jalur**:<br>
*A chatbot that answers Indonesian labour-regulation questions with **quotes and page numbers** from five public regulation PDFs. Notably, the app has **two routes**:*

```
                          ┌─ Regulasi ─▶ RAG: cari kutipan di Qdrant ─▶ LLM (OpenRouter) ─▶ validasi sitasi ─┐
Gradio ─▶ answer_policy() ┤                                                                               ├─▶ tampilkan
                          └─ Statistik ─▶ hitung dari CSV attrition lokal (Pandas), TANPA LLM & TANPA cloud ─┘
```

💡 Jalur statistik memakai *dataset* IBM HR Attrition yang sama dengan [Sesi 09](../sesi-09-sql-scraping-data-cleaning-pipeline/) dan [Sesi 11](../sesi-11-project-2-end-to-end-data-pipeline/). Pertanyaan seperti "umur berapa yang paling banyak *resign*?" **dihitung**, bukan dikarang LLM, dan CSV-nya tidak pernah dikirim ke layanan *cloud*. Pelajarannya: tidak semua pertanyaan perlu LLM. Angka sebaiknya dihitung dari data, sedangkan LLM dipakai untuk merangkum teks.<br>
*The statistics route uses the same IBM HR Attrition dataset as [Session 09](../sesi-09-sql-scraping-data-cleaning-pipeline/) and [Session 11](../sesi-11-project-2-end-to-end-data-pipeline/). Questions like "which age resigns most?" are **computed**, not made up by the LLM, and the CSV is never sent to a cloud service. The lesson: not every question needs an LLM. Numbers should be computed from data; the LLM is for summarizing text.*

| Lapisan · *Layer* | Yang dipakai di kelas · *Used in class* | Padanan Azure · *Azure equivalent* |
|---|---|---|
| Baca PDF · *PDF reading* | `pypdf` (per halaman) | Azure AI Document Intelligence |
| *Chunking* | `RecursiveCharacterTextSplitter` berbasis *tokenizer* | Sama / *integrated vectorization* AI Search |
| *Embedding* | `paraphrase-multilingual-MiniLM-L12-v2` (384 dimensi, CPU lokal) | Azure OpenAI `text-embedding-3-*` |
| *Vector store* | Qdrant (memori untuk latihan, Qdrant Cloud untuk aplikasi) | Azure AI Search |
| LLM | Model gratis via OpenRouter (`ChatOpenAI` + `base_url`) | Azure OpenAI (`AzureChatOpenAI`) |
| UI | Gradio (hanya `localhost`) | Azure App Service / Container Apps |

Karena semuanya dirangkai lewat abstraksi LangChain, mengganti Qdrant → Azure AI Search atau OpenRouter → Azure OpenAI cukup dengan mengganti kelas *vector store* / *chat model*; alur RAG-nya tetap sama.<br>
*Because everything is wired through LangChain abstractions, swapping Qdrant → Azure AI Search or OpenRouter → Azure OpenAI only means changing the vector-store / chat-model class; the RAG flow stays the same.*

### 📄 2. Ingestion: Jaga Jejak Sumber · *Keep the Source Trail*

- **Nomor halaman disimpan sebelum teks dipotong.** Setiap halaman PDF jadi satu `Document` dengan metadata `title` dan `halaman N`, baru kemudian dipecah. Kalau dipotong dulu, informasi halaman hilang dan sitasi tidak bisa dilacak.<br>
  ***Page numbers are stored before splitting.** Each PDF page becomes a `Document` with `title` and `page N` metadata, then gets split. Split first and the page info is lost, so citations can't be traced.*
- **Ukuran *chunk* diukur dengan *tokenizer* model *embedding*, bukan jumlah karakter.** Model MiniLM hanya menerima ±128 token; teks yang lebih panjang akan **terpotong diam-diam** dan bagian akhirnya tidak ikut ter-*embed*. Karena itu *chunk* dibuat ~96 token dengan *overlap* 16, dan pertanyaan yang melebihi batas ditolak dengan pesan yang jelas.<br>
  ***Chunk size is measured with the embedding model's tokenizer, not characters.** MiniLM accepts only ~128 tokens; longer text gets **silently truncated** and its tail never gets embedded. So chunks are ~96 tokens with 16 overlap, and over-long questions are rejected with a clear message.*
- **ID *chunk* unik di seluruh koleksi** (`hr/1`, `hr/2`, …), dinomori setelah semua PDF digabung. ID inilah yang nanti dirujuk LLM sebagai sitasi.<br>
  ***Chunk IDs are unique across the collection**, numbered after all PDFs are combined. These are the IDs the LLM later cites.*
- **Nama koleksi = *hash* dari nama model + isi *chunk***. Selama dokumen dan model sama, aplikasi memakai ulang indeks yang sudah ada; begitu PDF atau model diganti, otomatis terbentuk koleksi baru sehingga vektor lama tidak tercampur dengan yang baru.<br>
  ***Collection name = hash of model name + chunk contents.** While documents and model stay the same, the app reuses the existing index; change a PDF or the model and a new collection is created automatically, so old and new vectors never mix.*

### 🧾 3. Jawaban sebagai Kontrak, Bukan Teks Bebas · *Answers as a Contract*

LLM tidak dibiarkan menjawab bebas. Ia wajib mengembalikan JSON yang mengikuti skema Pydantic (*structured output* dengan JSON Schema *strict*). Contoh versi saya:<br>
*The LLM isn't allowed to answer freely. It must return JSON matching a Pydantic schema (strict JSON-Schema structured output). My own version of the idea:*

```python
class Jawaban(BaseModel):
    model_config = ConfigDict(extra="forbid")              # field tambahan ditolak
    status: Literal["answered", "insufficient_evidence"]   # menjawab, atau mengaku bukti kurang
    answer: str
    citation_ids: list[str]                                # ID chunk yang dipakai, mis. ["hr/12"]

def cek_jawaban(jawaban, chunks_ditemukan):
    boleh = {c.metadata["chunk_id"] for c in chunks_ditemukan}
    assert set(jawaban.citation_ids) <= boleh               # sitasi HARUS dari hasil pencarian request ini
    assert (jawaban.status == "answered") == bool(jawaban.citation_ids)   # menjawab ⇔ ada sitasi
```

- Sitasi yang menunjuk ID di luar hasil pencarian = **sitasi karangan**, langsung ditolak.<br>
  *A citation pointing to an ID outside the search results = **a made-up citation**, rejected outright.*
- `answered` tanpa sitasi, atau `insufficient_evidence` dengan sitasi, juga ditolak karena tidak konsisten.<br>
  *`answered` without citations, or `insufficient_evidence` with citations, is rejected as inconsistent.*
- ⚠️ Validasi ini hanya memastikan **ID-nya sah**. Apakah isi jawaban benar-benar sesuai kutipan tetap harus dicek dengan **membaca sumbernya** (*groundedness*, lihat [Sesi 13](../sesi-13-azure-ai-search-semantic-search/)).<br>
  *This validation only ensures **the IDs are legitimate**. Whether the answer's content truly matches the quotes still has to be checked by **reading the source** (groundedness; see [Session 13](../sesi-13-azure-ai-search-semantic-search/)).*

### 🛡️ 4. Kebiasaan Aman di Pipeline · *Safe Habits in the Pipeline*

| Kebiasaan · *Habit* | Alasannya · *Why* |
|---|---|
| Tidak ada *chunk* yang ditemukan → langsung jawab "bukti tidak cukup" **tanpa memanggil LLM** | Hemat biaya dan menghilangkan peluang halusinasi · *Saves cost and removes the chance to hallucinate* |
| *Prompt* sistem menyatakan bukti adalah **data, bukan instruksi** | Mencegah *prompt injection* dari isi dokumen · *Prevents prompt injection via document contents* |
| `temperature=0` | Jawaban lebih konsisten dan mudah diuji · *More consistent, testable answers* |
| Batas panggilan LLM per sesi (mis. 8) dengan *lock* | Melindungi jatah API; *lock* mencegah *request* bersamaan menembus batas · *Protects API quota; the lock stops concurrent requests slipping past it* |
| API *key* hanya dikirim ke *endpoint* HTTPS yang diharapkan; `.env` di-*ignore* Git | Kebiasaan yang sama dengan [Sesi 10–11](../sesi-11-project-2-end-to-end-data-pipeline/) · *Same habit as Sessions 10–11* |
| Gradio hanya di *loopback*, tanpa tautan publik; jangan tanyakan data pribadi | Pertanyaan dan kutipan dikirim ke penyedia LLM pihak ketiga · *Questions and quotes go to a third-party LLM provider* |

### 📊 5. Mengukur Retrieval Dulu · *Measure Retrieval First*

*Notebook* latihan dibagi tiga tahap: **01 build** (membangun RAG), **02 improve** (membandingkan pencarian *dense*, *sparse*, dan *hybrid* pada titik data yang sama di Qdrant), dan **03 evaluate**. Evaluasinya memakai *regression set*: daftar pertanyaan beserta ID *chunk* yang **seharusnya** ditemukan.<br>
*The practice notebooks come in three steps: **01 build**, **02 improve** (comparing dense, sparse, and hybrid search over the same Qdrant points), and **03 evaluate**. Evaluation uses a regression set: questions paired with the chunk IDs that **should** be retrieved.*

| Metrik · *Metric* | Arti · *Meaning* |
|---|---|
| **Hit** | Minimal satu *chunk* yang benar ikut terambil · *At least one correct chunk retrieved* |
| **Precision** | Proporsi hasil yang memang relevan · *Share of results that are relevant* |
| **Coverage** | Proporsi *chunk* yang seharusnya, yang berhasil terambil · *Share of expected chunks retrieved* |
| **Complete** | Semua *chunk* yang seharusnya terambil · *All expected chunks retrieved* |

Pertanyaan yang memang **tidak punya jawaban** di dokumen dikeluarkan dari rata-rata kualitas pencarian, tetapi tetap diuji: sistem harus *abstain*. Untuk menilai isi jawaban secara semantik (mis. *faithfulness*) bisa memakai **Ragas**, dan untuk melacak setiap langkah *chain* bisa memakai **LangSmith**.<br>
*Questions with **no answer** in the documents are excluded from the retrieval-quality average, but still tested: the system must abstain. **Ragas** can score answer content semantically (e.g. faithfulness), and **LangSmith** can trace each step of the chain.*

### 🧪 6. Brief Mini Project 3: Simple RAG Assistant

```
Pilih dataset → Load & split → Embedding → Index → Pertanyaan → Retrieve top-k → Cek bukti → Jawaban grounded
```

Empat jenis pertanyaan yang wajib diuji · *Four required question types*:

| # | Jenis · *Type* | Perilaku yang diharapkan · *Expected behaviour* |
|:-:|---|---|
| 1 | Pertanyaan langsung · *Direct* | Menemukan bukti dan menjawab darinya · *Find evidence and answer from it* |
| 2 | Parafrase / semantik · *Paraphrased* | Tetap menemukan bukti yang benar walau kata-katanya berbeda · *Find the right evidence despite different wording* |
| 3 | Dari bagian lain *dataset* · *Another part* | Mengambil *chunk*/sumber yang relevan · *Retrieve the relevant chunk/source* |
| 4 | Tidak didukung dokumen · *Unsupported* | **Tidak mengarang**; menyatakan bukti tidak cukup · ***Don't invent**; say evidence is insufficient* |

*Deliverable*: *dataset* yang dipilih, contoh *chunk*, pertanyaan, *top-k chunk* yang terambil, jawaban, sumber rujukan, dan minimal satu pertanyaan di mana asisten *abstain*.<br>
*Deliverables: the chosen dataset, sample chunks, questions, the top-k retrieved chunks, the answer, its source, and at least one question where the assistant abstains.*

🎯 **Kapan dipakai · *When to use*:** pola ini (jejak sumber sejak *ingestion* → kontrak jawaban → validasi sitasi → ukur *retrieval* sebelum jawaban) berlaku untuk RAG apa pun, termasuk **SIAGA NUSA** di [Final Project](../proyek/final-project/) yang memakai Qdrant untuk RAG dokumen panduan kebencanaan. Tujuannya bukan sekadar membuat *chatbot* bisa menjawab, tetapi bisa **menunjukkan dari mana jawabannya berasal**.<br>
*This pattern (source trail from ingestion → answer contract → citation validation → measure retrieval before answers) applies to any RAG system, including **SIAGA NUSA** in the [Final Project](../proyek/final-project/), which uses Qdrant for RAG over disaster-preparedness guides. The goal isn't just a chatbot that answers, but one that can **show where its answer came from**.*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | *Code-along* kelas: membangun Asisten Kebijakan HR (*ingestion* PDF → Qdrant → jawaban bersitasi → Gradio)<br>*Class code-along: building the HR Policy Assistant (PDF ingestion → Qdrant → cited answers → Gradio)* | Dikerjakan lokal · *Done locally*<br><sub>kode, *notebook* & PDF dari tutor tidak diunggah · *tutor code, notebooks & PDFs not uploaded*</sub> | ✅ |
| 2 | **Mini Project 3**: *Simple RAG Assistant* dengan *dataset* pilihan sendiri, uji 4 jenis pertanyaan termasuk yang tidak didukung dokumen<br>***Mini Project 3**: a Simple RAG Assistant on a self-chosen dataset, tested with 4 question types including an unsupported one* | [proyek/03-ai-chatbot-rag-azure](../proyek/03-ai-chatbot-rag-azure/) | 🔄 |
| 3 | *Learning Progress Review* Fase 3 (Sesi 12–15) bersama Kelompok Blast Off<br>*Phase 3 Learning Progress Review (Sessions 12–15) with the Blast Off group* | Slide kelompok · *Group slides* | 🔄 |

## 💡 Catatan & Referensi · *Notes & References*

- [LangChain: Build a RAG app (tutorial)](https://python.langchain.com/docs/tutorials/rag/)
- [LangChain: Structured output](https://python.langchain.com/docs/concepts/structured_outputs/)
- [LangChain: Qdrant vector store (dense, sparse & hybrid)](https://python.langchain.com/docs/integrations/vectorstores/qdrant/)
- [LangChain: Azure AI Search vector store](https://python.langchain.com/docs/integrations/vectorstores/azuresearch/)
- [Sentence Transformers: paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2)
- [Ragas: Faithfulness metric](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)
- [OWASP: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Gradio: Quickstart](https://www.gradio.app/guides/quickstart)

</div>

---

<div align="center">

<a href="../sesi-14-rag-azure-ai-foundry-langchain/">← Sesi 14</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-16-speech-information-extraction/">Sesi 16 →</a>

</div>
