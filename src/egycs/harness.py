"""Run an adapter over a manifest and compute metrics. Writes one results JSON with the commit hash."""
import json
import os
import subprocess
import time
from typing import List

from .metrics import Term, wer_counts, cer_counts, term_preservation, bootstrap_ci


def load_manifest(path: str) -> List[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def git_commit(repo_dir: str = ".") -> str:
    try:
        sha = subprocess.check_output(["git", "-C", repo_dir, "rev-parse", "HEAD"], text=True).strip()
        dirty = subprocess.check_output(["git", "-C", repo_dir, "status", "--porcelain"], text=True).strip()
        return sha + ("+dirty" if dirty else "")
    except Exception:
        return "unknown"


def evaluate(adapter, rows: List[dict], audio_dir: str, split: str = "test") -> dict:
    rows = [r for r in rows if r["split"] == split]
    if not rows:
        raise ValueError(f"no rows in split {split}")
    per_clip, term_items, secs = [], [], 0.0
    for r in rows:
        t0 = time.perf_counter()
        hyp = adapter.transcribe(os.path.join(audio_dir, r["clip_id"] + ".wav"))
        secs += time.perf_counter() - t0
        we, wn = wer_counts(r["transcript"], hyp)
        ce, cn = cer_counts(r["transcript"], hyp)
        per_clip.append({"clip_id": r["clip_id"], "wer_err": we, "wer_n": wn, "cer_err": ce,
                         "cer_n": cn, "hyp": hyp, "duration_s": r["duration_s"]})
        term_items.append(([Term(t["latin"], t.get("arabic_variants", [])) for t in r["terms"]], hyp))
    wn_tot = sum(c["wer_n"] for c in per_clip)
    cn_tot = sum(c["cer_n"] for c in per_clip)
    wer = sum(c["wer_err"] for c in per_clip) / wn_tot
    cer = sum(c["cer_err"] for c in per_clip) / cn_tot
    clip_wers = [c["wer_err"] / c["wer_n"] for c in per_clip if c["wer_n"]]
    lo, hi = bootstrap_ci(clip_wers)
    audio_s = sum(c["duration_s"] for c in per_clip)
    return {
        "model": adapter.name, "settings": adapter.settings,
        "simulation": bool(getattr(adapter, "simulation", False)),
        "split": split, "n_clips": len(per_clip),
        "wer": wer, "wer_ci95_mean_of_clips": [lo, hi], "cer": cer,
        "terms": term_preservation(term_items),
        "rtf": secs / audio_s if audio_s else None,
        "commit": git_commit(), "per_clip": per_clip,
    }
