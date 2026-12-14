"""Agent LangGraph "Asisten hitung": LLM + tool perhitungan & konversi satuan, dengan riwayat percakapan.

Polanya sama dengan agentic-backend sesi 20: LLM -> (tool_calls?) -> tool_node -> LLM ... -> jawaban.
Dipanggil dari pipeline suara (speech.py) dengan teks hasil transkrip + riwayat giliran sebelumnya.
"""

import operator
import os
from typing import Annotated, Literal

from dotenv import load_dotenv
from langchain.messages import AIMessage, AnyMessage, HumanMessage, SystemMessage, ToolMessage
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from typing_extensions import TypedDict

# ============================================================
# 1. ENVIRONMENT
# ============================================================

load_dotenv()
ENABLED = bool(os.getenv("LLM_API_KEY"))  # tanpa key: asisten menjawab "belum tersambung", app tetap jalan
MODEL_NAME = os.getenv("LLM_MODEL_NAME", "-")

# Kalimat penolakan baku, supaya mudah dikenali di uji out-of-scope
REFUSAL = {
    "id": "Maaf, saya hanya bisa membantu perhitungan dan konversi satuan.",
    "en": "Sorry, I can only help with calculations and unit conversions.",
}

# ============================================================
# 2. TOOLS
# ============================================================


@tool
def add(a: float, b: float) -> float:
    """Jumlahkan dua bilangan (a + b)."""
    return a + b


@tool
def subtract(a: float, b: float) -> float:
    """Kurangkan dua bilangan (a - b)."""
    return a - b


@tool
def multiply(a: float, b: float) -> float:
    """Kalikan dua bilangan (a × b)."""
    return a * b


@tool
def divide(a: float, b: float) -> float | str:
    """Bagi dua bilangan (a ÷ b)."""
    if b == 0:
        return "Error: tidak bisa membagi dengan nol."
    return a / b


@tool
def percent_of(percent: float, value: float) -> float:
    """Hitung persen dari sebuah nilai, mis. 15 persen dari 250000 -> percent=15, value=250000."""
    return percent / 100 * value


@tool
def power(base: float, exponent: float) -> float:
    """Pangkatkan bilangan (base ^ exponent). Akar kuadrat = exponent 0.5."""
    return base**exponent


_UNITS = {  # satuan -> (dimensi, faktor ke satuan dasar)
    "km": ("panjang", 1000.0), "m": ("panjang", 1.0), "cm": ("panjang", 0.01),
    "mil": ("panjang", 1609.344), "ft": ("panjang", 0.3048), "inch": ("panjang", 0.0254),
    "kg": ("massa", 1.0), "g": ("massa", 0.001), "lb": ("massa", 0.45359237), "ons": ("massa", 0.1),
    "liter": ("volume", 1.0), "ml": ("volume", 0.001), "gallon": ("volume", 3.785411784),
}


@tool
def convert_unit(value: float, from_unit: str, to_unit: str) -> float | str:
    """Konversi satuan. Didukung: km, m, cm, mil, ft, inch, kg, g, lb, ons, liter, ml, gallon, celsius, fahrenheit, kelvin."""
    f, t = from_unit.lower().strip(), to_unit.lower().strip()
    temps = {"celsius", "fahrenheit", "kelvin"}
    if f in temps and t in temps:
        c = {"celsius": value, "fahrenheit": (value - 32) * 5 / 9, "kelvin": value - 273.15}[f]
        return {"celsius": c, "fahrenheit": c * 9 / 5 + 32, "kelvin": c + 273.15}[t]
    if f not in _UNITS or t not in _UNITS or _UNITS[f][0] != _UNITS[t][0]:
        return f"Error: konversi {from_unit} -> {to_unit} tidak didukung."
    return value * _UNITS[f][1] / _UNITS[t][1]


tools = [add, subtract, multiply, divide, percent_of, power, convert_unit]
tools_by_name = {t.name: t for t in tools}

# ============================================================
# 3. LLM
# ============================================================

llm_with_tools = None
if ENABLED:
    llm = ChatOpenAI(
        base_url=os.getenv("LLM_BASE_URL"),
        model=MODEL_NAME,
        api_key=os.getenv("LLM_API_KEY"),
        temperature=0,
        timeout=60,
        max_retries=2,
        extra_body={"reasoning": {"enabled": False}},
    )
    llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = """Kamu adalah asisten hitung suara yang ramah. Pengguna berbicara denganmu lewat suara,
dan jawabanmu akan dibacakan.

Aturan:
1. Tugasmu HANYA perhitungan (tambah, kurang, kali, bagi, persen, pangkat/akar) dan konversi satuan.
   Sapaan, ucapan terima kasih, salam penutup, dan pertanyaan tentang dirimu/kemampuanmu
   (mis. "kamu bisa bantu apa?", "kamu siapa?") TIDAK termasuk di luar cakupan: jawab singkat dan ramah,
   sebutkan contoh hal yang bisa kamu hitung, tanpa memanggil tool.
2. Setiap angka hasil WAJIB berasal dari tool. Jangan menghitung di kepala.
3. Kalau permintaan di luar itu (fakta umum, berita, saran, opini, dsb.), jangan dijawab.
   Balas persis dengan kalimat: "{refusal}"
4. Pakai riwayat percakapan untuk pertanyaan lanjutan (mis. "kalau 20 persen?" merujuk angka sebelumnya).
   Kalau angkanya tetap tidak lengkap atau tidak jelas, minta pengguna menyebutkannya lagi.
5. Jawab tepat besaran yang ditanyakan (mis. "potongan/diskon" = besar pengurangannya, bukan harga akhir).
   Kalau memanggil lebih dari satu tool, WAJIB sebutkan hasil setiap tool beserta artinya.
6. Jawab dalam Bahasa {lang_name} (bahasa pesan terakhir pengguna), singkat (1-2 kalimat), tanpa markdown/emoji.
7. Tulis angka dengan digit tanpa pemisah ribuan dan pakai titik untuk desimal (contoh: 37500, 12.5).
   Bulatkan maksimal 2 angka di belakang koma.
"""

