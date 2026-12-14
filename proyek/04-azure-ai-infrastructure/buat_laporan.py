"""Laporan PDF Mini Project 4 (gaya sama dengan laporan Mini Project 3, ReportLab A4).

# butuh: pip install reportlab pypdf (hanya untuk laporan, tidak masuk image)
python buat_laporan.py . --demo outputs/bukti/demo_*.png --bukti outputs/bukti/dockerhub_repo.png
"""

import argparse
import io
import json
import re
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    KeepTogether,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ap = argparse.ArgumentParser()
ap.add_argument("proj", type=Path)
ap.add_argument("--bukti", nargs="*", type=Path, default=[], help="screenshot Docker Hub / docker run")
ap.add_argument("--demo", nargs="*", type=Path, default=[], help="screenshot uji langsung lewat mikrofon")
args = ap.parse_args()
P = args.proj

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Sans", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Italic", F + "DejaVuSans-Oblique.ttf"))
pdfmetrics.registerFont(TTFont("Mono", F + "DejaVuSansMono.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily  # noqa: E402

registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Italic", boldItalic="Sans-Bold")

NAVY = colors.HexColor("#1B2A6B")
BLUE = colors.HexColor("#0078D4")
GREY = colors.HexColor("#5B6270")
LIGHT = colors.HexColor("#F2F5FA")
LINE = colors.HexColor("#D5DBE5")
GREEN = colors.HexColor("#1F7A3A")
RED = colors.HexColor("#B3261E")

ss = {
    "title": ParagraphStyle("title", fontName="Sans-Bold", fontSize=17, leading=21, textColor=NAVY),
    "sub": ParagraphStyle("sub", fontName="Sans", fontSize=9.5, leading=13, textColor=GREY),
    "h": ParagraphStyle("h", fontName="Sans-Bold", fontSize=12, leading=16, textColor=NAVY, spaceBefore=10, spaceAfter=4),
    "b": ParagraphStyle("b", fontName="Sans", fontSize=9.3, leading=13.2, alignment=TA_LEFT, spaceAfter=4),
    "small": ParagraphStyle("small", fontName="Sans", fontSize=8, leading=10.5, textColor=GREY),
    "cell": ParagraphStyle("cell", fontName="Sans", fontSize=8, leading=10.3),
    "cellb": ParagraphStyle("cellb", fontName="Sans-Bold", fontSize=8, leading=10.3),
    "flow": ParagraphStyle("flow", fontName="Sans", fontSize=8.6, leading=12, textColor=NAVY, backColor=LIGHT,
                           borderPadding=(5, 6, 5, 6), spaceBefore=4, spaceAfter=6),
    "mono": ParagraphStyle("mono", fontName="Mono", fontSize=7.3, leading=9.6, backColor=LIGHT,
                           borderPadding=(5, 6, 5, 6), spaceBefore=3, spaceAfter=6),
}


def p(t, s="b"):
    return Paragraph(t, ss[s])


def c(t, bold=False):
    return Paragraph(t, ss["cellb" if bold else "cell"])


def table(rows, widths, header=True, zebra=True):
    data = [[c(x, bold=header and i == 0) if isinstance(x, str) else x for x in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    st = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]
    if header:
        st += [("BACKGROUND", (0, 0), (-1, 0), LIGHT), ("LINEBELOW", (0, 0), (-1, 0), 0.8, NAVY)]
    t.setStyle(TableStyle(st))
    return t


report = json.loads((P / "outputs/percakapan/report.json").read_text())
log = (P / "outputs/percakapan.log").read_text()
R = {Path(t["input"]).stem: t for t in report}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tools(t):
    if not t.get("agent"):
        return "—"
    tr = t["agent"]["trace"]
    if not tr:
        return "— (tanpa tool)"
    out = []
    for x in tr:
        args_ = ", ".join(str(v) for v in x["args"].values())
        res = x.get("result", "")
        res = res[:-2] if res.endswith(".0") else (f"{float(res):.2f}" if re.fullmatch(r"[\d.]+", res) else res)
        out.append(f"<font name='Mono' size='7.2'>{x['tool']}({args_})</font> → {res}")
    return "<br/>".join(out)


W = A4[0] - 36 * mm
story = []

# ------------------------------------------------------------------ kepala
story += [
    p("Mini Project 4 — Asisten Hitung Suara", "title"),
    p("Build &amp; Deploy an AI Case Study to Docker Hub · AI Engineer Digital Skola × Microsoft Azure", "sub"),
    Spacer(1, 8),
]
info = [
    [c("<b>Nama</b>"), c("Abdur Raghib S. Suweleh"), c("<b>Tanggal</b>"), c("14 Desember 2026")],
    [c("<b>Opsi</b>"), c("C · Speech Assistant (STT → LLM → TTS)"), c("<b>Status</b>"), c("<font color='#1F7A3A'><b>9/9 uji skrip sesuai harapan</b></font> + uji mic langsung")],
    [c("<b>Docker Hub</b>"), c("<link href='https://hub.docker.com/r/abdurraghib/asisten-hitung-suara' color='#0078D4'>hub.docker.com/r/abdurraghib/asisten-hitung-suara</link> (public) · image "
                               "<font name='Mono' size='7.5'>abdurraghib/asisten-hitung-suara:v1.0</font>"), c(""), c("")],
    [c("<b>Repo</b>"), c("<link href='https://github.com/AbdurraghibSS/AI-Engineer-Training-with-DigitalSkola' color='#0078D4'>github.com/AbdurraghibSS/AI-Engineer-Training-with-DigitalSkola</link><br/>folder proyek/04-azure-ai-infrastructure"),
     c(""), c("")],
]
t = Table(info, colWidths=[20 * mm, 88 * mm, 17 * mm, W - 125 * mm])
t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
                       ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                       ("SPAN", (1, 2), (3, 2)), ("SPAN", (1, 3), (3, 3))]))
