<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 🐳 Sesi 18 — Docker untuk AI + Azure Container Registry

<img src="https://img.shields.io/badge/Sesi-18%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-7%20Desember%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"/> <img src="https://img.shields.io/badge/Container%20Registry-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Container Registry"/> <img src="https://img.shields.io/badge/Docker%20Hub-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker Hub"/>

<sub>🚀 Fase 4 · Agentic AI, Container & Deployment · <i>Phase 4 · Agentic AI, Containers & Deployment</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Senin, 7 Desember 2026** · 19.15 – 21.15 WIB<br>
*Monday, December 7, 2026 · 7:15 – 9:15 PM (UTC+7)*

Mengemas aplikasi AI ke dalam <i>container</i> Docker dan menyimpan <i>image</i>-nya di Azure Container Registry.<br>
*Packaging AI applications as Docker containers and storing the images in Azure Container Registry.*

## 🧠 Yang Dipelajari · *What I Learned*

Docker membungkus aplikasi beserta semua kebutuhannya (*library*, konfigurasi, bahkan model) menjadi satu paket yang berjalan sama di laptop, *server*, maupun *cloud*. Tidak ada lagi "di komputer saya kok jalan". Materi menutup dengan Azure Container Registry (ACR); saya memakai **Docker Hub** sebagai *registry*-nya.<br>
*Docker wraps an app with everything it needs (libraries, config, even models) into one package that runs the same on a laptop, a server, or the cloud. No more "it works on my machine". The session ended with Azure Container Registry (ACR); I used **Docker Hub** as my registry.*

### 📦 1. Dockerfile → Image → Container

```
Dockerfile (resep) ──docker build──▶ Image (cetakan) ──docker run──▶ Container (yang berjalan)
                                        │
                                        └──docker push──▶ Registry ──docker pull──▶ mesin lain
```

| Istilah · *Term* | Arti · *Meaning* |
|---|---|
| **Container vs VM** | Container berbagi kernel OS host, jadi jauh lebih ringan daripada VM yang membawa OS sendiri · *Containers share the host kernel, so they're far lighter than VMs that carry their own OS* |
| **Image** | Cetakan statis: aplikasi + *environment*-nya · *Static template: app + its environment* |
| **Container** | *Instance* image yang sedang berjalan · *A running instance of an image* |
| **Tag** | Penanda versi, mis. `asisten-hitung-suara:v1.0` · *Version label* |
| **Registry** | "GitHub untuk image": Docker Hub (publik) atau ACR (privat, terintegrasi Azure) · *"GitHub for images"* |

Instruksi dasar Dockerfile: `FROM` (base image), `COPY` (salin berkas), `RUN` (dijalankan saat *build*), `CMD` (dijalankan saat container hidup).<br>
*Basic Dockerfile instructions: `FROM` (base image), `COPY` (copy files), `RUN` (runs at build time), `CMD` (runs when the container starts).*

### 🧱 2. Kebiasaan Dockerfile yang Saya Pakai · *Dockerfile Habits I Used*

Dari image [Project 4](../proyek/04-azure-ai-infrastructure/Dockerfile) (asisten suara, 1,81 GB, model ikut di dalamnya):<br>
*From the Project 4 image (voice assistant, 1.81 GB, models included):*

```dockerfile
FROM python:3.12-slim                                  # base kecil
RUN useradd -m -u 1000 app                             # jangan jalan sebagai root
COPY requirements.txt .
RUN pip install -r requirements.txt                    # layer dependensi di-cache, kode bisa berubah tanpa reinstall
USER app
COPY speech.py .
RUN python -c "import speech; speech.download_models()"   # model dibenamkan → langsung jalan offline
ENV HF_HUB_OFFLINE=1
COPY agent.py cli.py app.py ./
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')"
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
```

- **Urutan layer penting.** Dependensi disalin dan diinstal lebih dulu, kode belakangan. Mengubah kode tidak memicu `pip install` ulang.<br>
  ***Layer order matters.** Dependencies are copied and installed first, code last. Editing code doesn't re-trigger `pip install`.*
- **Rahasia tidak boleh ikut ke image.** `.env` masuk `.dockerignore`, lalu key diberikan saat *runtime* lewat `--env-file`. Setelah *build*, isi `/app` saya periksa untuk memastikan tidak ada key yang ikut.<br>
  ***Secrets must never enter the image.** `.env` goes in `.dockerignore` and keys are passed at runtime via `--env-file`. After building, I checked `/app` to confirm no key slipped in.*
- **Pilih dependensi yang ringan.** Versi pertama memakai PyTorch + SeamlessM4T dan butuh unduhan model 5 GB saat pertama jalan. Versi akhir (CTranslate2 + ONNX, tanpa torch) cukup membawa model ±600 MB di dalam image.<br>
  ***Choose light dependencies.** The first version used PyTorch + SeamlessM4T and needed a 5 GB model download on first run. The final version (CTranslate2 + ONNX, no torch) carries just ±600 MB of models inside the image.*