# ============================================================
# 4. STATE
# ============================================================


class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int
    lang: str


# ============================================================
# 5. NODES
# ============================================================


def llm_call(state: MessagesState):
    lang = state.get("lang", "id")
    system = SYSTEM_PROMPT.format(refusal=REFUSAL[lang], lang_name="Indonesia" if lang == "id" else "Inggris")
    response = llm_with_tools.invoke([SystemMessage(content=system)] + state["messages"])
    return {"messages": [response], "llm_calls": state.get("llm_calls", 0) + 1}


def tool_node(state: MessagesState):
    result = []
    for call in state["messages"][-1].tool_calls:
        selected = tools_by_name.get(call["name"])
        try:
            observation = selected.invoke(call["args"]) if selected else f"Unknown tool: {call['name']}"
        except Exception as e:  # argumen salah dari LLM -> kembalikan error, biar LLM memperbaiki
            observation = f"Tool error: {e}"
        result.append(ToolMessage(content=str(observation), tool_call_id=call["id"]))
    return {"messages": result}


def should_continue(state: MessagesState) -> Literal["tool_node", "__end__"]:
    return "tool_node" if state["messages"][-1].tool_calls else END


# ============================================================
# 6. GRAPH
# ============================================================

builder = StateGraph(MessagesState)
builder.add_node("llm_call", llm_call)
builder.add_node("tool_node", tool_node)
builder.add_edge(START, "llm_call")
builder.add_conditional_edges("llm_call", should_continue, ["tool_node", END])
builder.add_edge("tool_node", "llm_call")
agent = builder.compile()


# ============================================================
# 7. ENTRY POINT UNTUK PIPELINE SUARA
# ============================================================


MAX_TURNS = 8  # giliran pengguna terakhir yang dikirim ke LLM


def _trim(history: list) -> list:
    """Potong riwayat di batas HumanMessage, supaya pasangan tool_call/ToolMessage tidak terpisah."""
    starts = [i for i, m in enumerate(history) if isinstance(m, HumanMessage)]
    if len(starts) <= MAX_TURNS:
        return list(history)
    return list(history[starts[-MAX_TURNS]:])


def ask(text: str, lang: str = "id", history: list | None = None) -> dict:
    """Satu giliran: riwayat + pesan baru -> jawaban, jejak tool giliran ini, dan riwayat terbaru."""
    if not ENABLED:
        raise RuntimeError("LLM_API_KEY belum diisi, asisten tidak tersedia.")
    past = _trim(history or [])
    out = agent.invoke(
        {"messages": past + [HumanMessage(content=text)], "llm_calls": 0, "lang": lang}, {"recursion_limit": 12}
    )
    new = out["messages"][len(past):]
    trace = []
    for m in new:
        for c in getattr(m, "tool_calls", None) or []:
            trace.append({"tool": c["name"], "args": c["args"], "id": c["id"]})
        if isinstance(m, ToolMessage):
            for t in trace:
                if t["id"] == m.tool_call_id:
                    t["result"] = m.content
    reply = out["messages"][-1].content
    if isinstance(reply, list):  # beberapa provider mengembalikan list blok konten
        reply = " ".join(b.get("text", "") for b in reply if isinstance(b, dict))
    reply = reply.strip()
    return {
        "reply": reply,
        "trace": [{k: v for k, v in t.items() if k != "id"} for t in trace],
        "llm_calls": out["llm_calls"],
        "refused": reply.startswith(REFUSAL[lang].rstrip(".")),
        "messages": list(history or []) + new,
    }


def greeting_message(text: str) -> AIMessage:
    """Sapaan pembuka dimasukkan ke riwayat supaya LLM tahu percakapan sudah dimulai."""
    return AIMessage(content=text)


if __name__ == "__main__":
    import sys

    h: list = []
    for q in sys.argv[1:] or ["Berapa 15 persen dari 250 ribu?", "Kalau 20 persen?"]:
        r = ask(q, "id", h)
        h = r["messages"]
        print(q, "->", r["reply"], r["trace"])