story += [t, Spacer(1, 6)]

story += [
    p("Ringkasan", "h"),
    p("Asisten suara percakapan untuk <b>perhitungan sehari-hari dan konversi satuan</b>. Asisten menyapa lebih dulu, "
      "mendengarkan pertanyaan lisan dalam Bahasa Indonesia atau Inggris, lalu sebuah <b>agent LangGraph</b> menghitung "
      "dengan <b>tool</b> (bukan menebak angka) dan menjawab kembali dengan suara. Konteks percakapan diingat, jadi "
      "pertanyaan lanjutan seperti <i>“kalau diskonnya 20 persen?”</i> bisa dijawab. Audio yang tidak layak (hening, bising, "
      "bahasa lain, transkrip ragu) dan topik di luar hitungan ditolak dengan sopan, lengkap dengan alasan teknisnya. "
      "Aplikasi dikemas sebagai image Docker publik yang membawa modelnya sendiri, sehingga bisa langsung dijalankan "
      "tanpa source code."),
    p("<b>Alur:</b> audio suara → cek audio → deteksi bahasa + VAD → transkrip (STT) → agent LangGraph ⇄ tools "
      "→ teks jawaban → angka jadi kata → suara (TTS) → verifikasi audio jawaban → audio jawaban", "flow"),
]

# ------------------------------------------------------------------ 1 studi kasus
story += [
    p("1 · Studi kasus &amp; scope", "h"),
    p("<b>Opsi C (Speech Assistant)</b> dengan LLM di tengah pipeline, dibuat sebagai asisten percakapan, bukan "
      "sekadar STT → TTS sekali jalan. Input berupa rekaman suara pendek (≤ 30 detik) atau ketikan. Klip uji skrip dibuat "
      "dengan TTS supaya tesnya bisa diulang persis (§5); asisten juga diuji langsung lewat mikrofon di UI (§6)."),
    table([
        ["Dalam scope", "Di luar scope (harus ditolak)"],
        ["• Tambah, kurang, kali, bagi, persen, pangkat/akar<br/>• Diskon / potongan harga, pertanyaan lanjutan dari konteks<br/>"
         "• Konversi satuan panjang, massa, volume, suhu<br/>• Sapaan, terima kasih, pertanyaan tentang kemampuan asisten<br/>"
         "• Bahasa Indonesia dan Inggris (deteksi otomatis)",
         "• Pertanyaan pengetahuan umum, berita, opini<br/>• Bahasa selain Indonesia/Inggris<br/>"
         "• Audio hening, terlalu pendek/panjang, hanya derau<br/>• Transkrip dengan keyakinan rendah"],
    ], [W / 2, W / 2]),
    Spacer(1, 4),
    p("<b>Catatan proses.</b> Versi pertama dicoba sebagai <i>speech-to-speech</i> langsung dengan SeamlessM4T (Meta). "
      "Teks terjemahannya benar, tetapi suara bahasa Indonesia yang dihasilkan sulit dipahami: saat ditranskripsi ulang, "
      "kemiripannya hanya 0,35–0,53 (mis. “museum <i>dibuka besok</i> pagi” terdengar “museum <i>dapong</i> pagi”). "
      "Karena itu pipeline diganti menjadi STT → agent → TTS dengan Piper, dan skor verifikasinya naik ke 0,95–1,00."),
]

