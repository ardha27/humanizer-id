# Cringe / Over-gaul patterns (hindari)

Berdasarkan wordy.info: "kata yang sama bisa terdengar lucu dari teman, tapi canggung
dari brand/akun." Deteksi ini sebelum finalisasi teks.

## Red flags
1. **Slang density > 2 per paragraf** → kurangi ke 1-2 aksen.
2. **Partikel panggilan berlebih**: `bro` / `cuy` / `cok` di tiap kalimat.
   (Data: bro=37x di dataset gaul, tapi itu dialog 1-on-1, bukan narasi.)
3. **Campur register**: gue/lo dan aku/kamu dalam satu teks → pilih satu.
   Default Master: aku/kamu/kalian.
4. **Emoji di naskah TTS** → TTS bacakan aneh ("emoji senyum"). Hapus.
5. **"Anjay"/"wkwk" di awal setiap kalimat** → noise, turunkan.
6. **Buzzword Inggris**: slay/applied wrong context, "literally game-changer",
   "seamless", "groundbreaking", "testament", "nestled", "leverage", "robust".
7. **Em-dash (—)** sebagai penghubung naratif → ganti koma/titik.
8. **Triplet rule-of-three**: "bukan cuma X, tapi Y, dan juga Z" berulang.
9. **Gen Alpha absurd di konten dewasa**: skibidi, sigma, ohio, gyatt, mewing.
10. **Angka tidak dibaca TTS**: "25jt", "Rp25.000.000", "30min" → "dua puluh lima juta",
    "tiga puluh menit".

## Self-check
Baca teks keras-keras. Kalau terasa "brand pura-pura gen-Z" atau "robot formal",
rewrite. Tujuannya: manusia Indonesia asli yang lagi ngomong, bukan akun atau mesin.
