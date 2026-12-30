#!/usr/bin/env python3
"""Periksa teks Indonesia: ciri tulisan AI, gaul berlebihan, dan register yang campur.

  python cek_teks.py draf.txt                teks obrolan (caption, komentar, post, narasi)
  python cek_teks.py draf.txt --vo           naskah suara: angka huruf boleh, tanda {kata|IPA} dan [tag] diabaikan
  python cek_teks.py draf.txt --resmi        teks resmi: ciri obrolan tidak diperiksa
  python cek_teks.py - < draf.txt            baca dari stdin
  python cek_teks.py draf.txt --json

Satu berkas = satu teks. Untuk memeriksa banyak teks pendek, pisahkan dengan baris berisi ===.
Ini alat bantu menyunting, bukan detektor AI. Keluar 0 bila tidak ada temuan KERAS, 1 bila ada.
Ambangnya dari references/norma.md. Hanya pustaka standar.
"""
import argparse, json, re, statistics, sys

KATA = re.compile(r"[A-Za-zÀ-ÿ]+(?:[-'’][A-Za-z]+)*")
I = re.I
kata = lambda s: KATA.findall(s)


def kalimat(s):
    return [k.strip() for k in re.split(r"(?<=[.!?…])[\"”')]*\s+|\n+", s) if kata(k)]


