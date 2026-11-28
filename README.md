# EgyCS-Bench

A benchmark for speech recognition of Egyptian Arabic mixed with English (code-switching), plus a small post-corrector model.

**Status: measured on a real-speech Arabic control only (FLEURS ar_eg subset). Code-switching is NOT yet measured: it needs recordings that do not exist yet.** See [docs/method.md](docs/method.md). See [PLAN.md](PLAN.md). Data rules are in [DATA_LICENSES.md](DATA_LICENSES.md).

## Why
Egyptian speakers mix English terms into Arabic sentences ("deadline", "merge request"). A community test repo reports that several ASR models keep only 8 to 25% of the English words on an Egyptian test set (https://github.com/MohammedEl-sayedAhmed/sedjem, claim not yet reproduced here). Public Egyptian speech data is small or restricted (see DATA_LICENSES.md).

## What this repo will contain
1. A term-level metric: English-term preservation rate next to WER and CER.
2. An evaluation harness that runs 5 to 8 open ASR models on the same clips and writes one results table.
3. A leaderboard page and an error analysis (dropped terms, transliterated terms, wrong script).
4. A post-corrector (small seq2seq or LLM with a term lexicon) with a before/after table.

## Layout
    data/            manifests only (IDs, durations, licence, hash). No audio is committed.
    src/egycs/       metric, normalisation, harness, corrector
    scripts/         download + verify, run_eval, build_leaderboard
    results/         raw outputs per model with commit hash
    docs/            method, error analysis, model card
    tests/           metric unit tests

## Run the tests
    python3 -m unittest discover -s tests -v

Standard library only, Python 3.10+. Checked from a clean clone on 2026-11-28.

## Pipeline (once audio exists)
    python3 scripts/validate_manifest.py data/manifest.jsonl
    python3 scripts/run_eval.py --manifest data/manifest.jsonl --audio-dir AUDIO --model whisper --model-id ID --revision SHA --hardware 'CPU/GPU' --out results/NAME.json   # needs `pip install transformers torch`
    python3 scripts/build_leaderboard.py docs/leaderboard.md

The corrector tests use SYNTHETIC data and check wiring only.

## Measured results (FLEURS ar_eg test subset, 107 clips; Arabic control, not code-switched)
See [docs/leaderboard.md](docs/leaderboard.md) (generated from `results/*.json`).

| Model | WER | CER |
|---|---|---|
| faster-whisper small | 0.284 | 0.090 |
| faster-whisper base | 0.495 | 0.162 |
| faster-whisper tiny | 0.644 | 0.232 |

Run it yourself: `pip install faster-whisper`, `python3 scripts/prepare_fleurs.py`, then `scripts/run_eval.py` with `--model faster-whisper` (free, CPU, no account).
