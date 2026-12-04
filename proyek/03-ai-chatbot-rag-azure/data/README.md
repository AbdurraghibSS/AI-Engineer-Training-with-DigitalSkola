# Dataset · Panduan Siaga Bencana BNPB

Sumber: *Buku Saku Tanggap Tangkas Tangguh Menghadapi Bencana*, Pusat Data Informasi dan Humas BNPB,
cetakan keempat (Maret 2019). Publikasi edukasi publik yang tersedia bebas, mis. di
[portal Kemdikbud](https://sma.kemdikbud.go.id/data/files/buku/Buku_Saku_Siaga_Bencana_bnpb_2019.pdf)
dan halaman buku [BNPB](https://bnpb.go.id/buku/buku-saku-bencana).

PDF tidak di-commit. Simpan sebagai `data/raw/buku-saku-bnpb-2019.pdf`, lalu jalankan `python extract_pages.py`.

| doc_id | Bab | Halaman buku | Halaman PDF | Catatan |
|---|---|---|---|---|
| `gempa_bumi` | Gempa Bumi | 14–17 | 16–19 | hal. 14 & 16 gambar → OCR |
| `tsunami` | Tsunami | 18–24 | 20–26 | |
| `banjir` | Banjir | 32–39 | 34–41 | |
| `tanah_longsor` | Tanah Longsor | 40–44 | 42–46 | hal. 44 gambar → OCR |

`processed/pages.jsonl` berisi satu baris per halaman: `doc_id`, `judul`, `halaman_pdf`, `halaman_buku`,
`metode` (`teks` / `ocr`), dan `text` yang sudah dibersihkan dari header/footer.
