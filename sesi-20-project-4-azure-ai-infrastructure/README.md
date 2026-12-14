<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 🏗️ Sesi 20 — PROJECT 4 · Azure-Based AI Infrastructure

<img src="https://img.shields.io/badge/Sesi-20%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-11%20Desember%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/Microsoft%20Azure-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Microsoft Azure"/> <img src="https://img.shields.io/badge/Container%20Registry-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Container Registry"/> <img src="https://img.shields.io/badge/App%20Service%20%2F%20Container%20Apps-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="App Service / Container Apps"/> <img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker Hub"/> <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph"/>

<sub>🚀 Fase 4 · Agentic AI, Container & Deployment · <i>Phase 4 · Agentic AI, Containers & Deployment</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Jumat, 11 Desember 2026** · 19.15 – 21.15 WIB<br>
*Friday, December 11, 2026 · 7:15 – 9:15 PM (UTC+7)*

Proyek keempat: merancang dan menyiapkan infrastruktur AI di Azure dari <i>container</i> sampai <i>deployment</i>.<br>
*Fourth project: designing and provisioning AI infrastructure on Azure, from containers to deployment.*

🚀 **Halaman proyek · *Project page*:** [proyek/04-azure-ai-infrastructure](../proyek/04-azure-ai-infrastructure/)

## 🧠 Yang Dipelajari · *What I Learned*

Sesi ini merangkai [Sesi 16](../sesi-16-speech-information-extraction/)–[19](../sesi-19-azure-cloud-deployment/) menjadi dua jalur *end-to-end* untuk *backend* agent yang sama (FastAPI + LangGraph): **jalur Docker Hub** (image publik) dan **jalur Azure** (ACR → Container Apps → AI Search → Logic Apps → Monitor). Brief Mini Project 4 meminta jalur pertama.<br>
*This session chained Sessions 16–19 into two end-to-end paths for the same agent backend (FastAPI + LangGraph): the **Docker Hub path** (public image) and the **Azure path** (ACR → Container Apps → AI Search → Logic Apps → Monitor). The Mini Project 4 brief asks for the first one.*

### 🐳 1. Jalur Docker Hub: Kemas Sekali, Jalankan di Mana Saja · *Docker Hub Path: Package Once, Run Anywhere*

```
app.py + Dockerfile ─▶ docker build ─▶ docker tag <username>/<repo>:<tag> ─▶ docker push (repo publik)
        ─▶ hapus image lokal ─▶ docker pull dari nol ─▶ docker run ─▶ /health → {"status": "ok"}
```

- **Format tag menentukan tujuan push:** `<username-dockerhub>/<nama-repo>:<tag>`. Biasakan push dua tag, versi tetap (`1.0`) dan `latest`.<br>
  ***The tag format decides where the push goes:** `<dockerhub-username>/<repo>:<tag>`. Push two tags by habit, a fixed version (`1.0`) and `latest`.*
- **Bukti publik yang sebenarnya:** hapus semua image lokal, lalu `docker pull` dari nol. Kalau berhasil, image memang tersimpan di *cloud* dan bisa diambil siapa saja.<br>
  ***Real proof it's public:** delete every local image, then `docker pull` from scratch. If that works, the image really lives in the cloud and anyone can get it.*
- Pengguna cukup satu perintah `docker run`, tanpa Python, `pip install`, atau membaca kodenya.<br>
  *Users need one `docker run` command, with no Python, no `pip install`, and no need to read the code.*

### ☁️ 2. Jalur Azure: Empat Bagian yang Saling Terhubung · *Azure Path: Four Connected Parts*

| Bagian · *Part* | Layanan · *Service* | Poin penting · *Key points* |
|---|---|---|
| 1. *Deploy* | ACR → **Azure Container Apps** | *Ingress* ON, *target port* = port `EXPOSE` di Dockerfile (8000); auth ke ACR lewat *Secrets*; *env var* ditambahkan lalu **Save as a new revision**; hasilnya *Application URL* publik · *Ingress on, target port = the Dockerfile's EXPOSE port; env vars applied as a new revision* |
| 2. RAG | **Azure AI Search** (tier Free: 50 MB, 3 indeks) + Azure OpenAI | Dokumen → embedding → indeks; pertanyaan → `similarity_search` → konteks disisipkan ke *prompt* · *Docs → embeddings → index; question → similarity search → context into the prompt* |
| 3. Automasi | **Azure Logic Apps** (Consumption) | *Trigger* "When an HTTP request is received" → *action* HTTP `GET /health` ke Container App; polanya sama dengan n8n (*trigger → action*) tanpa server sendiri · *HTTP trigger → HTTP action; same trigger → action idea as n8n, with no server to run* |
| 4. Observability | **Azure Monitor + Application Insights** | Metric bawaan Container App (Requests, CPU, Memory, Replica); App Insights perlu Log Analytics Workspace dan `APPLICATIONINSIGHTS_CONNECTION_STRING` untuk telemetri per *request* · *Built-in metrics; App Insights needs a Log Analytics Workspace and the connection string for per-request telemetry* |

