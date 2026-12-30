# Data

Repo ini hanya menyimpan angka hasil hitungan (`norma.json`), bukan teks aslinya. Diukur 31 Desember 2026.

| Korpus | Dipakai untuk | Jumlah | Lisensi |
|---|---|---|---|
| [w11wo/reddit_indonesia_sarcastic](https://huggingface.co/datasets/w11wo/reddit_indonesia_sarcastic) (raw, r/indonesia) | Patokan tulisan orang. Hanya komentar sebelum 30 Nov 2022, tanpa akun bot | 40.000 teks 30-130 kata, 20.000 disisihkan untuk uji, 40.000 teks pendek untuk hitungan kata | Apache-2.0 |
| [kunalmiind/tiktok-videos-4b](https://huggingface.co/datasets/kunalmiind/tiktok-videos-4b) | Tren caption per tahun. 24 potongan acak dari 2 berkas, bahasa `id` | 16.980 caption unik | research-use, hanya statistik |
| [allenai/WildChat](https://huggingface.co/datasets/allenai/WildChat-1M) | Jawaban ChatGPT 2023-24 berbahasa Indonesia | 3.613 teks 25-130 kata | ODC-BY |
| [STIF-Indonesia](https://github.com/haryoa/stif-indonesia) | Pasangan kalimat formal dan santai | train, dev, test | MIT |
| [w11wo/twitter_indonesia_sarcastic](https://huggingface.co/datasets/w11wo/twitter_indonesia_sarcastic), [KidzRizal/twitter-sentiment-analysis](https://huggingface.co/datasets/KidzRizal/twitter-sentiment-analysis) | Penjajakan saja, tidak masuk tabel norma | | Apache-2.0, CC BY-NC-SA |
| Sampel AI | Tulisan Claude Sonnet, Claude Opus, dan Gemini, Desember 2026. `brief_ai.md` untuk menyusun ciri, `brief_ai_uji.md` untuk uji | 144 + 144 teks | |

## Mengulang

```
python scripts/unduh_korpus.py <cache>
# minta tiap model menjawab data/brief_ai.md dan data/brief_ai_uji.md, simpan sebagai
# <cache>/gen/{sonnet,opus,neon}.txt dan <cache>/gen/uji_{sonnet,opus,neon}.txt
python scripts/siapkan_korpus.py <cache>
python scripts/ukur.py <cache>
```

## Batasan

- Patokan orangnya r/indonesia: anak muda kota, banyak campur Inggris, banyak "gw". Caption orang tua, jualan, dan daerah tidak terwakili.
- Sampel AI kecil, dan satu brief menghasilkan 48 teks sekaligus. Topik dan bentuknya (caption, narasi) berbeda dari komentar Reddit, jadi sebagian selisih datang dari jenis teks, bukan dari AI-nya.
- Caption 2025-2026 tidak diketahui mana yang ditulis AI. Kenaikannya petunjuk, bukan bukti.
- Ambang partikel dan emoji dilonggarkan sesudah melihat hasil uji pertama, karena terlalu sering menandai tulisan orang.