# ------------------------------------------------------------------ 2 stack
story += [
    p("2 · Stack teknologi", "h"),
    table([
        ["Komponen", "Teknologi", "Keterangan"],
        ["STT", "faster-whisper <font name='Mono' size='7.2'>small</font> (CTranslate2, int8)", "Open-source (MIT), jalan di CPU; beam search 5"],
        ["Deteksi bahasa &amp; ucapan", "Whisper language ID + Silero VAD", "Probabilitas bahasa, segmen ucapan, P(no speech)"],
        ["Agent", "LangGraph <font name='Mono' size='7.2'>StateGraph</font>: llm_call ⇄ tool_node", "Pola sama dengan agentic-backend sesi 20, plus riwayat percakapan"],
        ["LLM", "qwen/qwen3.6-35b-a3b lewat OpenRouter", "Endpoint OpenAI-compatible (langchain-openai), temperature 0"],
        ["Tools", "add, subtract, multiply, divide, percent_of, power, convert_unit", "Semua angka hasil wajib dari tool"],
        ["Normalisasi teks", "num2words", "37500 → “tiga puluh tujuh ribu lima ratus” sebelum TTS"],
        ["TTS", "Piper (ONNX): id_ID-news_tts-medium, en_US-lessac-medium", "±0,1–0,3 detik per jawaban di CPU"],
        ["UI", "Streamlit (<font name='Mono' size='7.2'>st.chat_input(accept_audio=True)</font>)", "Chat suara/ketik + panel hasil antara"],
        ["Container", "Docker, python:3.12-slim, user non-root, healthcheck", "Model dibenamkan di image (offline), 1,81 GB"],
        ["Registry", "Docker Hub (public)", "abdurraghib/asisten-hitung-suara"],
    ], [30 * mm, 68 * mm, W - 98 * mm]),
]

# ------------------------------------------------------------------ 3 pipeline
story += [
    p("3 · Pipeline &amp; gerbang input", "h"),
    p("Setiap langkah menyimpan hasil antara. Pipeline berhenti di gerbang pertama yang gagal, sehingga agent "
      "tidak pernah menerima transkrip yang tidak meyakinkan."),
    table([
        ["#", "Langkah", "Implementasi", "Tolak jika"],
        ["1", "Cek audio", "durasi, RMS (dBFS), % clipping", "&lt; 0,5 s · &gt; 30 s · RMS &lt; −45 dBFS"],
        ["2", "Deteksi bahasa", "Whisper LID; probabilitas <i>ms</i> digabung ke <i>id</i>", "bahasa lain ≥ 50% · id/en &lt; 0,5"],
        ["3", "Transkrip", "faster-whisper + VAD; keyakinan = exp(rata-rata log-prob token)", "VAD kosong · P(no speech) &gt; 0,6 · keyakinan &lt; 0,4"],
        ["4", "Agent", "LangGraph + 7 tool + riwayat 8 giliran terakhir", "di luar scope → kalimat penolakan baku"],
        ["5", "TTS", "angka → kata (num2words), Piper per bahasa", "—"],
        ["6", "Verifikasi", "audio jawaban ditranskripsi ulang lalu dibandingkan dengan teksnya", "kemiripan &lt; 0,7 → peringatan"],
    ], [7 * mm, 25 * mm, 80 * mm, W - 112 * mm]),
]

