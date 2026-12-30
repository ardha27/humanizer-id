#!/usr/bin/env python3
"""Rapikan korpus mentah di folder cache menjadi korpus.jsonl: {"k": korpus, "t": tahun, "x": teks}.

Pakai: python siapkan_korpus.py <folder_cache>
Berkas yang dibaca (cara mengunduhnya ada di data/README.md): reddit_raw.json, khotijah.csv,
kidz_train.parquet, tiktok_id.jsonl, wildchat_id.jsonl, gen/{sonnet,opus,neon}.txt dan gen/uji_*.txt.
Nama akun dan permalink tidak ikut disimpan.
"""
import csv, datetime, io, json, random, re, sys
from pathlib import Path

FUNGSI = set("yang yg di ke dari dan ini itu nggak gak ga ngga enggak tidak ada aja saja juga jadi sama udah sudah kalau kalo bisa buat untuk dengan karena tapi lagi masih mau orang apa kan sih ya banget lebih pake pakai kita gue gw gua aku saya kamu lu lo bukan cuma belum".split())
MELAYU = set("awak korang tak nak tengok macam mcm dah xde takde kat sebab je diorang".split())
KATA = re.compile(r"[A-Za-zÀ-ÿ]+(?:[-'’][A-Za-z]+)*")
TAUT = re.compile(r"https?://\S+|www\.\S+")


def kata(s):
    return [w.lower() for w in KATA.findall(s)]


def indo(s, minimal=0.18):
    w = kata(s)
    if len(w) < 8:
        return False
    return sum(x in FUNGSI for x in w) / len(w) >= minimal and sum(x in MELAYU for x in w) / len(w) < 0.06


def bersih(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = "\n".join(l for l in s.split("\n") if not l.lstrip().startswith((">", "&gt;")))
    s = s.replace("&amp;", "&").replace("&gt;", ">").replace("&lt;", "<")
    return TAUT.sub("", s).strip()


def alir_larik(p, blok=1 << 24):
    """Baca larik JSON raksasa satu objek demi satu objek tanpa memuat semuanya."""
    dek = json.JSONDecoder(); sisa = ""
    with open(p, encoding="utf-8") as f:
        while True:
            c = f.read(blok); sisa += c; i = 0
            while True:
                while i < len(sisa) and sisa[i] in "[, \n\r\t]":
                    i += 1
                if i >= len(sisa):
                    break
                try:
                    d, i = dek.raw_decode(sisa, i)
                except ValueError:
                    break
                yield d
            sisa = sisa[i:]
            if not c:
                return


def main(akar):
    akar = Path(akar); random.seed(7)
    out = open(akar / "korpus.jsonl", "w", encoding="utf-8"); n = {}

    def tulis(k, t, x):
        out.write(json.dumps({"k": k, "t": t, "x": x}, ensure_ascii=False) + "\n"); n[k] = n.get(k, 0) + 1

    # Reddit r/indonesia, hanya sebelum ChatGPT dirilis (30 Nov 2022)
    batas = datetime.datetime(2022, 11, 30, tzinfo=datetime.timezone.utc).timestamp()
    pendek, panjang = [], []; lihat = 0
    for d in alir_larik(akar / "reddit_raw.json"):
        if d["created_utc"] >= batas or "bot" in d["author"].lower():
            continue
        x = bersih(d["body"])
        if not indo(x):
            continue
        t = datetime.datetime.fromtimestamp(d["created_utc"], datetime.timezone.utc).year
        w = len(kata(x))
        if 30 <= w <= 130:
            panjang.append((t, x))
        elif w < 30:
            lihat += 1
            if len(pendek) < 40000:
                pendek.append((t, x))
            elif random.random() < 40000 / lihat:
                pendek[random.randrange(40000)] = (t, x)
    print("reddit 30-130 kata tersedia:", len(panjang), "| <30 kata:", lihat)
    random.shuffle(panjang)
    for t, x in panjang[:40000]:
        tulis("reddit", t, x)
    for t, x in panjang[40000:60000]:  # disisihkan untuk menguji cek_teks.py
        tulis("reddit_uji", t, x)
    for t, x in pendek:
        tulis("reddit_pendek", t, x)
    with open(akar / "khotijah.csv", encoding="utf-8", errors="replace") as f:
        for r in csv.reader(f):
            x = bersih(max(r, key=len))
            if indo(x):
                tulis("twitter_lama", None, x)
    try:
        import pyarrow.parquet as pq
        for x in pq.read_table(akar / "kidz_train.parquet", columns=["original_text"]).column(0).to_pylist():
            x = bersih(x or "")
            if indo(x):
                tulis("twitter_2025", 2025, x)
    except ImportError:
        print("pyarrow tidak ada: twitter_2025 dilewati")
    for l in io.open(akar / "tiktok_id.jsonl", encoding="utf-8"):
        d = json.loads(l); x = bersih(d["desc"])
        if indo(re.sub(r"[#@]\S+", "", x)):
            t = int(d["create_time"][:4])
            tulis("tiktok_lama" if d["create_time"] < "2022-11-30" else "tiktok_baru", t, x)
    sudah = set()
    minta = re.compile(r"caption|instagram|tiktok|tik tok|sosmed|media sosial|sosial media|twitter|youtube|facebook|konten|threads", re.I)
    for l in io.open(akar / "wildchat_id.jsonl", encoding="utf-8"):
        d = json.loads(l)
        if d["h"] in sudah:
            continue
        sudah.add(d["h"])
        for u, a in zip(d["c"], d["c"][1:]):
            if u["role"] == "user" and a["role"] == "assistant" and "```" not in a["content"]:
                x = bersih(a["content"])
                if indo(x, 0.12) and len(kata(x)) <= 1500:
                    tulis("chatgpt_sosmed" if minta.search(u["content"][:600]) else "chatgpt", int(d["ts"][:4]), x)
    for m in ("sonnet", "opus", "neon"):
        for awalan, k in (("", "ai2026_"), ("uji_", "aiuji_")):
            for l in io.open(akar / "gen" / f"{awalan}{m}.txt", encoding="utf-8"):
                if l.startswith("{"):
                    d = json.loads(l); tulis(k + m, 2026, d["teks"])
    out.close(); print(n)


if __name__ == "__main__":
    main(sys.argv[1])