ANGKA = r"(?:dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh|sebelas|\w+ belas|\w+ puluh|\w+ ratus|\w+ ribu)"
RAGU = re.compile(r"\b(?:kayaknya|keknya|sepertinya|mungkin|menurut ?(?:ku|aku|gue|gw|saya)|set(?:au|ahu) ?(?:ku|aku|gue|gw|saya)|seing[ae]t ?\w+|kal(?:au|o) (?:nggak|gak|ga|tidak) salah|entah|kira-kira|kurang lebih|sekitar|rasanya|cmiiw)\b", I)
PARTIKEL = re.compile(r"\b(?:sih|dong|deh|nih|kok|kan|tuh|lho|loh|lah|mah|ya|yah)\b", I)
SLANG_BERAT = re.compile(r"\b(?:slay|rizz|no cap|anjay|anjir|bestie|literally|skibidi|sigma|gyatt|kuy|mantul|santuy|gercep|sabi|gaskeun|gokil|bro|cuy|cok|gaes|guys)\b", I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
FORMAL = re.compile(r"\b(?:merupakan|tersebut|memiliki|adapun|yakni|yaitu|melainkan|sehingga|apabila|guna|serta|senantiasa|berbagai|memungkinkan|signifikan|krusial|optimal|maksimal|solusi|menghadirkan|menawarkan|memberikan|disarankan|direkomendasikan|dikarenakan|mengupas)\b", I)
KONEKTOR = re.compile(r"(?:^|[.!?\n]\s*)(?:selain itu|oleh karena itu|dengan demikian|namun|di sisi lain|lebih lanjut|tak hanya itu|tidak hanya itu|pada akhirnya|kesimpulannya)\b", I)
KLISE_BUKA = re.compile(r"^\W*(?:di era|di zaman|seiring (?:dengan )?(?:perkembangan|berjalannya)|dalam dunia|siapa sih yang|pernah (?:nggak|gak|ga|merasa)|pernahkah|bayangkan|tahukah|tahu (?:nggak|gak) sih|halo (?:gaes|guys|sobat|semua)|hai sobat|banyak orang)\b", I)
KLISE = re.compile(r"\b(?:serba cepat|game[- ]changer|tidak dapat dipungkiri|tak bisa dipungkiri|perlu diingat|penting untuk|menjadi kunci|kunci utama|sentuhan|lebih dari sekadar|semoga (?:bermanfaat|membantu)|mari kita|yuk,? kita \w+|simak (?:sampai|video|cara|penjelasan|selengkapnya)|tanpa ribet|nggak pakai ribet|hasilnya\?|level berikutnya|naik level|mengubah segalanya|berubah total|diam-diam|perjalanan(?:ku|mu|nya)? (?:ini|dimulai))\b", I)
KONTRAS = re.compile(r"\b(?:bukan|nggak|tidak) (?:cuma|hanya|sekadar|sekedar|melulu)\b|\bbukan (?:soal|tentang|karena|berarti|lagi)?[^.!?\n]{2,60}?,? (?:tapi|melainkan|tetapi)\b|\bbukan (?:soal|tentang) [^.!?\n]{2,60}[.,] (?:ini|tapi|melainkan)\b", I)
MORAL = re.compile(r"^\W*(?:kadang|pada akhirnya|akhirnya aku (?:sadar|paham|belajar)|yang penting|intinya|ternyata|mungkin (?:itu|memang)|karena (?:pada akhirnya|kadang)|jadi,? (?:buat|untuk) kamu)\b|\b(?:hikmahnya|pelajarannya|yang penting [^.!?]{3,60}|tetap waras|itu udah cukup|dan itu (?:nggak apa-apa|cukup))\W*$", I)
TRIPLET = re.compile(r"\w+, (?!(?:soalnya|jadi|tapi|terus|karena|makanya|kalau|kalo|padahal|cuma|mending|lalu|yang)\b)(?:\w+ ){0,2}\w+,? (?:dan|sama|sampai|atau) \w+", I)
PRESENTASI = re.compile("[✨🚀💡✅📌👉🎯🔥⚡🔑]")


def buang_tanda_vo(s):
    """Naskah TTS: {kata|cara baca} jadi kata, tag nada seperti [serious] dibuang."""
    return re.sub(r"\[[a-z][a-z ,'-]{1,40}\][ \t]*", "", re.sub(r"\{([^{}|]+)\|[^{}]*\}", r"\1", s))


def periksa(teks, mode="obrolan"):
    """Kembalikan (daftar temuan, ringkasan). Temuan: (kode, tingkat, pesan, kutipan)."""
    t = (buang_tanda_vo(teks) if mode == "vo" else teks).strip(); w = [x.lower() for x in kata(t)]; n = len(w); K = kalimat(t); T = []
    ada = lambda r: bool(re.search(r, t, I))
    potong = lambda m: re.sub(r"\s+", " ", t[max(0, m.start() - 15):m.end() + 25]).strip()

    def tambah(kode, tingkat, pesan, m=None):
        T.append((kode, tingkat, pesan, potong(m) if m else ""))

    if not n:
        return T, {"kata": 0}
    obrol = mode != "resmi"
    # KERAS: jarang sekali di tulisan orang, atau dilarang preset
    m = re.search(r"[—–]| -- ", t)
    if m: tambah("dash", "KERAS", "tanda pisah panjang; ganti titik atau koma", m)
    m = KONTRAS.search(t)
    if m:
        # "bukan tentara Belanda, tapi pasukan Bugis" meluruskan fakta: ada nama atau angka di dalamnya
        s = t[m.start():m.end() + re.match(r"[^.!?\n]*", t[m.end():]).end()]
        if not re.search(r"\b(?:cuma|hanya|sekadar|sekedar|melulu|soal|tentang)\b", m.group(), I) and re.search(r"\d|\s[A-Z][a-z]", s):
            tambah("kontras", "LUNAK", "'bukan X tapi Y' dengan nama atau angka; biarkan kalau meluruskan fakta", m)
        else:
            tambah("kontras", "KERAS", "pola 'bukan X tapi Y'; tulis langsung Y-nya", m)
    m = KLISE_BUKA.search(t)
    if m: tambah("pembuka", "KERAS", "pembuka klise; mulai dari isinya", m)
    for m in list(KLISE.finditer(t))[:3]:
        tambah("klise", "KERAS", "frasa klise", m)
    F = FORMAL.findall(t)
    if obrol and (len(F) >= 2 or (F and n < 45)): tambah("formal", "KERAS" if len(F) >= 2 else "LUNAK", "kata tulis formal di teks obrolan: " + ", ".join(sorted({f.lower() for f in F})))
    C = KONEKTOR.findall(t)
    if len(C) >= (1 if obrol else 3): tambah("konektor", "KERAS" if obrol else "LUNAK", "penghubung formal di awal kalimat")
    if ada(r"\b(?:aku|kamu|kalian)\b") and ada(r"\b(?:gue|gua|gw|lo|lu|elu)\b"):
        tambah("register", "KERAS", "aku/kamu bercampur gue/lo")
    if ada(r"\b(?:aku|kamu)\b") and ada(r"\b(?:saya|anda)\b"):
        tambah("register", "KERAS", "aku/kamu bercampur saya/Anda")
    if PRESENTASI.search(t): tambah("emoji", "LUNAK", "emoji presentasi (✨🚀💡✅ dan sejenisnya)")
    if len(EMOJI.findall(t)) > 4: tambah("emoji", "LUNAK", "emoji lebih dari empat")
    # LUNAK: wajar kalau sendirian, mencurigakan kalau menumpuk
    if obrol:
        A = re.findall(r"\b" + ANGKA + r"\b", t, I)
        if mode != "vo" and len(A) >= 2: tambah("angka", "LUNAK", f"{len(A)} angka ditulis huruf ({', '.join(A[:4])}); orang menulis digit, atau tidak menyebut angkanya")
        m = re.search(r"(?:^|[.!?\n,]\s*)ternyata\b", t, I)
        if m: tambah("ternyata", "LUNAK", "plot twist 'ternyata'; perlu atau cuma hiasan?", m)
        if ada(r"(?:^|[.!?\n]\s*)dulu\b") and ada(r"(?:^|[.!?\n]\s*)sekarang\b"): tambah("dulu-sekarang", "LUNAK", "kontras 'Dulu ... Sekarang ...'")
        if len(K) >= 3 and MORAL.search(K[-1]): tambah("moral", "LUNAK", "ditutup pesan moral atau kalimat mutiara: " + K[-1][:80])
        if n >= 25 and re.search(r"\b(?:kalian|kamu)\b[^.!?]*\?\W*$", K[-1], I): tambah("tanya-penutup", "LUNAK", "ditutup pertanyaan ke penonton; pakai hanya kalau memang mau jawabannya")
        if n >= 40 and not RAGU.search(t) and not PARTIKEL.search(t): tambah("terlalu-yakin", "LUNAK", "tidak ada partikel maupun kata ragu; terdengar seperti brosur")
        if n >= 25:
            p = 100 * len(PARTIKEL.findall(t)) / n
            if p > 12: tambah("partikel", "LUNAK", f"partikel {p:.0f} per 100 kata (rata-rata Reddit 1,8)")
        S = SLANG_BERAT.findall(t)
        if len(S) > 1: tambah("gaul", "KERAS", "slang berat lebih dari satu: " + ", ".join(S[:5]))
        if ada(r"\b(?:udah|nggak|gak)\b") and ada(r"\b(?:sudah|tidak)\b"): tambah("campur-baku", "LUNAK", "bentuk santai dan baku bercampur (udah/sudah, nggak/tidak)")
    r = [len(kata(k)) for k in K]
    sd = statistics.pstdev(r) / statistics.mean(r) if len(r) >= 4 else None
    if sd is not None and sd < 0.35: tambah("ritme", "LUNAK", f"panjang kalimat seragam (variasi {sd:.2f}, orang sekitar 0.46): {r}")
    if len(r) >= 4 and sum(a <= 4 and b <= 4 for a, b in zip(r, r[1:])) >= 1 and obrol: tambah("patah-patah", "LUNAK", f"kalimat sangat pendek berderet: {r}")
    X = TRIPLET.findall(t)
    if len(X) >= 2 or (X and n < 45): tambah("tiga-serangkai", "LUNAK", "daftar tiga butir; sisakan yang perlu", TRIPLET.search(t))
    return T, {"kata": n, "kalimat": len(K), "variasi_kalimat": None if sd is None else round(sd, 2),
               "keras": sum(x[1] == "KERAS" for x in T), "lunak": sum(x[1] == "LUNAK" for x in T)}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("berkas"); a.add_argument("--vo", action="store_true"); a.add_argument("--resmi", action="store_true"); a.add_argument("--json", action="store_true")
    o = a.parse_args()
    for s in (sys.stdin, sys.stdout):
        s.reconfigure(encoding="utf-8")
    isi = sys.stdin.read() if o.berkas == "-" else open(o.berkas, encoding="utf-8-sig").read()
    mode = "resmi" if o.resmi else "vo" if o.vo else "obrolan"; buruk = 0; H = []
    for i, t in enumerate([x for x in re.split(r"(?m)^===\s*$", isi) if x.strip()], 1):
        T, R = periksa(t, mode); buruk += R.get("keras", 0)
        H.append({"teks": i, "ringkasan": R, "temuan": [dict(zip(("kode", "tingkat", "pesan", "kutipan"), x)) for x in T]})
        if not o.json:
            vonis = "PERBAIKI" if R.get("keras") else "TINJAU" if R.get("lunak", 0) >= 2 else "OK"
            print(f"[{i}] {vonis} | {R['kata']} kata, {R.get('kalimat', 0)} kalimat, keras {R.get('keras', 0)}, lunak {R.get('lunak', 0)}")
            for k, tk, p, q in T:
                print(f"  {tk:5} {k}: {p}" + (f'  <<{q}>>' if q else ""))
    if o.json:
        print(json.dumps(H, ensure_ascii=False, indent=1))
    sys.exit(1 if buruk else 0)


if __name__ == "__main__":
    main()
