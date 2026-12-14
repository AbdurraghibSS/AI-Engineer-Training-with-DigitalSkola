<div align="center">

<sub><a href="../">🏠 Beranda · <i>Home</i></a></sub>

# 🕹️ Sesi 17 — Agentic AI + Azure AI Foundry Agent Service

<img src="https://img.shields.io/badge/Sesi-17%20%2F%2023-1B2A6B?style=for-the-badge" alt="Sesi"/> <img src="https://img.shields.io/badge/Tanggal-4%20Desember%202026-0078D4?style=for-the-badge" alt="Tanggal"/> <img src="https://img.shields.io/badge/Status-Selesai%20%C2%B7%20Done-2EA043?style=for-the-badge" alt="Status"/>

<img src="https://img.shields.io/badge/Agentic%20AI-D63384?style=flat-square" alt="Agentic AI"/> <img src="https://img.shields.io/badge/Foundry%20Agent%20Service-0078D4?style=flat-square&logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGQ9Ik01LjQ4MyAyMS4zSDI0TDE0LjAyNSA0LjAxM2wtMy4wMzggOC4zNDcgNS44MzYgNi45MzhMNS40ODMgMjEuM3pNMTMuMjMgMi43TDYuMTA1IDguNjc3IDAgMTkuMjUzaDUuNTA1di4wMTRMMTMuMjMgMi43eiIvPjwvc3ZnPg%3D%3D" alt="Foundry Agent Service"/> <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangGraph"/>

<sub>🚀 Fase 4 · Agentic AI, Container & Deployment · <i>Phase 4 · Agentic AI, Containers & Deployment</i></sub>

</div>

---

<div align="justify">

## 📌 Tentang Sesi · *About This Session*

📅 **Jumat, 4 Desember 2026** · 19.15 – 21.15 WIB<br>
*Friday, December 4, 2026 · 7:15 – 9:15 PM (UTC+7)*

Konsep <i>AI agent</i> (<i>tool calling</i>, perencanaan, memori) dan membangunnya dengan Azure AI Foundry Agent Service.<br>
*AI agent concepts (tool calling, planning, memory) and building agents with Azure AI Foundry Agent Service.*

## 🧠 Yang Dipelajari · *What I Learned*

*Chatbot* menjawab satu kali per *prompt*. **Agent** bisa menjalankan beberapa langkah berturut-turut, yaitu merencanakan, memakai alat, dan mengingat konteks, sampai tugasnya selesai. Materi sesi ini memakai Azure AI Foundry Agent Service; praktiknya saya kerjakan dengan **LangGraph**.<br>
*A chatbot answers once per prompt. An **agent** runs several steps in a row (planning, using tools, remembering context) until the task is done. The session used Azure AI Foundry Agent Service; I practised with **LangGraph**.*

### 🧩 1. Tiga Komponen Agent · *Three Agent Components*

```
            ┌──────────── Memory (konteks percakapan) ◀──┐
User ─▶ Planner (LLM: langkah apa berikutnya?) ──▶ Tools ──┘ ─▶ ... ─▶ jawaban ─▶ User
            └──────── berulang sampai tugas selesai ────────┘
```

| Komponen · *Component* | Peran · *Role* | Di agent saya (Project 4) · *In my agent* |
|---|---|---|
| **Planner** | Memutuskan langkah dan urutannya · *Decides the steps and their order* | Node `llm_call`: LLM memilih tool atau langsung menjawab · *LLM picks a tool or answers* |
| **Tools** | Kemampuan tambahan: hitung, cari data, panggil API · *Extra abilities: compute, look up data, call APIs* | 7 tool hitung & konversi satuan · *7 calculation & unit tools* |
| **Memory** | Menyimpan konteks agar tidak "lupa" · *Keeps context so it doesn't "forget"* | Riwayat 8 giliran terakhir, dipotong di batas pesan pengguna · *Last 8 turns, cut at user-message boundaries* |

### 🛠️ 2. Function Calling: LLM Meminta, Program Menjalankan · *The LLM Asks, the Program Runs*

