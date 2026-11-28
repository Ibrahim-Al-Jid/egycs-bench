# PLAN: EgyCS-Bench

Owner: Ibrahim Hamdy. Status legend: TODO / DOING / DONE. Updated 2026-11-28.

## Goal
Show, with reproducible measurements, how well open ASR models handle Egyptian-Arabic/English code-switching, and whether a small corrector improves it.

## Phase 0: Data licence check (BLOCKS ALL AUDIO WORK) [DONE for the desk check; publisher confirmation for ArzEn still PENDING]
- Read each source's own licence page before downloading. Record verdicts in DATA_LICENSES.md.
- Do not commit any audio or transcripts until the licence allows redistribution. Until then commit manifests and scripts that fetch data to the user's own machine.
- Plan B for data: record our own consented set (see Phase 1b).

## Phase 1: Evaluation set [DOING (licence for recordings decided: CC BY 4.0; speaker recruitment not started, needs people): protocol, consent template, manifest schema + validator, 8 seed prompts done; no recordings, no volunteers yet]
- 1a. Use ArzEn only if its licence is confirmed from the publisher (see DATA_LICENSES.md for the conflicting claims found).
- 1b. Self-recorded set: 100 to 300 short clips from volunteer speakers reading tech-mixed sentences and speaking freely, with written consent and no personal data. Label every English term span by hand, two annotators, report agreement.
- 1c. Split: dev / test, speaker-disjoint. Test is never used for tuning.

## Phase 2: Metrics [DOING: normalisation, WER, CER, term preservation, bootstrap CI and 25 unit tests done. Known limit: Arabic clitics attached to a transliterated term (e.g. the article) count as missing; not yet handled]
- WER, CER after Arabic normalisation (alef variants, ta marbuta, diacritics).
- Term preservation rate: share of annotated English terms that appear in the hypothesis as Latin script, transliterated Arabic, or missing (three separate counts).
- Unit tests with hand-made cases before any model is run.

## Phase 3: Baselines [PARTIAL: 3 Whisper sizes measured on a FLEURS ar_eg control subset (not code-switched). Arabic-specific models and the real code-switched set still TODO]
- Run 5 to 8 open ASR models (Whisper family, plus Arabic-specific open models chosen from current model cards). Pin versions and decoding settings.
- Output: one table, per-model WER, CER, term preservation, speed on the same CPU/GPU, with hardware stated.

## Phase 4: Corrector [DOING: rule-based lexicon corrector + SYNTHETIC generator + seed lexicon (10 terms, unverified spellings). Its synthetic round-trip test checks wiring only. Seq2seq/LLM options and real evaluation: blocked on real data]
- Option A: small seq2seq (fine-tuned) mapping transliterated or dropped terms back to Latin terms using a lexicon.
- Option B: prompted LLM with the lexicon as context, run offline, cost stated.
- Train data: synthetic splice of lexicon terms into Arabic sentences (labeled SYNTHETIC). Evaluate only on the held-out real set.

## Phase 5: Leaderboard + docs [PARTIAL: leaderboard (docs/leaderboard.md) and docs/method.md written; error analysis on code-switched data not possible yet]
- Static leaderboard page, error analysis, model card, honest limitations (speaker count, accents, domain).

## Definition of done
Reproducible with one command from a clean checkout; every table traceable to a results file; limitations section written.

## Risks
- Licence or consent problems: handled by Phase 0 and by committing no audio.
- Small data: report confidence intervals (bootstrap) and say so.

## Working rules
- Measured numbers only. Every number in this repo comes from a script in `src/` or `scripts/` and is stored under `results/` with the commit hash that produced it. Nothing is estimated or invented.
- Anything run on simulated or synthetic data is labeled "SIMULATION" or "SYNTHETIC" wherever it appears (tables, plots, README).
- Each phase ends with a docs update: PLAN status, CHANGELOG line, README steps checked against a clean checkout.
- No secrets, no raw personal data, no third-party data committed unless its licence is recorded in `DATA_LICENSES.md`.