- **Batasi memori saat menguji model besar** (`docker run --memory=6g`), supaya yang mati hanya container, bukan laptopnya.<br>
  ***Cap memory when testing big models** (`docker run --memory=6g`), so only the container dies, not the laptop.*

### 🧩 3. Docker Compose, Volume, dan Network

Aplikasi nyata biasanya terdiri dari beberapa container. **Compose** mendefinisikan semuanya dalam satu `docker-compose.yml` dan menjalankannya dengan `docker compose up`.<br>
*Real apps usually need several containers. **Compose** defines them all in one `docker-compose.yml` and starts them with `docker compose up`.*

| Konsep · *Concept* | Inti · *Essence* | Contoh di SIAGA NUSA · *Example in SIAGA NUSA* |
|---|---|---|
| **Multi-service** | Satu berkas, satu perintah · *One file, one command* | `db`, `qdrant`, `backend`, `mlflow`, `scheduler`, `frontend`, `tunnel` |
| **Volume** | Data disimpan di luar container, jadi tidak hilang saat container dibuat ulang · *Data lives outside the container, surviving re-creation* | `pgdata` (PostGIS), `qdrant_data` (indeks vektor) |
| **Network** | Default: container di network yang sama saling memanggil lewat nama *service* · *Default: containers on one network reach each other by service name* | Pengecualian: `network_mode: host` karena firewall laptop (ufw + VPN) memblokir network bridge Docker, jadi antar-service memanggil lewat `127.0.0.1` · *Exception: host networking because the laptop firewall blocked Docker's bridge network, so services call each other on `127.0.0.1`* |
| **Port mapping** | `-p host:container` untuk akses dari luar Docker · *for access from outside Docker* | Tidak dipakai di mode host; tiap service langsung *listen* di `127.0.0.1` · *Not used in host mode; each service listens on `127.0.0.1`* |
| **depends_on + healthcheck** | Service menunggu dependensinya sehat · *Services wait for healthy dependencies* | `backend`, `scheduler`, `frontend` menunggu `service_healthy` · *wait for `service_healthy`* |

### ☁️ 4. Azure Container Registry vs Docker Hub

| | Azure Container Registry | Docker Hub (yang saya pakai) |
|---|---|---|
| Visibilitas · *Visibility* | Privat penuh · *Fully private* | Publik (1 repo privat gratis) · *Public (1 free private repo)* |
| Login | `az acr login --name <registry>` atau *admin user* | `docker login` (password / *access token*) |
| Nama image · *Image name* | `<registry>.azurecr.io/app:1.0` | `<username>/app:1.0` |
| Integrasi · *Integration* | Langsung dipakai App Service, Container Apps, AKS · *Used directly by Azure services* | Bisa di-*pull* dari mana saja · *Pullable from anywhere* |
| Catatan Azure for Students · *Student note* | *Region* harus sesuai *policy*; tier **Basic** cukup untuk latihan · *Region must match the policy; **Basic** tier is enough* | — |

Alurnya sama untuk keduanya: `docker build` → `docker tag` (sesuai alamat registry) → login → `docker push`.<br>
*The flow is the same for both: `docker build` → `docker tag` (with the registry address) → log in → `docker push`.*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | Membuat ACR lalu *build* & *push* image ke sana<br>*Create an ACR and build & push an image to it* | Tidak dikerjakan di Azure; diganti Docker Hub · *Not done on Azure; replaced by Docker Hub* | ➖ |
| 2 | Dockerfile + *push* image publik ke Docker Hub (Mini Project 4)<br>*Dockerfile + public image push to Docker Hub (Mini Project 4)* | [Dockerfile](../proyek/04-azure-ai-infrastructure/Dockerfile) · [Docker Hub](https://hub.docker.com/r/abdurraghib/asisten-hitung-suara) | ✅ |
| 3 | Stack multi-service dengan Docker Compose (Final Project)<br>*Multi-service stack with Docker Compose (Final Project)* | [AbdurraghibSS/SIAGA-NUSA](https://github.com/AbdurraghibSS/SIAGA-NUSA) | ✅ |

## 💡 Catatan & Referensi · *Notes & References*

- [Docker: Get started](https://docs.docker.com/get-started/)
- [Docker: Dockerfile best practices](https://docs.docker.com/build/building/best-practices/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Docker: Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker Hub](https://docs.docker.com/docker-hub/)
- [Microsoft Learn: Azure Container Registry](https://learn.microsoft.com/azure/container-registry/)

</div>

---

<div align="center">

<a href="../sesi-17-agentic-ai-foundry-agent-service/">← Sesi 17</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-19-azure-cloud-deployment/">Sesi 19 →</a>

</div>