Poin terpenting sesi ini: **agent tidak menjalankan fungsi sendiri.** LLM hanya menyebutkan fungsi apa yang ingin dipanggil beserta argumennya; program kitalah yang menjalankannya, lalu hasilnya dikirim kembali ke LLM.<br>
*The key point of this session: **the agent doesn't run functions itself.** The LLM only names the function to call and its arguments; our program runs it and sends the result back to the LLM.*

```
1. definisikan fungsi ─▶ 2. daftarkan ke LLM ─▶ 3. LLM minta "percent_of(15, 250000)"
                                                          │
5. LLM menyusun jawaban ◀── 4. program menjalankan fungsi, hasil 37500 dikirim balik
```

Versi saya dengan LangGraph (diringkas dari [agent.py](../proyek/04-azure-ai-infrastructure/agent.py)):<br>
*My LangGraph version (condensed from agent.py):*

```python
@tool
def percent_of(percent: float, value: float) -> float:
    """Hitung persen dari sebuah nilai."""
    return percent / 100 * value

llm_with_tools = llm.bind_tools([percent_of, ...])        # langkah 2: daftarkan tool

def llm_call(state):                                      # Planner
    return {"messages": [llm_with_tools.invoke([system] + state["messages"])]}

def tool_node(state):                                     # program yang menjalankan tool
    return {"messages": [ToolMessage(str(tools_by_name[c["name"]].invoke(c["args"])),
                                     tool_call_id=c["id"])
                         for c in state["messages"][-1].tool_calls]}

graph = StateGraph(MessagesState)
graph.add_edge(START, "llm_call")
graph.add_conditional_edges("llm_call",                   # ada tool_calls? → jalankan tool
                            lambda s: "tool_node" if s["messages"][-1].tool_calls else END)
graph.add_edge("tool_node", "llm_call")                   # hasil tool kembali ke Planner
```

- Tanpa *tool use*, agent hanya bisa menjawab dari pengetahuan bawaannya. Dengan tool, agent tersambung ke data dan sistem nyata.<br>
  *Without tool use, an agent can only answer from built-in knowledge. Tools connect it to real data and systems.*
- **Angka wajib datang dari tool**, bukan dari "kepala" LLM. Jejak tool (nama, argumen, hasil) ditampilkan di UI supaya setiap angka bisa dilacak.<br>
  ***Numbers must come from tools**, not from the LLM's "head". The tool trace (name, arguments, result) is shown in the UI so every number can be traced.*

### 🧪 3. Foundry Portal, Playground, dan Client SDK

| Tahap · *Step* | Di Azure AI Foundry | Padanan saya · *My equivalent* |
|---|---|---|
| Membuat agent · *Create* | Pilih model, tulis instruksi/persona, pilih tool, tanpa kode · *Pick a model, write instructions, choose tools, no code* | `SYSTEM_PROMPT` + `bind_tools` di Python |
| Menguji · *Test* | *Playground* + *trace* langkah agent · *Playground + step trace* | `cli.py` + panel "hasil antara" di Streamlit |
| Memanggil dari aplikasi · *Call from an app* | Foundry SDK, panggil agent berdasarkan ID · *Foundry SDK, call by agent ID* | `agent.ask(teks, bahasa, riwayat)` |

Dengan Foundry, "otak" agent hidup di cloud, sehingga aplikasi *client* cukup mengurus tampilan. Dengan LangGraph, *graph*-nya ada di kode sendiri, sehingga lebih mudah diuji dan dibawa ke mana saja (termasuk ke dalam image Docker).<br>
*With Foundry, the agent's "brain" lives in the cloud and the client app only handles the UI. With LangGraph, the graph lives in my own code, so it's easier to test and to take anywhere (including into a Docker image).*

### 👥 4. Multi-Agent & Task Delegation

Untuk tugas besar, satu agent generalis bisa dipecah menjadi beberapa agent spesialis (riset → tulis → *review*) yang dikoordinasikan oleh *orchestrator*.<br>
*For large tasks, one generalist agent can be split into specialist agents (research → write → review) coordinated by an orchestrator.*

