#!/usr/bin/env python3
"""Unduh korpus mentah ke folder cache (sekitar 1,3 GB). Pakai: python unduh_korpus.py <folder_cache>

Butuh pyarrow dan huggingface_hub untuk sampel TikTok. Berkas yang sudah ada dilewati.
Sampel AI (gen/*.txt) dibuat terpisah, lihat data/README.md.
"""
import json, random, sys, time, urllib.parse, urllib.request
from pathlib import Path

HF = "https://huggingface.co/datasets/"
STIF = "https://raw.githubusercontent.com/haryoa/stif-indonesia/main/data/labelled/"
BERKAS = {
    "reddit_raw.json": HF + "w11wo/reddit_indonesia_sarcastic/resolve/main/raw_data/reddit_indonesia_sarcastic.json",
    "khotijah.csv": HF + "w11wo/twitter_indonesia_sarcastic/resolve/main/raw_data/khotijah.csv",
    "kidz_train.parquet": HF + "KidzRizal/twitter-sentiment-analysis/resolve/main/data/train-00000-of-00001-74e61cd693c0467d.parquet",
    **{f"stif/{s}.{k}": STIF + f"{s}.{k}" for s in ("train", "dev", "test") for k in ("for", "inf")},
}


def wildchat(p):
    with open(p, "w", encoding="utf-8") as out:
        for ds in ("allenai/WildChat-1M", "allenai/WildChat-4.8M"):
            off, tot = 0, 1
            while off < min(tot, 4000):
                u = "https://datasets-server.huggingface.co/filter?" + urllib.parse.urlencode({"dataset": ds, "config": "default", "split": "train", "where": "\"language\"='Indonesian'", "offset": off, "length": 100})
                for coba in range(6):
                    try:
                        d = json.load(urllib.request.urlopen(u, timeout=120)); break
                    except Exception as e:
                        print("coba lagi:", e); time.sleep(5 * (coba + 1))
                else:
                    break
                tot = d["num_rows_total"]; off += len(d["rows"])
                if not d["rows"]:
                    break
                for r in d["rows"]:
                    r = r["row"]
                    out.write(json.dumps({"ds": ds, "h": r["conversation_hash"], "model": r["model"], "ts": r["timestamp"], "c": [{"role": m["role"], "content": m["content"]} for m in r["conversation"]]}, ensure_ascii=False) + "\n")


def tiktok(p):
    import pyarrow.compute as pc, pyarrow.parquet as pq
    from huggingface_hub import HfFileSystem
    fs = HfFileSystem(token=False); random.seed(1)
    with open(p, "w", encoding="utf-8") as out:
        for fn in ("videos-05", "videos-19"):
            f = pq.ParquetFile(fs.open(f"datasets/kunalmiind/tiktok-videos-4b/{fn}.parquet", block_size=2**22))
            for g in random.sample(range(f.metadata.num_row_groups), 12):
                tb = f.read_row_group(g, columns=["desc", "language", "create_time"])
                for r in tb.filter(pc.equal(pc.cast(tb["language"], "string"), "id")).to_pylist():
                    if r["desc"] and len(r["desc"].split()) >= 6:
                        out.write(json.dumps({"desc": r["desc"], "create_time": str(r["create_time"])}, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    akar = Path(sys.argv[1]); (akar / "stif").mkdir(parents=True, exist_ok=True)
    for nama, url in BERKAS.items():
        if not (akar / nama).exists():
            print("unduh", nama, flush=True); urllib.request.urlretrieve(url, akar / nama)
    for nama, f in (("wildchat_id.jsonl", wildchat), ("tiktok_id.jsonl", tiktok)):
        if not (akar / nama).exists():
            print("ambil", nama, flush=True); f(akar / nama)
