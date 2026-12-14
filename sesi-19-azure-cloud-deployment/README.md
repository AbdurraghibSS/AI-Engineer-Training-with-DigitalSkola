<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 🌐 Sesi 19 — Azure Cloud Deployment

<img src="https://img.shields.io/badge/Sesi-19%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-9%20Desember%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/App%20Service%20%2F%20Container%20Apps-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="App Service / Container Apps"/> <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"/> <img src="https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white" alt="Vercel"/> <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"/>

<sub>🚀 Fase 4 · Agentic AI, Container & Deployment · <i>Phase 4 · Agentic AI, Containers & Deployment</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Rabu, 9 Desember 2026** · 19.15 – 21.15 WIB<br>
*Wednesday, December 9, 2026 · 7:15 – 9:15 PM (UTC+7)*

Men-<i>deploy</i> aplikasi AI ke Azure (mis. App Service atau Container Apps), termasuk konfigurasi dan <i>secret</i>.<br>
*Deploying AI applications to Azure (e.g. App Service or Container Apps), including configuration and secrets.*

## 🧠 Yang Dipelajari · *What I Learned*

Setelah image siap ([Sesi 18](../sesi-18-docker-azure-container-registry/)), pertanyaannya: dijalankan di mana, bagaimana *deploy* otomatis, bagaimana menyimpan *secret*, bagaimana memantaunya, dan bagaimana menjaga tagihan LLM. Materinya berbasis Azure; latihan *deploy* saya kerjakan di **Vercel** untuk Final Project SIAGA NUSA.<br>
*Once the image is ready (Session 18), the questions are: where does it run, how is deployment automated, where do secrets live, how is it monitored, and how is the LLM bill kept in check. The material is Azure-based; I practised deployment on **Vercel** for the SIAGA NUSA Final Project.*

### 🏠 1. Fondasi: Subscription, Resource Group, CLI · *Foundations*

- **Subscription** = akun penagihan; **resource group** = "folder" untuk satu proyek atau *environment*. Satu RG per proyek memudahkan pengelolaan dan penghapusan sekaligus.<br>
  ***Subscription** = billing account; **resource group** = a "folder" for one project or environment. One RG per project makes it easy to manage and delete everything at once.*
- **Azure CLI** membuat langkah yang sama bisa diulang dan dipakai di *pipeline*: `az login` → `az account set --subscription …` → `az group create …`.<br>
  ***Azure CLI** makes the same steps repeatable and usable in pipelines: `az login` → `az account set --subscription …` → `az group create …`.*

### 🚢 2. Memilih Platform Deploy · *Choosing a Deploy Platform*

| Platform | Ciri · *Character* | Pilih kalau · *Pick it when* |
|---|---|---|
| **Azure Container Apps** | *Serverless*, *auto-scale* sampai nol · *Serverless, scales to zero* | Microservice / beban naik-turun, tanpa mau mengurus *cluster* · *Microservices / spiky traffic, no cluster to manage* |
| **Azure Kubernetes Service** | Kontrol penuh lewat Kubernetes · *Full control via Kubernetes* | Beban besar dan tim paham Kubernetes · *Large workloads and a team that knows Kubernetes* |
| **Azure App Service** | Paling sederhana untuk web app/API (mendukung container) · *Simplest for web apps/APIs (supports containers)* | Aplikasi standar, ingin cepat jalan · *A standard app you want running fast* |

Ketiganya sama-sama menjalankan image Docker; bedanya ada di tingkat kontrol dan kerumitan operasional.<br>
*All three run Docker images; they differ in control and operational complexity.*

### 🔄 3. CI/CD

```
git push ─▶ CI: build & test ─▶ build & push image ke registry ─▶ CD: deploy ke cloud
```

