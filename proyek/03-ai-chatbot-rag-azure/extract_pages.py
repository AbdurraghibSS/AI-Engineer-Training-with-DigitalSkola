"""Ekstrak 4 bab buku saku BNPB menjadi teks per halaman (data/processed/pages.jsonl).

Halaman yang hanya berisi gambar (tanpa lapisan teks) dibaca dengan OCR Tesseract
bahasa Indonesia, jadi butuh `tesseract` dan paket bahasa `ind` di sistem.

    python extract_pages.py [path_pdf]
"""

import json
import unicodedata
import re
import sys
from pathlib import Path

import pymupdf
import pytesseract
from PIL import Image

ROOT = Path(__file__).parent
PDF = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/raw/buku-saku-bnpb-2019.pdf"
OUT = ROOT / "data/processed/pages.jsonl"

# Rentang halaman PDF (1-based, inklusif). Nomor halaman buku = halaman PDF - 2.
DOKUMEN = {
    "gempa_bumi": ("Gempa Bumi", 16, 19),
    "tsunami": ("Tsunami", 20, 26),
    "banjir": ("Banjir", 34, 41),
    "tanah_longsor": ("Tanah Longsor", 42, 46),
}
OFFSET_HALAMAN_BUKU = 2
MIN_KATA_TEKS = 15  # di bawah ini dianggap halaman gambar -> OCR

# Baris header/footer yang berulang di setiap halaman
BUANG = re.compile(r"^(TANGGAP TANGKAS TANGGUH|MENGHADAPI BENCANA|SIAGA BENCANA|BNPB|www\.bmkg\.go\.id|\d{1,3})$")
# Sisa ikon/logo yang terbaca OCR sebagai 2-3 huruf kapital di awal/akhir baris, mis. "BN Saat Bencana", "Pascabencani IS"
SAMPAH_OCR = re.compile(r"^(?:[A-Z]{2,3}\s+)|(?:\s+[A-Z]{2,3})$")
KOREKSI_OCR = {"Pascabencani": "Pascabencana", "jambatan": "jembatan"}
# Footer kadang menempel jadi satu blok, mis. "TANGGAP TANGKAS TANGGUH MENGHADAPI BENCANA 20"
FOOTER = re.compile(r"(\d{1,3}\s+)?(TANGGAP TANGKAS TANGGUH|MENGHADAPI BENCANA)(\s+\d{1,3})?")


def rapikan(paragraf: list[str], ocr: bool) -> str:
    hasil = []
    for p in paragraf:
        p = FOOTER.sub("", " ".join(unicodedata.normalize("NFKC", p).split())).strip()
        if ocr:
            p = SAMPAH_OCR.sub("", p).strip()
            for salah, benar in KOREKSI_OCR.items():
                p = p.replace(salah, benar)
        if len(p.strip("\"'“”‘’.,- ")) <= 3 or BUANG.match(p):
            continue
        # Kalimat yang terpotong antarblok: blok sebelumnya belum berakhir tanda baca, blok ini huruf kecil
        if hasil and hasil[-1][-1] not in ".:!?)" and p[0].islower():
            hasil[-1] += " " + p
        else:
            hasil.append(p)
    return "\n\n".join(hasil)


def teks_halaman(page: pymupdf.Page) -> tuple[str, str]:
    # Blok PyMuPDF kira-kira setara paragraf; baris di dalam blok digabung jadi satu kalimat utuh.
    blok = [b[4] for b in sorted(page.get_text("blocks"), key=lambda b: (b[1], b[0])) if b[6] == 0]
    teks = rapikan(blok, ocr=False)
    if len(teks.split()) >= MIN_KATA_TEKS:
        return teks, "teks"
    pix = page.get_pixmap(dpi=300)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    ocr = pytesseract.image_to_string(img, lang="ind")
    return rapikan(ocr.split("\n\n"), ocr=True), "ocr"


def main() -> None:
    doc = pymupdf.open(PDF)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as f:
        for doc_id, (judul, awal, akhir) in DOKUMEN.items():
            for no in range(awal, akhir + 1):
                teks, metode = teks_halaman(doc[no - 1])
                rec = {
                    "doc_id": doc_id,
                    "judul": judul,
                    "halaman_pdf": no,
                    "halaman_buku": no - OFFSET_HALAMAN_BUKU,
                    "metode": metode,
                    "text": teks,
                }
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                print(f"{doc_id:14} hal.{rec['halaman_buku']:>3}  {metode:4}  {len(teks.split()):>4} kata")
    print(f"-> {OUT}")


if __name__ == "__main__":
    main()
