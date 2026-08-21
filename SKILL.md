---
name: humanizer-id
description: "Humanize Indonesian text: strip AI-slop, fix over-gaul/cringe, natural voice. Data-backed."
version: 1.0.0
category: creative
author: Hermes Agent (Raphael)
license: MIT
metadata:
  hermes:
    tags: [writing, indonesian, humanizer, debias-ai, bahasa-gaul, cleanup]
    category: creative
    related_skills: [indo-gaul-voice, humanizer]
---

# Humanizer ID — bikin teks Indonesia terdengar manusia, bukan AI

Skill untuk membersihkan teks Indonesia dari AI-tells: gaya "brochure", em-dash
berlebih, buzzword Inggris, kalimat kaku, DAN dari **over-gaul / cringe** (slang
kebanyakan sampai nggak dimengerti). Berbasis data nyata, bukan asumsi.

## When to Use
Gunakan tiap Master minta: "humanize teks Indo", "naturalkan", "bersihin AI-slop",
"jangan terlalu gaul", "bikin kayak orang Indonesia asli nulis". Juga jalankan
sebelum finalisasi naskah TTS/caption yang dibuat skill lain.

## Data sources (bukan asumsi)
- `references/master_style.md` — **ACUAN UTAMA** gaya Master (gold-standard dari naskah yang dia setujui: register aku/kalian, minimal slang, tone edukatif-tulus, struktur explainer).
- `references/slang_lexicon.jsonl` — 520 entri slang asli (LorthGyu/indonesian-slang-lexicon, HF).
  Field: `slang`, `meaning`, `example`, `formality_level` (sangat_informal=141, informal=379).
- `references/gaul_conversations.json` — 20 dialog gaul beneran (MMumtazSakho/bahasa-gaul-indo).
- `references/gaul_to_baku.md` — tabel normalisasi slang→baku (hasil ekstraksi lexicon).
- `references/cringe_patterns.md` — pola over-gaul / AI-slop yang harus dihindari.
- `scripts/fetch_db.sh` — refresh dataset dari HF saat perlu (`bash scripts/fetch_db.sh`).

## Aturan Humanize (data-backed)

### A. Hapus AI-slop (universal)
- JANGAN em-dash (—) sebagai penghubung naratif. Pakai koma / titik.
- JANGAN buzzword Inggris: groundbreaking, testament, seamless, nestled, leverage,
  utilize, robust, cutting-edge, game-changer, in today's landscape.
- JANGAN kalimat "In today's fast-paced world..." / "It's worth noting that...".
- JANGAN triplet rule-of-three berlebih ("bukan cuma X, tapi juga Y dan Z").
- JANGAN tanda kutip berlebih / bold tiap kata.
- Kalimat bervariasi: pendek + panjang. Ada first-person ("aku/aku merasa") kalau pas.

### B. Kontrol gaul (dari frekuensi lexicon)
Lexicon punya 520 slang, tapi **bukan berarti semua dipakai**. Aturan:
- **Kontraksi wajar dibolehkan** (dari lexicon): `gak/nggak`, `bgt`(banget), `skrg`,
  `blm`(belum), `udh/uda`(sudah), `gmn`(gimana), `kyk`(kayak), `jd`(jadi), `sm`(sama),
  `kmrn`(kemarin), `bsk`(besok), `emg`(emang), `knp`(kenapa), `dll`.
  Gunakan secukupnya, bukan tiap kata (biar tetap readable di TTS).
- **Slang berat / Inggris hanya sebagai aksen**: `slay`, `no cap`, `rizz`, `flex`,
  `based`, `cringe`, `vibe`, `aura`, `chill`, `glow up`, `relatable`, `POV`, `FYP`,
  `spill`, `tea`, `periodt`, `wkwk`, `anjay`, `santuy`, `mantap`, `asik`, `kece`.
  Maksimal 1-2 per paragraf. Kalau lebih → cringe (lihat C).
- **JANGAN pakai slang yang nggak nyambung konteks** (misal `skibidi`, `sigma`,
  `ohio`, `gyatt`, `mewing` untuk konten serius/monetisasi — itu Gen Alpha absurd,
  bukan Gen Z kasual).

### C. Cringe / over-gaul — DETEKSI & PERBAIKI
Pola yang bikin teks terasa "akun brand pura-pura anak muda" (wordy.info:
"kata yang sama bisa terdengar lucu dari teman, tapi canggung dari brand"):
- Lebih dari 2 slang/paragraf → kurangi.
- Partikel `bro`/`cuy`/`cok` di tiap kalimat → hapus sebagian besar.
- Campur gue/lo DAN aku/kamu dalam satu teks → pilih satu (default Master: aku/kamu/kalian).
- Emoji berlebih di naskah TTS → hapus (TTS baca aneh).
- "Anjay" / "wkwk" di awal setiap kalimat → noise, turunkan.

### D. Register kata ganti (preferensi Master — lihat master_style.md)
- **Default: aku (diri sendiri) + kalian (audiens)**. Tone edukatif-tulus, mengalir,
  seperti orang Indonesia asli ngejelasin ke temen.
- gue/lo hanya kalau Master minta tone street/Jaksel eksplisit.
- JANGAN campur dalam satu teks.

### E. Angka di TTS
Tulis cara dibaca: "dua puluh lima juta", "tiga puluh menit", "sepuluh dolar",
"dua tahun lalu". Bukan "25.000.000" / "Rp25jt" (TTS baca aneh).

## Proses Humanize (langkah)
1. Baca teks. Cek AI-tells (A) → hapus.
2. Cek densitas slang (B/C) → kalau over, normalisasi ke `gaul_to_baku.md` secukupnya.
3. Cek register kata ganti (D) → samakan ke aku/kamu/kalian.
4. Cek angka (E) → tulis cara dibaca.
5. Baca keras-keras. Kalau kaku/robot → rewrite.

## Contoh
FROM (AI + over-gaul):
  "Di era digital yang serba cepat ini, ElevenLabs — sebuah platform AI voice yang
   seamless — bikin lo bisa slay dapet cuan pasif. Bro, anjay, ini literally game-changer!"
TO (human):
  "ElevenLabs itu platform AI voice. Kamu ketik teks, AI bacain pakai suara pilihan
   kamu. Daftarin suara kamu sekali, terus dapet duit pasif tiap ada yang pakai."

## Checklist
- [ ] Tanpa em-dash / buzzword Inggris / triplet klise
- [ ] Slang ≤1-2 per paragraf, hanya sebagai aksen
- [ ] Satu register kata ganti (default aku/kamu/kalian)
- [ ] Kontraksi wajar, bukan tiap kata
- [ ] TTS: tanpa emoji, angka cara dibaca
- [ ] Dibaca keras-keras terasa manusia
