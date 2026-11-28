"""Phase 4, Option A-lite: rule-based lexicon corrector (no learning). Maps Arabic-script
transliterations of known English terms back to Latin script. Handles the attached Arabic article
(ال / وال / بال / لل-free forms) as a prefix. Also provides a SYNTHETIC data generator."""
import json
import random
import re
from typing import List, Tuple

from .normalize import normalize

_PREFIXES = ["", "ال", "و", "وال", "بال", "ب", "ل", "كال", "فال"]


def load_lexicon(path: str):
    return json.load(open(path, encoding="utf-8"))["terms"]


def correct(text: str, lexicon) -> str:
    """Operate on normalised text. Longest variant first. Prefix is kept as a separate token (e.g. 'ال')."""
    t = normalize(text)
    pairs = sorted(((normalize(v), e["latin"]) for e in lexicon for v in e["arabic_variants"]),
                   key=lambda p: -len(p[0]))
    for var, latin in pairs:
        pat = r"(?<!\S)(" + "|".join(map(re.escape, [normalize(p) for p in _PREFIXES])) + r")" + re.escape(var) + r"(?!\S)"
        t = re.sub(pat, lambda m: (m.group(1) + " " if m.group(1) else "") + latin, t)
    return t


_FRAMES = ["لازم نخلص {X} النهارده", "انا شفت {X} امبارح", "ممكن نتكلم عن {X} بعدين", "فين {X} بتاع المشروع"]


def synthetic_pairs(lexicon, n: int, seed: int = 0) -> List[Tuple[str, str]]:
    """SYNTHETIC: (noisy_hyp, target) pairs made by splicing lexicon terms into template sentences.
    Not real speech. For training/smoke tests only; never report as a benchmark result."""
    rng = random.Random(seed)
    out = []
    for _ in range(n):
        e = rng.choice(lexicon)
        frame = rng.choice(_FRAMES)
        out.append((frame.replace("{X}", rng.choice(e["arabic_variants"])), frame.replace("{X}", e["latin"])))
    return out