**CI** menjalankan *build* dan tes otomatis setiap ada *push* supaya *bug* ketahuan lebih awal. **CD** men-*deploy* otomatis kalau semua lolos. Pilihan alatnya **GitHub Actions** (YAML di `.github/workflows`, menyatu dengan repo) atau **Azure DevOps Pipelines** (lebih luas untuk *enterprise* Microsoft).<br>
***CI** builds and tests on every push so bugs surface early. **CD** deploys automatically when everything passes. Tools: **GitHub Actions** (YAML in `.github/workflows`, lives with the repo) or **Azure DevOps Pipelines** (broader for Microsoft enterprises).*

### 🔐 4. Keamanan: Managed Identity, Key Vault, RBAC · *Security*

| Konsep · *Concept* | Inti · *Essence* |
|---|---|
| **Managed Identity** | Resource Azure mendapat identitas sendiri, jadi bisa mengakses layanan lain **tanpa menyimpan password/API key di kode** · *An Azure resource gets its own identity, accessing other services **without keys in code*** |
| **Key Vault** | Brankas untuk *secret*, *connection string*, dan sertifikat, terpisah dari kode · *A vault for secrets, connection strings, and certificates, separate from code* |
| **RBAC** | Siapa boleh melakukan apa, dengan prinsip ***least privilege***: mis. *Contributor* di satu RG, bukan *Owner* seluruh subscription · *Who can do what, with **least privilege**: e.g. Contributor on one RG, not Owner of the whole subscription* |

Polanya: aplikasi memakai Managed Identity untuk membaca Key Vault saat *runtime*, sehingga tidak ada *secret* yang di-*hardcode*.<br>
*The pattern: the app uses its Managed Identity to read Key Vault at runtime, so no secret is hard-coded.*

### 📈 5. Domain, HTTPS, dan Monitoring

- **Custom domain + HTTPS** wajib. Tanpa HTTPS, data yang dikirim pengguna (termasuk login) bisa disadap di tengah jalan. Banyak layanan Azure menyediakan sertifikat *managed* gratis.<br>
  ***Custom domain + HTTPS** are a must. Without HTTPS, user data (including logins) can be intercepted in transit. Many Azure services offer free managed certificates.*
- **Application Insights** mengumpulkan telemetri per *request* (waktu respons, *error*, panggilan dependensi); **Azure Monitor** menyatukan *dashboard*, *metric*, *log*, dan *alert* untuk semua resource.<br>
  ***Application Insights** collects per-request telemetry (response time, errors, dependency calls); **Azure Monitor** unifies dashboards, metrics, logs, and alerts across resources.*

### 💰 6. Biaya & Token LLM · *LLM Cost & Tokens*

LLM ditagih **per token** (input + output), bukan biaya tetap. Empat rem yang dibahas:<br>
*LLMs are billed **per token** (input + output), not a flat fee. Four brakes were covered:*

```
request ─▶ cek cache (sudah pernah?) ─▶ pilih model sesuai kebutuhan ─▶ LLM ─▶ dashboard biaya
                      └──────────── quota / rate limit sebagai jaring pengaman ────────────┘
```

1. **Model yang tepat:** model kecil untuk tugas sederhana, model besar hanya untuk *reasoning* rumit. · *Small models for simple tasks, big ones only for hard reasoning.*
2. **Caching:** pertanyaan dan konteks yang sama persis tidak perlu memanggil model lagi. · *Identical question + context needn't call the model again.*
3. **Quota / limit:** token per menit dan *rate limit*, supaya satu *bug* tidak membuat tagihan meledak. · *Tokens per minute and rate limits, so one bug can't blow up the bill.*
4. **Cost Management:** pantau pengeluaran dan pasang *budget alert*. · *Track spending and set budget alerts.*

### 🔁 7. Padanan yang Saya Pakai: SIAGA NUSA di Vercel · *My Equivalent: SIAGA NUSA on Vercel*

