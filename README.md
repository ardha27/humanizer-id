# humanizer-id

Skill untuk menyunting teks bahasa Indonesia supaya terbaca seperti ditulis orang: caption, balasan, post, naskah suara, DM. Untuk Claude Code dan agen lain yang membaca `SKILL.md`.

Versi 2 disusun ulang dari data. Temuan utamanya: tulisan AI 2026 sudah memakai "aku", "nggak", dan "sih", jadi menambah kata gaul tidak menolong. Yang membocorkannya adalah kerangka: adegan mini yang terlalu pas, angka hiasan, "ternyata", daftar tiga butir, panjang kalimat yang seragam, dan penutup manis.

| Ciri (persen teks) | AI 2026 | Reddit Indonesia sebelum ChatGPT |
|---|---|---|
| Angka ditulis huruf | 65 | 3 |
| Daftar tiga butir | 30 | 12 |
| "ternyata" | 21 | 3 |

Tabel lengkap di [references/norma.md](references/norma.md), sumber dan batasannya di [data/README.md](data/README.md).

## Pasang

```
git clone https://github.com/ardha27/humanizer-id ~/.claude/skills/humanizer-id
```

Lalu minta "humanize teks ini" atau panggil `/humanizer-id`.

## Pemeriksa

```
python scripts/cek_teks.py draf.txt [--vo | --resmi] [--json]
```

Hanya pustaka standar Python. Pada teks yang disisihkan, ia menandai 47-72% tulisan AI (131 teks, tiga model) dan 12-15% komentar Reddit. Jadi gunanya menunjukkan bagian yang perlu dilihat lagi, bukan memvonis siapa penulisnya.

## Suara sendiri

Buat `references/suara-pribadi.md` berisi kebiasaan menulismu. Berkas itu diabaikan git dan menang atas semua aturan lain.

## Yang berubah dari versi 1

Leksikon slang dan 20 dialog dihapus. Dialognya ternyata jawaban chatbot, bukan percakapan orang, dan leksikonnya memuat arti yang salah. `master_style.md` dipertahankan.

## Kredit

Struktur dan beberapa pola terinspirasi [humanizer](https://github.com/blader/humanizer), [humanizer-indonesia](https://github.com/adhiprib/humanizer-indonesia) (Pribadi Mumpuni Adhi), dan [warganetizer](https://github.com/dipqi/warganetizer), semuanya MIT.
