# Data licences (checked 2026-11-28)

This is a research log, not legal advice. Re-check each publisher page before use. "Not stated" means "not granted".

| Source | What | Licence found | Verdict for this repo |
|---|---|---|---|
| ArzEn speech corpus (GUC, LREC 2020; https://aclanthology.org/2020.lrec-1.523/ , https://sites.google.com/view/arzen-corpus/home) | ~12 h Egyptian Arabic-English code-switched interviews, 38 speakers | Publisher page excerpt shows no licence. A catalogue (ngano.dev) says "source does not state commercial use" and access is gated by a request form. A third-party Hugging Face copy (marioraafat10/arzen-clean) says CC BY-SA 4.0 "inherited from ArzEn", which is the copier's claim and is NOT confirmed by the publisher. | DO NOT commit or redistribute. Get written confirmation from the publisher, or have each user download it themselves under its terms. |
| MGB-3 Egyptian | 16 h YouTube speech | Paper does not state; one catalogue lists research-only | Do not redistribute. Evaluation-only use on a user's own machine at most, after reading the terms. |
| CALLHOME Egyptian | 1997 telephone speech | LDC user agreement | Not usable without LDC membership. Not Egyptian-English mixing anyway. |
| ASR-EgArbCSC (MagicHub) | 5.5 h conversations | CC BY-NC-ND 4.0 | Non-commercial, no derivatives: do not re-segment or redistribute. |
| ArzEn-MultiGenre (Al-Sabbagh) | 25,557 Egyptian-English text pairs | CC BY 4.0 on the release; underlying texts (novels, subtitles, songs) have separate rights | Possible for lexicon mining only after rights check. Do not redistribute text. |
| Common Voice Arabic 27.0 | Scripted MSA-dominated speech | CC0-1.0 (https://mozilladatacollective.com/datasets/cmu5wom3z00ceo107guxtg4xa) | Usable, but scripted and not code-switched. Useful only as an Arabic-only control. |
| FLEURS ar_eg test (Google; https://huggingface.co/datasets/google/fleurs) | Read speech, Egyptian-labelled speakers, MSA-style sentences; 427 unique test clips | CC BY 4.0 (dataset card on Hugging Face, checked 2026-11-28) | Used as a real-speech Arabic control only, NOT code-switched. Audio and transcripts are fetched by `scripts/prepare_fleurs.py` into data/raw (gitignored). Committed: clip IDs, hashes, durations. Attribution: FLEURS, Conneau et al. 2022. |
| Self-recorded set (this repo) | Volunteer clips | Our own, with written consent | Preferred. Consent form template in docs/consent.md. Published recordings will use CC BY 4.0 (decision recorded 2026-11-28). |

Source for the licence summary of Egyptian datasets: https://www.bayanatlabs.com/insights/egyptian-arabic-data (secondary source, verify against each publisher).

## Decision
No third-party audio is committed. The repo ships scripts and manifests (IDs, durations, hashes). Our own consented recordings are the only audio we may publish.
