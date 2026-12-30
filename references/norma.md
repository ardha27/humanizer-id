# Norma terukur

Dibuat otomatis oleh `scripts/ukur.py`; jangan diedit tangan. Sumber data dan batasannya ada di `data/README.md`.

Angka ini batas kewajaran, bukan target. Teks tidak perlu dibuat menyamai persentasenya.

## Teks 25-130 kata: persen teks yang memuat ciri

| Ciri | Reddit <=2022 (n=40000) | Reddit pakai aku (n=1590) | AI 2026 (n=122) | ChatGPT 2023-24 (n=3613) |
|---|---|---|---|---|
| memuat angka yang ditulis huruf (dua, tiga puluh) | 2,7 | 3,1 | 64,8 | 7,3 |
| memuat 'ternyata' | 2,8 | 4,5 | 21,3 | 0,1 |
| memuat 'sempat' | 0,6 | 0,9 | 10,7 | 0,1 |
| kalimat dibuka 'Sekarang' | 1,4 | 2,2 | 14,8 | 0,4 |
| memuat 'malah' atau 'justru' | 6,8 | 6,9 | 19,7 | 0,4 |
| memuat 'bukan cuma/soal X, tapi Y' | 2,3 | 2,6 | 7,4 | 2,8 |
| daftar tiga butir (a, b, dan c) | 11,6 | 12,3 | 29,5 | 39,9 |
| ditutup pertanyaan | 5,2 | 4,5 | 13,9 | 1,9 |
| memuat catatan dalam kurung | 25,9 | 27,1 | 0,0 | 39,8 |
| berakhir tanpa tanda baca | 21,4 | 22,0 | 0,0 | 4,9 |
| diawali huruf kapital | 78,6 | 78,1 | 100,0 | 59,1 |
| memuat partikel (sih, kan, ya, kok, ...) | 48,8 | 52,8 | 38,5 | 4,4 |
| memuat kata ragu atau 'menurutku' | 19,8 | 22,3 | 23,8 | 9,3 |
| memuat singkatan (yg, jd, tp, ...) | 41,8 | 40,9 | 0,0 | 0,2 |
| memuat 'merupakan', 'tersebut', atau 'memiliki' | 2,2 | 1,6 | 0,0 | 52,3 |

## Ritme

| Ukuran | Reddit <=2022 | Reddit pakai aku | AI 2026 | ChatGPT 2023-24 |
|---|---|---|---|---|
| median kata per kalimat | 12,0 | 12,0 | 11 | 12 |
| kalimat lebih dari 25 kata (%) | 11,8 | 9,9 | 1,8 | 12,0 |
| variasi panjang kalimat (SD/rerata) | 0,46 | 0,47 | 0,35 | 0,74 |
| partikel per 100 kata | 1,76 | 1,81 | 0,77 | 0,13 |

## Caption TikTok Indonesia per tahun (persen caption, minimal 12 kata)

| Tahun | n | Tanda pisah panjang | bukan cuma/hanya/sekadar | Emoji presentasi |
|---|---|---|---|---|
| 2019-2022 | 506 | 0,0 | 0,2 | 5,1 |
| 2023 | 1266 | 0,1 | 0,5 | 7,7 |
| 2024 | 1555 | 0,4 | 0,8 | 10,5 |
| 2025 | 3556 | 4,3 | 2,9 | 16,1 |
| 2026 | 10097 | 3,8 | 5,0 | 21,5 |

## Bentuk yang dipakai orang di Reddit r/indonesia (sampai Nov 2022)

Persen di antara varian yang sebaris. `sama`, `buat`, dan `dapat` punya arti lain juga, jadi angkanya kasar.

| Baku | Yang dipakai |
|---|---|
| tidak | ga 45%, gak 27%, tidak 9%, nggak 8%, ngga 4%, gk 4% |
| sudah | udah 67%, sudah 17%, udh 9%, dah 7% |
| kalau | kalo 50%, kalau 39%, klo 8%, kl 3% |
| saja | aja 93%, saja 7% |
| seperti | kayak 45%, kaya 25%, seperti 21%, kyk 9% |
| memang | emang 59%, memang 31%, emg 9% |
| untuk | buat 55%, untuk 40%, utk 5% |
| pakai | pake 77%, pakai 23% |
| bagaimana | gimana 76%, gmn 13%, bagaimana 11% |
| sekali/sangat | banget 62%, sekali 16%, bgt 12%, sangat 10% |
| tetapi | tapi 84%, tp 13% |
| hanya | cuma 63%, cuman 22%, hanya 11%, cm 4% |
| karena | karena 75%, soalnya 13%, krn 8%, karna 3% |
| tahu | tau 81%, tahu 19% |
| membuat | buat 73%, bikin 25%, membuat 3% |
| dengan | sama 63%, dengan 33%, dgn 4% |
| begitu | gitu 75%, begitu 17%, gt 8% |
| teman | temen 84%, teman 14%, tmn 2% |
| uang | duit 62%, uang 38% |
| besar | besar 58%, gede 42% |
| akan | bakal 58%, akan 42% |
| sebenarnya | sebenernya 61%, sebenarnya 39% |
| benar | bener 80%, benar 20% |
| mendapat | dapet 64%, dapat 33%, mendapatkan 3% |

## Uji `cek_teks.py` pada teks yang tidak dipakai saat menyusun ciri

Ditandai = ada temuan KERAS atau minimal dua LUNAK.

| Kelompok | n | Ditandai (%) |
|---|---|---|
| Reddit (disisihkan) | 20000 | 12,3 |
| Reddit pakai aku (disisihkan) | 784 | 14,8 |
| AI 2026: sonnet | 36 | 72,2 |
| AI 2026: opus | 47 | 46,8 |
| AI 2026: neon | 48 | 52,1 |