# ------------------------------------------------------------------ 4 output antara
blk = log.split("=== 02_hitung_langsung.wav")[1].split("===")[0]
blk = "=== 02_hitung_langsung.wav" + blk.rstrip()
blk = re.sub(r"  ✅ audio.*\n", "", blk)
story += [KeepTogether([
    p("4 · Contoh hasil antara (diperiksa sebelum mempercayai jawaban)", "h"),
    p("Output <font name='Mono'>cli.py</font> untuk satu giliran. Transkrip, keyakinan, dan jejak tool menunjukkan dari mana "
      "angka jawaban berasal; baris <i>round-trip</i> membuktikan suara jawaban memang mengucapkan teks tersebut "
      "(Whisper menulis ulang “tiga puluh tujuh ribu lima ratus” sebagai “37.500”, jadi keduanya dinormalisasi dulu)."),
    Preformatted(blk.replace("  waktu (s)", "  waktu (s)"), ss["mono"], maxLineLength=118),
])]

# ------------------------------------------------------------------ 5 uji
def row(no, jenis, key, note=""):
    t = R[key]
    inp = esc(t["transcript"]) if t.get("transcript") else "<i>(tidak ada ucapan)</i>"
    if key == "07_bahasa_jepang":
        inp = "<i>すみません、一番近い駅はどこですか？</i>"
    if t["status"] == "rejected":
        ver = f"<font color='#B3261E'>ditolak: {t['reason']}</font>"
    else:
        ver = f"{t['roundtrip_sim']:.2f}".replace(".", ",")
    return [no, jenis, f"“{inp}”" + (f"<br/><font size='7' color='#5B6270'>{note}</font>" if note else ""),
            tools(t), f"“{esc(t['reply'])}”", ver]


rows = [
    ["#", "Jenis uji (brief)", "Input (transkrip)", "Jejak tool", "Jawaban asisten (diucapkan)", "Verif."],
    row("0", "Sapaan", "01_sapaan"),
    row("1", "Langsung", "02_hitung_langsung"),
    row("2", "Parafrase", "03_hitung_parafrase", "angka diambil dari hasil tool giliran 1 di riwayat"),
    row("3a", "Bagian lain: konteks", "04_lanjutan", "harga 250 ribu tidak disebut, diambil dari konteks"),
    row("3b", "Bagian lain: bahasa &amp; tool lain", "05_konversi_en"),
    row("4", "Di luar scope", "06_luar_topik"),
]
story += [
    p("5 · Input uji &amp; output", "h"),
    p("Sembilan klip dijalankan sebagai <b>satu percakapan berurutan</b> (riwayat dibawa antargiliran), setelah sapaan "
      "pembuka asisten. Kolom <i>Verif.</i> = kemiripan teks jawaban dengan transkrip ulang audio jawaban (1,00 = identik)."),
    table(rows, [8 * mm, 21 * mm, 44 * mm, 37 * mm, 49 * mm, W - 159 * mm]),
    Spacer(1, 3),
    p("Audio pertanyaan dan audio jawaban asisten <b>dilampirkan di dalam PDF ini</b> (panel <i>Attachments</i> / ikon klip "
      "di pembaca PDF): <font name='Mono' size='7.5'>tanya_*.wav</font> dan <font name='Mono' size='7.5'>jawab_*.wav</font>. "
      "Waktu proses per giliran ±4–6 detik di CPU laptop (STT ±2,5 s, agent ±1–2 s, TTS ±0,2 s).", "small"),
]


