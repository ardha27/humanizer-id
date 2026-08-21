<p align="center">
  <img src="https://img.shields.io/badge/🇮🇩-Bahasa%20Indonesia-111?style=flat-square" alt="Bahasa Indonesia" />
</p>

<h1 align="center">humanizer-id</h1>

<p align="center">
  <b>Bikin teks Indonesia terdengar manusia, bukan AI.</b><br />
  Hapus AI-slop + kontrol over-gaul / cringe. Berbasis data nyata dari HuggingFace, bukan asumsi.
</p>

<p align="center">
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square" /></a>
  <a href="#fitur"><img alt="Features" src="https://img.shields.io/badge/fitur-3%20aturan-22a34a?style=flat-square" /></a>
  <a href="#quick-start"><img alt="Quickstart" src="https://img.shields.io/badge/quickstart-3%20langkah-22a34a?style=flat-square" /></a>
</p>

---

## Apa ini?

`humanizer-id` adalah **Hermes Agent skill** (bisa juga dipakai sebagai panduan manual) untuk
membersihkan teks Bahasa Indonesia dari:

1. **AI-slop** — em-dash berlebih, buzzword Inggris ("seamless", "groundbreaking",
   "game-changer"), kalimat "di era digital yang serba cepat ini...", triplet rule-of-three klise.
2. **Over-gaul / cringe** — slang kebanyakan sampai nggak dimengerti, `bro` di tiap kalimat,
   campur `gue/lo` dan `aku/kamu`, emoji di naskah TTS, Gen-Alpha absurd di konten dewasa.
3. **Kaku / robot** — kalimat seragam, nggak ada first-person, angka nggak dibaca TTS.

Tujuannya: teks yang terasa **orang Indonesia asli lagi ngomong**, bukan akun brand pura-pura
anak muda atau mesin.

## Kenapa beda?

Skill ini **berbasis data**, bukan tebakan. Dataset lokal di `references/`:

| File | Isi | Sumber |
|------|-----|--------|
| `slang_lexicon.jsonl` | 520 entri slang + level formalitas | `LorthGyu/indonesian-slang-lexicon` (HF) |
| `gaul_conversations.json` | 20 dialog gaul beneran (alpaca) | `MMumtazSakho/bahasa-gaul-indo` (HF) |
| `gaul_to_baku.md` | tabel normalisasi slang → baku | hasil ekstraksi lexicon |
| `cringe_patterns.md` | 10 red-flag over-gaul / AI-slop | wordy.info + analisis frekuensi |

Frekuensi kata ganti di dataset gaul beneran: `lo`=91, `gue/gw`=39, `kamu`=20, `aku`=4.
Itu yang jadi dasar aturan register, bukan asumsi.

## Fitur

- Hapus AI-tells (em-dash, buzzword, klise) — aturan A.
- Kontrol densitas slang ≤1-2 per paragraf (aksen, bukan pengganti total) — aturan B/C.
- Satu register kata ganti konsisten (`aku/kamu/kalian` default) — aturan D.
- Angka ditulis cara dibaca TTS ("dua puluh lima juta", bukan "25jt") — aturan E.
- `scripts/fetch_db.sh` — refresh dataset dari HF saat perlu.

## Quick start

### Pakai sebagai Hermes skill
```bash
# clone / symlink ke folder skills kamu
ln -s $(pwd) ~/.hermes/skills/creative/humanizer-id
# load saat butuh:
#   skill_view(name='humanizer-id')
```

### Refresh dataset (opsional)
```bash
bash scripts/fetch_db.sh
```

### Manual (tanpa agent)
Buka `SKILL.md` → ikuti langkah Proses Humanize (A–E), pakai `references/` sebagai rujukan.

## Contoh

**FROM (AI + over-gaul):**
> Di era digital yang serba cepat ini, ElevenLabs — sebuah platform AI voice yang seamless —
> bikin lo bisa slay dapet cuan pasif. Bro, anjay, ini literally game-changer!

**TO (human):**
> ElevenLabs itu platform AI voice. Kamu ketik teks, AI bacain pakai suara pilihan kamu.
> Daftarin suara kamu sekali, terus dapet duit pasif tiap ada yang pakai.

## Struktur
```
humanizer-id/
├── SKILL.md                 # aturan + proses humanize
├── LICENSE                 # MIT
├── references/
│   ├── slang_lexicon.jsonl # 520 entri slang asli (HF)
│   ├── gaul_conversations.json
│   ├── gaul_to_baku.md     # normalisasi slang→baku
│   └── cringe_patterns.md  # 10 red-flag
└── scripts/
    └── fetch_db.sh         # refresh DB dari HF
```

## Catatan

Slang Indonesia berubah cepat (tren FYP). Jalankan `fetch_db.sh` tiap beberapa bulan,
atau kalau butuh slang terbaru. Data lokal selalu dipakai dulu; fetch hanya untuk update.

## License

MIT — bebas dipakai, dimodif, dikomersialkan. Lihat `LICENSE`.
