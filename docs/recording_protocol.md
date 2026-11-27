# Recording protocol (Phase 1b)

Status: DRAFT. No recordings exist yet.

- Target: 100 to 300 clips, 3 to 15 s each, at least 8 speakers (more is better; the speaker count is the main limit and will be reported).
- Two modes per speaker: (a) read prompts from `data/prompts_seed.txt` style lists, (b) 2 minutes of free speech on a tech or work topic, cut into clips.
- Format: 16 kHz mono WAV, quiet room, phone mic is fine. Record device type in the manifest.
- Annotation: each clip has a verbatim transcript, with each English term marked as `{term|latin|arabic_variant1;arabic_variant2}` in `annotations`. Two annotators label independently; report Cohen's kappa on term spans, then adjudicate.
- Split: dev / test, speaker-disjoint (see `scripts/validate_manifest.py`, which fails if a speaker is in both).
- Audio stays outside git until consent forms are signed and the licence is chosen. Only manifests are committed.

## Manifest (`data/manifest.jsonl`, one JSON object per line)
Fields: `clip_id`, `speaker_id`, `split` (dev|test), `duration_s`, `sha256` (of the wav), `mode` (read|free), `device`, `consent` (true), `licence`, `transcript`, `terms` (list of `{latin, arabic_variants}`).