Saya tidak men-*deploy* ke Azure. Final Project saya ([SIAGA NUSA](https://github.com/AbdurraghibSS/SIAGA-NUSA)) di-*deploy* gratis tanpa kartu kredit dengan konsep yang sama:<br>
*I didn't deploy to Azure. My Final Project (SIAGA NUSA) is deployed for free, without a credit card, using the same concepts:*

| Materi Azure · *Azure topic* | Padanan di SIAGA NUSA · *Equivalent in SIAGA NUSA* |
|---|---|
| App Service / Container Apps | **Vercel Hobby** (region `sin1`): API FastAPI sebagai satu Vercel Function, dasbor `web/` lewat CDN · *FastAPI as one Vercel Function, dashboard via CDN* |
| Database & vector DB terkelola · *Managed DB & vector DB* | **Supabase Free** (PostGIS) + **Qdrant Cloud Free** (embedding dihitung server Qdrant) |
| CI/CD (GitHub Actions) | `ci.yml` menjalankan `pytest` di setiap *push*/PR; *workflow* terjadwal (snapshot tiap jam, peringatan tiap 15 menit, harian 05.30 WIB) dipicu **pg_cron Supabase**, karena *cron* GitHub sering terlambat · *scheduled workflows triggered by Supabase pg_cron, since GitHub cron often runs late* |
| Key Vault / Managed Identity | *Environment variable* Vercel + *secret* GitHub Actions; *token* pemicu disimpan di **Supabase Vault**; `.env` tidak pernah di-*commit* · *Vercel env vars + GitHub Actions secrets; trigger token in Supabase Vault* |
| HTTPS | Otomatis dari Vercel · *Automatic from Vercel* |
| Quota / rate limit biaya LLM · *LLM cost quotas* | Batas 10 pertanyaan/menit/IP dan batas harian global 300 pertanyaan ber-LLM; lewat batas, agent pindah ke mode hemat tanpa LLM · *10 questions/min/IP and a global daily cap of 300 LLM questions; past the cap, the agent falls back to a no-LLM mode* |
| Monitoring | Setiap percakapan agent tercatat di tabel `agent_logs` · *Every agent conversation is logged in `agent_logs`* |

🎯 **Pelajaran · *Lesson*:** platformnya bisa berganti (Azure ↔ Vercel/Supabase), tapi daftar periksanya sama: di mana aplikasi berjalan, bagaimana *deploy* otomatis dan dites, di mana *secret* disimpan, siapa boleh mengakses apa, bagaimana memantau, dan berapa batas biaya LLM-nya.<br>
*The platform can change (Azure ↔ Vercel/Supabase), but the checklist stays the same: where it runs, how it's auto-deployed and tested, where secrets live, who can access what, how it's monitored, and what caps the LLM bill.*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | *Deploy* ke Azure (Container Apps / App Service) dengan CLI, *secret*, dan monitoring<br>*Deploy to Azure (Container Apps / App Service) with CLI, secrets, and monitoring* | Tidak dikerjakan di Azure; diganti Vercel · *Not done on Azure; replaced by Vercel* | ➖ |
| 2 | *Deploy* gratis Final Project: Vercel + Supabase + Qdrant Cloud + GitHub Actions<br>*Free Final Project deployment: Vercel + Supabase + Qdrant Cloud + GitHub Actions* | [AbdurraghibSS/SIAGA-NUSA](https://github.com/AbdurraghibSS/SIAGA-NUSA) · [Final Project](../proyek/final-project/) | ✅ |

## 💡 Catatan & Referensi · *Notes & References*

- [Microsoft Learn: Azure Container Apps](https://learn.microsoft.com/azure/container-apps/)
- [Microsoft Learn: Azure App Service](https://learn.microsoft.com/azure/app-service/)
- [Microsoft Learn: Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)
- [Microsoft Learn: Managed identities for Azure resources](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/)
- [Microsoft Learn: Azure Cost Management](https://learn.microsoft.com/azure/cost-management-billing/)
- [GitHub Actions documentation](https://docs.github.com/actions)
- [Vercel: Python runtime](https://vercel.com/docs/functions/runtimes/python)

</div>

---

<div align="center">

<a href="../sesi-18-docker-azure-container-registry/">← Sesi 18</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-20-project-4-azure-ai-infrastructure/">Sesi 20 →</a>

</div>