# ------------------------------------------------------------------ 6 uji mic langsung
if args.demo:
    live = [
        ["Pertanyaan (transkrip STT)", "Jawaban asisten", "Cek manual"],
        ["“berapa 256 di tambah 253 di kali 2”", "762", "<font color='#1F7A3A'>✓</font> 256 + 253 × 2 = 762 (perkalian lebih dulu)"],
        ["“Saya membeli sebuah laptop dengan harga Rp 12.500.000 … keyboard … Rp 750.000. Berapa total yang harus saya bayar?”",
         "13250000", "<font color='#1F7A3A'>✓</font> 12.500.000 + 750.000"],
        ["“Total tadi belum termasuk pajak 11%, jadi berapa total semuanya?”", "14707500",
         "<font color='#1F7A3A'>✓</font> 13.250.000 × 1,11 (pakai konteks)"],
        ["“… speaker dengan harga Rp560.000 dan … diskon sebesar 10 persen. Jadi berapa yang harus saya bayar semua termasuk pajak”",
         "15211500", "<font color='#B3261E'>✗</font> = 14.707.500 + 504.000: pajak 11% tidak dikenakan ke speaker. "
         "Seharusnya (13.250.000 + 504.000) × 1,11 = <b>15.266.940</b>"],
        ["“Saya mendapat diskon total … sebesar 20%, jadi berapa yang harus saya bayar sekarang?”", "12169200",
         "<font color='#1F7A3A'>✓</font> 15.211.500 × 0,8 (konsisten, tapi mewarisi selisih baris sebelumnya)"],
    ]
    imgs = []
    from reportlab.lib.utils import ImageReader

    col = (W - 8 * mm) / len(args.demo)
    for img in args.demo:
        iw, ih = ImageReader(str(img)).getSize()
        imgs.append(Image(str(img), width=col, height=col * ih / iw))
    shots = Table([imgs], colWidths=[col + 8 * mm / len(args.demo)] * len(args.demo))
    shots.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BOX", (0, 0), (-1, -1), 0.4, LINE),
                               ("INNERGRID", (0, 0), (-1, -1), 0.4, LINE)]))
    story += [
        p("6 · Uji langsung lewat mikrofon (UI Streamlit, suara asli)", "h"),
        p("Percakapan bebas dengan suara sendiri lewat tombol 🎙️ di UI, termasuk soal cerita bertingkat yang memakai "
          "konteks giliran sebelumnya. Setiap jawaban dicek ulang secara manual:".replace("🎙️ ", "mikrofon ")),
        table(live, [72 * mm, 22 * mm, W - 94 * mm]),
        Spacer(1, 4),
        shots,
        p("Screenshot UI: transkrip suara pengguna (bubble kiri, dengan audio rekaman dan panel “STT: hasil antara”) dan "
          "jawaban asisten (teks + audio TTS + panel “Agent &amp; TTS: hasil antara”).", "small"),
        p("<b>Temuan:</b> semua angka dari tool benar, tetapi pada soal ke-4 LLM salah menyusun langkah "
          "(pajak hanya dihitung untuk belanja sebelumnya). Kesalahan seperti ini hanya ketahuan kalau jawabannya "
          "diperiksa, bukan dipercaya begitu saja. Perbaikan berikutnya: minta agent merangkum rumus lengkap sebelum "
          "memanggil tool, atau menyebut setiap komponen (subtotal, diskon, pajak) dalam jawaban."),
    ]

# ------------------------------------------------------------------ 7 edge
edge = [["Input", "Hasil antara", "Gerbang", "Jawaban asisten (diucapkan)"]]
for key, label in (("07_bahasa_jepang", "Bahasa Jepang"), ("08_derau", "Derau 4 s, −18 dBFS"), ("09_hening", "Hening 3 s")):
    t = R[key]
    if key == "07_bahasa_jepang":
        mid = "top-1 <i>ja</i> 98%"
    elif key == "08_derau":
        mid = f"RMS {t['audio']['rms_dbfs']} dBFS (sekeras ucapan); top-1 bahasa <i>nn</i> 38%; VAD: 0 segmen"
    else:
        mid = f"RMS {t['audio']['rms_dbfs']} dBFS"
    edge.append([label, mid, f"<font color='#B3261E'>{t['reason']}</font>", f"“{esc(t['reply'])}”"])
edge.append(["Pertanyaan umum (uji 4)", "transkrip jelas (keyakinan 0,78), 0 tool", "agent: di luar scope",
             f"“{esc(R['06_luar_topik']['reply'])}”"])
story += [KeepTogether([
    p("7 · Edge case: asisten tidak menebak", "h"),
    table(edge, [32 * mm, 62 * mm, 30 * mm, W - 124 * mm]),
    Spacer(1, 3),
    p("Derau keras tidak bisa dibedakan dari ucapan lewat volume saja (−18 dBFS, setara klip ucapan), tetapi VAD "
      "tidak menemukan satu pun segmen ucapan, sehingga tidak ada transkrip yang diteruskan ke agent. Penolakan "
      "diucapkan dalam bahasa percakapan yang sedang berjalan.", "small"),
])]

# ------------------------------------------------------------------ 7 docker
cmd = """docker pull abdurraghib/asisten-hitung-suara:v1.0
docker run -p 8501:8501 --env-file .env abdurraghib/asisten-hitung-suara:v1.0   # buka http://localhost:8501

# uji tanpa UI (CLI di dalam image)
docker run --rm --env-file .env abdurraghib/asisten-hitung-suara:v1.0 \\
    python cli.py samples/02_hitung_langsung.wav samples/04_lanjutan.wav samples/07_bahasa_jepang.wav"""
