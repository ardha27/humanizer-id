#!/usr/bin/env python3
"""Hitung norma dari korpus.jsonl dan tulis data/norma.json serta references/norma.md.

Pakai: python ukur.py <folder_cache>
"""
import collections, difflib, json, re, statistics as S, sys
from pathlib import Path
from cek_teks import EMOJI, PARTIKEL, PRESENTASI, RAGU, ANGKA, TRIPLET, KONTRAS, kalimat, kata, periksa

sys.stdout.reconfigure(encoding="utf-8")
AKAR = Path(__file__).resolve().parent.parent; cache = Path(sys.argv[1]); I = re.I
K = collections.defaultdict(list)
for l in open(cache / "korpus.jsonl", encoding="utf-8"):
    d = json.loads(l); K[d["k"]].append((d["t"], re.sub(r"[#@]\S+", "", d["x"]).strip() if "tiktok" in d["k"] else d["x"]))
pas = lambda v: [x for _, x in v if 25 <= len(kata(x)) <= 130]
aku = lambda v: [x for x in v if re.search(r"\baku\b", x, I) and not re.search(r"\b(?:gw|gue|gua)\b", x, I)]
G = collections.OrderedDict([
    ("Reddit <=2022", pas(K["reddit"])), ("Reddit pakai aku", aku(pas(K["reddit"]))),
    ("AI 2026", pas(sum((K[k] for k in K if k.startswith("ai2026")), []))),
    ("ChatGPT 2023-24", pas(K["chatgpt"]))])
r = lambda p: (lambda x, q=re.compile(p, I): bool(q.search(x)))
C = collections.OrderedDict([
    ("memuat angka yang ditulis huruf (dua, tiga puluh)", r(r"\b" + ANGKA + r"\b")), ("memuat 'ternyata'", r(r"\bternyata\b")),
    ("memuat 'sempat'", r(r"\bsempat\b")), ("kalimat dibuka 'Sekarang'", r(r"(?:^|[.!?]\s+)sekarang\b")), ("memuat 'malah' atau 'justru'", r(r"\b(?:malah|justru)\b")),
    ("memuat 'bukan cuma/soal X, tapi Y'", lambda x: bool(KONTRAS.search(x))), ("daftar tiga butir (a, b, dan c)", lambda x: bool(TRIPLET.search(x))),
    ("ditutup pertanyaan", r(r"\?\W*$")), ("memuat catatan dalam kurung", r(r"\(")), ("berakhir tanpa tanda baca", r(r"\w\s*$")),
    ("diawali huruf kapital", lambda x: bool(re.match(r"\W*[A-Z]", x))), ("memuat partikel (sih, kan, ya, kok, ...)", lambda x: bool(PARTIKEL.search(x))),
    ("memuat kata ragu atau 'menurutku'", lambda x: bool(RAGU.search(x))), ("memuat singkatan (yg, jd, tp, ...)", r(r"\b(?:yg|dgn|bgt|tp|krn|jd|udh|sm|gk|dr|utk|jg|org|klo|bs|blm|skrg|emg|kyk)\b")),
    ("memuat 'merupakan', 'tersebut', atau 'memiliki'", r(r"\b(?:merupakan|tersebut|memiliki)\b"))])
N = {"n": {g: len(v) for g, v in G.items()}, "persen_teks": {c: {g: round(100 * sum(map(f, v)) / len(v), 1) for g, v in G.items()} for c, f in C.items()}}
sd = lambda x: (lambda q: S.pstdev(q) / S.mean(q) if len(q) >= 4 else None)([len(kata(k)) for k in kalimat(x)])
N["ritme"] = {g: {"median kata per kalimat": S.median([len(kata(k)) for x in v for k in kalimat(x)]),
                  "kalimat lebih dari 25 kata (%)": round(100 * S.mean([len(kata(k)) > 25 for x in v for k in kalimat(x)]), 1),
                  "variasi panjang kalimat (SD/rerata)": round(S.median([q for q in map(sd, v) if q is not None]), 2),
                  "partikel per 100 kata": round(100 * sum(len(PARTIKEL.findall(x)) for x in v) / sum(len(kata(x)) for x in v), 2)} for g, v in G.items()}
# caption TikTok per tahun, caption unik
Y = collections.defaultdict(dict)
for k in ("tiktok_lama", "tiktok_baru"):
    for t, x in K[k]:
        if len(kata(x)) >= 12: Y[t][" ".join(kata(x)[:8]).lower()] = x
N["tiktok"] = {}
for a, b in ((2019, 2022), (2023, 2023), (2024, 2024), (2025, 2025), (2026, 2026)):
    v = [x for t in Y if a <= t <= b for x in Y[t].values()]; f = lambda q: round(100 * sum(bool(re.search(q, x, I)) for x in v) / len(v), 1)
    N["tiktok"][str(b) if a == b else f"{a}-{b}"] = {"n": len(v), "tanda pisah panjang": f("[—–]"), "bukan cuma/hanya/sekadar": f(r"\bbukan (?:cuma|hanya|sekadar|sekedar)\b"), "emoji presentasi": f(PRESENTASI.pattern)}
