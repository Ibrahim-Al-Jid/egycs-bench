#!/usr/bin/env python3
"""Validate data/manifest.jsonl: required fields, consent, speaker-disjoint dev/test, no duplicates."""
import json
import sys

REQUIRED = ["clip_id", "speaker_id", "split", "duration_s", "sha256", "mode", "device",
            "consent", "licence", "transcript", "terms"]


def validate(path):
    errors, ids, split_of = [], set(), {}
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            r = json.loads(line)
            for k in REQUIRED:
                if k not in r:
                    errors.append(f"line {n}: missing {k}")
            if r.get("clip_id") in ids:
                errors.append(f"line {n}: duplicate clip_id")
            ids.add(r.get("clip_id"))
            if r.get("consent") is not True:
                errors.append(f"line {n}: consent not true")
            if r.get("split") not in ("dev", "test"):
                errors.append(f"line {n}: bad split")
            prev = split_of.setdefault(r.get("speaker_id"), r.get("split"))
            if prev != r.get("split"):
                errors.append(f"line {n}: speaker {r.get('speaker_id')} in both dev and test")
    return errors


if __name__ == "__main__":
    errs = validate(sys.argv[1] if len(sys.argv) > 1 else "data/manifest.jsonl")
    print("\n".join(errs) if errs else "manifest OK")
    sys.exit(1 if errs else 0)
