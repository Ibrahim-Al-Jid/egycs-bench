# Method and limitations

## What was measured (2026-11-28)
Three open models (faster-whisper tiny, base, small; CTranslate2 int8, greedy decoding, temperature 0, no VAD, language forced to Arabic) on a deterministic subset of FLEURS ar_eg test: every 4th unique clip by file name, 107 clips, 18.1 min. Reproduce with `scripts/prepare_fleurs.py` then `scripts/run_eval.py` (see README). Model revisions, library version, hardware and the commit hash are inside each `results/*.json`.

Metrics: WER and CER after normalisation (`src/egycs/normalize.py`), computed at corpus level (total errors over total reference units). The 95% interval is a percentile bootstrap over clips (1000 resamples, seed 0) of the corpus-level WER. RTF = transcription seconds / audio seconds on 1 vCPU thread, model load excluded; it is hardware specific and was accumulated over several resumed runs of the same process settings.

## What this is NOT
- It is not a code-switching result. FLEURS ar_eg has no annotated English terms, so term preservation is reported as n/a. That metric is only unit-tested on hand-made cases. The headline question of this project (English-term preservation in Egyptian speech) is still unmeasured.
- FLEURS is read speech of MSA-style sentences. WER here says little about spontaneous Egyptian dialect.
- Speaker identity is not given in FLEURS, so speaker-disjointness cannot be checked. Subset of 107 clips, one decoding setting, no tuning.
- Only Whisper-family models were run. No Arabic-specific model was run: no small, CPU-runnable, openly licensed one was verified in this pass, and the machine has 1 GB RAM.
- No corrector evaluation on real data. The corrector tests are SYNTHETIC and check wiring only.
- Arabic clitics attached to a transliterated term count as "missing" in term preservation.

## Paid or heavier path (one switch)
Larger models (medium, large-v3) or a GPU need only a different `--model-id`/`--revision` for `run_eval.py` on a bigger machine; no code change. An LLM-based corrector (Phase 4 option B) would be a new adapter and would cost money per call, so it is not implemented.