sec7 = [
    p("8 · Docker Hub", "h"),
    p("Repository publik: <link href='https://hub.docker.com/r/abdurraghib/asisten-hitung-suara' color='#0078D4'>"
      "<b>https://hub.docker.com/r/abdurraghib/asisten-hitung-suara</b></link>, tag <font name='Mono'>v1.0</font>. "
      "Image berisi kode, sampel uji, model Whisper small (int8), dan dua suara Piper, sehingga langsung jalan offline "
      "tanpa source code. Kunci API <b>tidak</b> ada di image; pengguna membawa <font name='Mono'>.env</font> sendiri "
      "(<font name='Mono'>LLM_BASE_URL</font>, <font name='Mono'>LLM_MODEL_NAME</font>, <font name='Mono'>LLM_API_KEY</font>). "
      "Tanpa kunci, aplikasi tetap jalan dan memberi tahu bahwa agent belum tersambung."),
    Preformatted(cmd, ss["mono"]),
]
story += sec7
for img in args.bukti:
    from reportlab.lib.utils import ImageReader

    iw, ih = ImageReader(str(img)).getSize()
    story += [Image(str(img), width=W, height=W * ih / iw),
              p("Halaman repository di Docker Hub: tag v1.0 sudah ter-push, repository publik "
                "(akun memakai 0 dari 1 kuota repository privat).", "small"), Spacer(1, 4)]

# ------------------------------------------------------------------ 8 pelajaran
story += [
    p("9 · Pelajaran", "h"),
    p("• <b>Teks benar ≠ suara benar.</b> Verifikasi round-trip yang menangkap kualitas suara S2S yang buruk; tanpa "
      "langkah ini, kegagalannya hanya terasa saat didengar."),
    p("• <b>Periksa transkrip sebelum menilai jawaban.</b> Pada versi awal, ASR greedy mendengar “how many "
      "<i>kilometers</i>” sebagai “how many <i>miles</i>”, dan agent dengan yakin menjawab pertanyaan yang salah. "
      "Beam search memperbaikinya, dan kesalahan itu hanya terlihat karena transkrip antara ditampilkan."),
    p("• <b>Prompt agent harus eksplisit.</b> “Potongannya jadi berapa?” sempat dijawab dengan harga akhir; "
      "“kamu bisa bantu apa?” sempat ditolak sebagai di luar scope. Keduanya beres setelah aturannya ditulis jelas."),
    p("• <b>Model besar di laptop CPU:</b> memuat checkpoint 4,8 GB sempat memicu OOM. Pipeline akhir hanya butuh "
      "±1,2 GB RAM, siap dalam 3 detik, dan image-nya bisa membawa model sendiri."),
]


def footer(cv, doc):
    cv.saveState()
    cv.setFont("Sans", 7.5)
    cv.setFillColor(GREY)
    cv.drawString(18 * mm, 10 * mm, "Mini Project 4 · Asisten Hitung Suara · Abdur Raghib S. Suweleh")
    cv.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Halaman {doc.page}")
    cv.restoreState()


buf = io.BytesIO()
doc = SimpleDocTemplate(buf, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=17 * mm,
                        title="Mini Project 4 — Asisten Hitung Suara", author="Abdur Raghib S. Suweleh",
                        subject="Build & Deploy an AI Case Study to Docker Hub")
doc.build(story, onFirstPage=footer, onLaterPages=footer)

# lampirkan audio tanya/jawab
w = PdfWriter(clone_from=PdfReader(io.BytesIO(buf.getvalue())))
w.add_attachment("jawab_00_sapaan_pembuka.wav", (P / "outputs/percakapan/00_sapaan.wav").read_bytes())
for wav in sorted((P / "samples").glob("*.wav")):
    w.add_attachment(f"tanya_{wav.name}", wav.read_bytes())
    ans = P / "outputs/percakapan" / f"{wav.stem}.jawaban.wav"
    if ans.exists():
        w.add_attachment(f"jawab_{wav.name}", ans.read_bytes())
out = P / "Mini Project 4 - Asisten Hitung Suara.pdf"
with open(out, "wb") as f:
    w.write(f)
print(out, out.stat().st_size // 1024, "KB")