💡 Lonjakan di grafik *Requests* Container App berasal dari panggilan Logic App. Jadi monitoring sekaligus membuktikan bahwa keempat bagian benar-benar tersambung.<br>
*The spike in the Container App's Requests chart came from the Logic App call, so monitoring also proves all four parts are really connected.*

### 🧪 3. Brief Mini Project 4: Build & Deploy an AI Case Study to Docker Hub

```
Pilih studi kasus → Bangun pipeline → Input uji → Output → Uji kasus tak didukung → Dockerfile → Push publik → Pull dari nol
```

Tiga pilihan studi kasus: **A.** RAG assistant, **B.** chatbot sederhana, **C.** *speech assistant* (STT → LLM → TTS). Aturan utamanya sama dengan Project 3: **periksa hasil antara sebelum menilai hasil akhir** (`input buruk → proses buruk → output buruk`). Empat jenis uji wajib: input langsung, parafrase, bagian lain dari *scope*, dan input yang tidak didukung (harus ditolak, bukan dikarang).<br>
*Three case-study options: **A.** RAG assistant, **B.** simple chatbot, **C.** speech assistant (STT → LLM → TTS). The main rule matches Project 3: **check the intermediate result before judging the final output**. Four required tests: direct input, paraphrase, another part of the scope, and unsupported input (must be refused, not invented).*

Saya memilih **opsi C** dan membangun **asisten hitung suara** yang bisa bercakap: faster-whisper → agent LangGraph + 7 tool → Piper, dikemas sebagai image publik [`abdurraghib/asisten-hitung-suara:v1.0`](https://hub.docker.com/r/abdurraghib/asisten-hitung-suara) yang membawa modelnya sendiri. Detail, hasil uji, dan pelajarannya ada di [halaman proyek](../proyek/04-azure-ai-infrastructure/).<br>
*I chose **option C** and built a conversational **voice calculator assistant**: faster-whisper → LangGraph agent + 7 tools → Piper, packaged as a self-contained public image. Details, test results, and lessons are on the project page.*

### 🔁 4. Padanan Jalur Azure yang Saya Pakai · *My Equivalents for the Azure Path*

| Jalur Azure · *Azure path* | Yang saya pakai · *What I used* |
|---|---|
| ACR | Docker Hub (publik) · *Docker Hub (public)* |
| Azure Container Apps | Image dijalankan lokal dengan `docker run`; *deploy* web ke Vercel di Final Project · *Image run locally; web deployment on Vercel in the Final Project* |
| Azure AI Search (vector) | Qdrant (lokal di Project 3, Qdrant Cloud di Final Project) |
| Azure OpenAI | Model open-source lewat OpenRouter (Qwen) dan Gemini · *Open-source models via OpenRouter (Qwen) and Gemini* |
| Logic Apps (automasi terjadwal) | GitHub Actions dipicu pg_cron Supabase · *GitHub Actions triggered by Supabase pg_cron* |
| Monitor + App Insights | Panel "hasil antara" + `report.json` (Project 4), tabel `agent_logs` (Final Project) · *Intermediate-result panels + report.json; agent_logs table* |

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | **Mini Project 4**: studi kasus AI → Docker → push publik ke Docker Hub (opsi C, asisten hitung suara)<br>***Mini Project 4**: AI case study → Docker → public Docker Hub push (option C, voice calculator assistant)* | [proyek/04-azure-ai-infrastructure](../proyek/04-azure-ai-infrastructure/) · [Docker Hub](https://hub.docker.com/r/abdurraghib/asisten-hitung-suara) | ✅ |
| 2 | Tutorial jalur Azure *end-to-end* (Container Apps, AI Search, Logic Apps, Monitor)<br>*Azure end-to-end path tutorial* | Tidak dikerjakan di Azure; padanannya di tabel atas<br><sub>tutorial & kode *agentic-backend* dari tutor tidak diunggah · *tutor tutorials & agentic-backend code not uploaded*</sub> | ➖ |
| 3 | *Learning Progress Review* Fase 4 (Sesi 16–20) bersama Kelompok Blast Off<br>*Phase 4 Learning Progress Review (Sessions 16–20) with the Blast Off group* | Slide kelompok · *Group slides* | 🔄 |

## 💡 Catatan & Referensi · *Notes & References*

- [Docker: Build, tag, and publish an image](https://docs.docker.com/get-started/introduction/build-and-push-first-image/)
- [Microsoft Learn: Azure Container Apps](https://learn.microsoft.com/azure/container-apps/)
- [Microsoft Learn: Vector search in Azure AI Search](https://learn.microsoft.com/azure/search/vector-search-overview)
- [Microsoft Learn: Azure Logic Apps](https://learn.microsoft.com/azure/logic-apps/)
- [Microsoft Learn: Application Insights](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)

</div>

---

<div align="center">

<a href="../sesi-19-azure-cloud-deployment/">← Sesi 19</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-21-mlops-azure-ai-security/">Sesi 21 →</a>

</div>
