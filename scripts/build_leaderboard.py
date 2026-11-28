#!/usr/bin/env python3
"""Build a markdown leaderboard from results/*.json. Simulation results are labelled and sorted last."""
import glob, json, sys

rows = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("results/*.json"))]
rows.sort(key=lambda r: (r.get("simulation", False), r["wer"]))
out = ["# Leaderboard", "", "Generated from results/*.json by scripts/build_leaderboard.py. Rows marked SIMULATION are harness tests, not model quality.", "",
       "| Model | n clips | WER | WER 95% CI (bootstrap over clips) | CER | Latin terms kept | Transliterated | Missing | RTF | Hardware | Commit |",
       "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    t = r["terms"]
    name = r["model"] + (" **SIMULATION**" if r.get("simulation") else "")
    rtf = "n/a" if r.get("rtf") is None else f"{r['rtf']:.3f}"
    out.append(f"| {name} | {r['n_clips']} | {r['wer']:.3f} | {r['wer_ci95'][0]:.3f} to {r['wer_ci95'][1]:.3f} | "
               f"{r['cer']:.3f} | {('n/a (no annotated terms)' if t['total']==0 else str(t['latin'])+'/'+str(t['total']))} | {t['transliterated']} | {t['missing']} | {rtf} | {r.get('hardware','not stated')} | {r['commit'][:8]} |")
if not rows:
    out.append("| (no results yet) | | | | | | | | | | |")
open(sys.argv[1] if len(sys.argv) > 1 else "docs/leaderboard.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
