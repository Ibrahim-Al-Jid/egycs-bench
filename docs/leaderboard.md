# Leaderboard

Generated from results/*.json by scripts/build_leaderboard.py. Rows marked SIMULATION are harness tests, not model quality.

| Model | n clips | WER | WER 95% CI (bootstrap over clips) | CER | Latin terms kept | Transliterated | Missing | RTF | Hardware | Commit |
|---|---|---|---|---|---|---|---|---|---|---|
| Systran/faster-whisper-small | 107 | 0.284 | 0.250 to 0.318 | 0.090 | n/a (no annotated terms) | 0 | 0 | 0.479 | Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz, 1 vCPU, 1 thread, 1 GB RAM, no GPU | b8732cb2 |
| Systran/faster-whisper-base | 107 | 0.495 | 0.458 to 0.535 | 0.162 | n/a (no annotated terms) | 0 | 0 | 0.157 | Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz, 1 vCPU, 1 thread, 1 GB RAM, no GPU | b8732cb2 |
| Systran/faster-whisper-tiny | 107 | 0.644 | 0.613 to 0.677 | 0.232 | n/a (no annotated terms) | 0 | 0 | 0.083 | Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz, 1 vCPU, 1 thread, 1 GB RAM, no GPU | b8732cb2 |
