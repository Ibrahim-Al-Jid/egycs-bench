#!/usr/bin/env python3
"""Fetch FLEURS ar_eg test (CC BY 4.0, Google; https://huggingface.co/datasets/google/fleurs) into a local dir
(NOT committed), pick a deterministic subset (every STEP-th unique clip by file name order), write a local
manifest (with transcripts) and a committable ids file (ids + sha256 + duration only).
Real speech, but READ MSA-style text by Egyptian-labelled speakers: an Arabic control, NOT code-switched."""
import argparse, csv, hashlib, json, os, tarfile, urllib.request
import av  # from faster-whisper's dependencies; handles float WAV

BASE = "https://huggingface.co/datasets/google/fleurs/resolve/main/data/ar_eg"
p = argparse.ArgumentParser()
p.add_argument("--out", default="data/raw/fleurs_ar_eg"); p.add_argument("--step", type=int, default=4)
a = p.parse_args()
os.makedirs(a.out, exist_ok=True)
tsv, tgz = f"{a.out}/test.tsv", f"{a.out}/test.tar.gz"
if not os.path.exists(tsv): urllib.request.urlretrieve(f"{BASE}/test.tsv", tsv)
if not os.path.exists(tgz): urllib.request.urlretrieve(f"{BASE}/audio/test.tar.gz", tgz)
rows, seen = [], set()
for r in csv.reader(open(tsv, encoding="utf-8"), delimiter="\t"):
    if r[1] in seen: continue
    seen.add(r[1]); rows.append(r)
rows.sort(key=lambda r: r[1]); pick = {r[1]: r for r in rows[::a.step]}
wav_dir = f"{a.out}/wav"; os.makedirs(wav_dir, exist_ok=True)
with tarfile.open(tgz) as t:
    for m in t:
        n = os.path.basename(m.name)
        if n in pick and not os.path.exists(f"{wav_dir}/{n}"):
            open(f"{wav_dir}/{n}", "wb").write(t.extractfile(m).read())
man, ids = [], []
for n, r in sorted(pick.items()):
    path = f"{wav_dir}/{n}"
    with av.open(path) as c: dur = float(c.duration) / 1_000_000
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    cid = n[:-4]
    man.append({"clip_id": cid, "speaker_id": "unknown", "split": "test", "duration_s": round(dur, 3), "sha256": sha,
                "mode": "read", "device": "unknown", "consent": True, "licence": "CC-BY-4.0 (FLEURS)",
                "transcript": r[3], "terms": []})
    ids.append({"clip_id": cid, "sha256": sha, "duration_s": round(dur, 3)})
with open(f"{a.out}/manifest.jsonl", "w", encoding="utf-8") as f:
    for m in man: f.write(json.dumps(m, ensure_ascii=False) + "\n")
os.makedirs("data", exist_ok=True)
json.dump({"source": "google/fleurs ar_eg test", "licence": "CC-BY-4.0", "step": a.step, "n": len(ids), "clips": ids},
          open("data/fleurs_ar_eg_subset_ids.json", "w"), indent=0)
print(len(man), "clips,", round(sum(m["duration_s"] for m in man) / 60, 1), "min")