| Framework | Ciri · *Character* | Cocok untuk · *Good for* |
|---|---|---|
| **CrewAI** | Agent sebagai "kru" dengan peran & tugas · *Agents as a "crew" with roles & tasks* | Alur kerja berurutan yang jelas · *Clear sequential workflows* |
| **LangGraph** | Alur sebagai *graph* (node & edge) · *Flow as a graph (nodes & edges)* | Alur bercabang atau berulang · *Branching or looping flows* |
| **Semantic Kernel** | Orkestrasi AI dari Microsoft · *Microsoft's AI orchestration* | Integrasi dengan ekosistem Azure · *Azure ecosystem integration* |

### ⚠️ 5. Yang Saya Temukan Saat Membangun Agent · *What I Found While Building Agents*

- **Prompt harus eksplisit.** "Potongannya jadi berapa?" sempat dijawab dengan harga akhir, dan "kamu bisa bantu apa?" sempat ditolak sebagai di luar cakupan. Keduanya beres setelah aturannya ditulis dengan jelas.<br>
  ***Prompts must be explicit.** "How much is the discount?" was once answered with the final price, and "what can you help with?" was once refused as out of scope. Both were fixed by writing the rules clearly.*
- **Tool benar belum tentu rencana benar.** Pada soal belanja bertingkat, semua hasil tool benar, tapi LLM lupa mengenakan pajak ke barang yang baru ditambahkan. Planner tetap perlu diuji, bukan hanya tool-nya.<br>
  ***Correct tools don't guarantee a correct plan.** In a multi-step shopping question, every tool result was right, but the LLM forgot to apply tax to the newly added item. The planner needs testing too, not just the tools.*
- Di **SIAGA NUSA** (Final Project), agent Gemini memakai *function calling* native dengan 9 tool *read-only*, maksimal 5 putaran, dan setiap angka di jawaban dicocokkan dengan hasil tool. Polanya sama, framework-nya berbeda.<br>
  *In **SIAGA NUSA** (Final Project), a Gemini agent uses native function calling with 9 read-only tools, at most 5 rounds, and every number in the answer is matched against tool results. Same pattern, different framework.*

## 📝 Tugas · *Assignments*

| # | Tugas · *Assignment* | Berkas · *Files* | Status |
|:-:|---|---|:-:|
| 1 | Membuat & menguji agent di Azure AI Foundry portal / SDK<br>*Build & test an agent in the Azure AI Foundry portal / SDK* | Tidak dikerjakan di Azure; diganti agent LangGraph · *Not done on Azure; replaced by a LangGraph agent* | ➖ |
| 2 | Agent dengan *tool calling* + memori (LangGraph, 7 tool, riwayat percakapan)<br>*Agent with tool calling + memory (LangGraph, 7 tools, conversation history)* | [proyek/04-azure-ai-infrastructure/agent.py](../proyek/04-azure-ai-infrastructure/agent.py) | ✅ |
| 3 | Agent *function calling* di Final Project (Gemini, 9 tool *read-only*)<br>*Function-calling agent in the Final Project (Gemini, 9 read-only tools)* | [AbdurraghibSS/SIAGA-NUSA](https://github.com/AbdurraghibSS/SIAGA-NUSA) | ✅ |

## 💡 Catatan & Referensi · *Notes & References*

- [Microsoft Learn: Azure AI Foundry](https://learn.microsoft.com/azure/ai-foundry/)
- [LangGraph (GitHub)](https://github.com/langchain-ai/langgraph)
- [CrewAI (GitHub)](https://github.com/crewAIInc/crewAI)
- [Semantic Kernel (GitHub)](https://github.com/microsoft/semantic-kernel)

</div>

---

<div align="center">

<a href="../sesi-16-speech-information-extraction/">← Sesi 16</a> &nbsp;·&nbsp; <a href="../">🏠 Beranda</a> &nbsp;·&nbsp; <a href="../sesi-18-docker-azure-container-registry/">Sesi 18 →</a>

</div>
