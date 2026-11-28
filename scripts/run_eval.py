#!/usr/bin/env python3
"""Usage: run_eval.py --manifest data/manifest.jsonl --audio-dir DIR --model whisper --model-id ID --revision SHA --out results/NAME.json
Audio lives outside git. Hardware must be stated by the operator via --hardware."""
import argparse, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from egycs.harness import load_manifest, evaluate, Partial
from egycs.adapters import REGISTRY

p = argparse.ArgumentParser()
p.add_argument("--manifest", required=True); p.add_argument("--audio-dir", required=True)
p.add_argument("--model", choices=sorted(REGISTRY), required=True)
p.add_argument("--model-id", required=True); p.add_argument("--revision", required=True)
p.add_argument("--hardware", required=True, help="e.g. 'CPU: ..., GPU: none'")
p.add_argument("--budget-s", type=float, default=None, help="stop after N s; rerun to resume from results/.cache")
p.add_argument("--split", default="test"); p.add_argument("--out", required=True)
a = p.parse_args()
cache = os.path.join("results", ".cache", os.path.basename(a.out) + ".jsonl")
os.makedirs(os.path.dirname(cache), exist_ok=True)
try:
    res = evaluate(REGISTRY[a.model](a.model_id, a.revision), load_manifest(a.manifest), a.audio_dir, a.split, cache, a.budget_s)
except Partial as e:
    print("PARTIAL:", e); sys.exit(2)
res["hardware"] = a.hardware
os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
json.dump(res, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{res['model']}: WER {res['wer']:.3f} CER {res['cer']:.3f} latin-term rate {res['terms']['latin_rate']:.3f} -> {a.out}")