# pasangan formal -> santai dari STIF, lalu bentuk yang dipakai di Reddit
P = collections.Counter()
for s in ("train", "dev", "test"):
    A = open(cache / f"stif/{s}.for", encoding="utf-8").read().splitlines(); B = open(cache / f"stif/{s}.inf", encoding="utf-8").read().splitlines()
    for a, b in zip(A, B):
        a, b = a.lower().split(), b.lower().split()
        for op, i, j, m, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "replace" and j - i == n - m:
                P.update((x, y) for x, y in zip(a[i:j], b[m:n]) if x.isalpha() and y.isalpha())
N["stif_teratas"] = [[a, b, c] for (a, b), c in P.most_common(400) if c >= 5]
W = collections.Counter(w.lower() for k in ("reddit", "reddit_pendek") for _, x in K[k] for w in kata(x))
V = {"tidak": "ga gak nggak tidak ngga enggak gk kagak", "sudah": "udah sudah udh dah sdh", "kalau": "kalo kalau klo kl", "saja": "aja saja", "seperti": "kayak kaya kyk seperti", "memang": "emang memang emg", "untuk": "buat untuk utk", "pakai": "pake pakai", "bagaimana": "gimana gmn bagaimana", "sekali/sangat": "banget bgt sangat sekali", "tetapi": "tapi tp tetapi namun", "hanya": "cuma cuman hanya cm", "karena": "karena karna krn soalnya", "tahu": "tau tahu", "membuat": "bikin buat membuat", "dengan": "sama dengan dgn", "begitu": "gitu begitu gt", "teman": "temen teman tmn", "uang": "duit uang", "besar": "gede besar", "akan": "bakal akan", "sebenarnya": "sebenernya sebenarnya", "benar": "bener benar", "mendapat": "dapet dapat mendapatkan"}
N["varian_reddit"] = {k: [[w, W[w], round(100 * W[w] / max(1, sum(W[z] for z in v.split())))] for w in sorted(v.split(), key=lambda z: -W[z])] for k, v in V.items()}
# seberapa baik cek_teks.py memisahkan data yang disisihkan
U = {"Reddit (disisihkan)": pas(K["reddit_uji"]), "Reddit pakai aku (disisihkan)": aku(pas(K["reddit_uji"]))}
U.update({"AI 2026: " + m: pas(K["aiuji_" + m]) for m in ("sonnet", "opus", "neon")})
N["uji_pemeriksa"] = {g: {"n": len(v), "ditandai (%)": round(100 * sum(q["keras"] > 0 or q["lunak"] >= 2 for q in (periksa(x)[1] for x in v)) / len(v), 1)} for g, v in U.items()}
json.dump(N, open(AKAR / "data/norma.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

koma = lambda x: re.sub(r"(?<=\d)\.(?=\d)", ",", str(x)); L = []
def tabel(kepala, baris): L.append("| " + " | ".join(kepala) + " |"); L.append("|" + "---|" * len(kepala)); L.extend("| " + " | ".join(koma(x) for x in b) + " |" for b in baris); L.append("")
L += ["# Norma terukur", "", "Dibuat otomatis oleh `scripts/ukur.py`; jangan diedit tangan. Sumber data dan batasannya ada di `data/README.md`.", "",
      "Angka ini batas kewajaran, bukan target. Teks tidak perlu dibuat menyamai persentasenya.", "", "## Teks 25-130 kata: persen teks yang memuat ciri", ""]
tabel(["Ciri"] + [f"{g} (n={N['n'][g]})" for g in G], [[c] + [v[g] for g in G] for c, v in N["persen_teks"].items()])
L += ["## Ritme", ""]; m0 = list(N["ritme"][next(iter(G))])
tabel(["Ukuran"] + list(G), [[m] + [N["ritme"][g][m] for g in G] for m in m0])
L += ["## Caption TikTok Indonesia per tahun (persen caption, minimal 12 kata)", ""]
tabel(["Tahun", "n", "Tanda pisah panjang", "bukan cuma/hanya/sekadar", "Emoji presentasi"], [[t] + list(v.values()) for t, v in N["tiktok"].items()])
L += ["## Bentuk yang dipakai orang di Reddit r/indonesia (sampai Nov 2022)", "", "Persen di antara varian yang sebaris. `sama`, `buat`, dan `dapat` punya arti lain juga, jadi angkanya kasar.", ""]
tabel(["Baku", "Yang dipakai"], [[k, ", ".join(f"{w} {p}%" for w, _, p in v if p >= 2)] for k, v in N["varian_reddit"].items()])
L += ["## Uji `cek_teks.py` pada teks yang tidak dipakai saat menyusun ciri", "", "Ditandai = ada temuan KERAS atau minimal dua LUNAK.", ""]
tabel(["Kelompok", "n", "Ditandai (%)"], [[g] + list(v.values()) for g, v in N["uji_pemeriksa"].items()])
open(AKAR / "references/norma.md", "w", encoding="utf-8", newline="\n").write("\n".join(L).rstrip() + "\n")
print("\n".join(L)); print(N["stif_teratas"][:90])
