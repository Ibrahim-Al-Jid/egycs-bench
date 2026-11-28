"""WER, CER and English-term preservation. Pure standard library."""
from dataclasses import dataclass, field
import re
from typing import Dict, List, Sequence

from .normalize import normalize


def _edit_distance(a: Sequence, b: Sequence) -> int:
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def wer_counts(ref: str, hyp: str):
    r, h = normalize(ref).split(), normalize(hyp).split()
    return _edit_distance(r, h), len(r)


def cer_counts(ref: str, hyp: str):
    r, h = normalize(ref).replace(" ", ""), normalize(hyp).replace(" ", "")
    return _edit_distance(r, h), len(r)


def corpus_rate(pairs, fn) -> float:
    """Corpus-level rate: total errors / total reference units (not a mean of per-clip rates)."""
    errs = total = 0
    for ref, hyp in pairs:
        e, n = fn(ref, hyp)
        errs += e
        total += n
    if total == 0:
        raise ValueError("empty reference")
    return errs / total


def wer(pairs) -> float:
    return corpus_rate(pairs, wer_counts)


def cer(pairs) -> float:
    return corpus_rate(pairs, cer_counts)


@dataclass
class Term:
    """An annotated English term in a reference utterance.

    latin: the term as written in Latin script (may be multi-word).
    arabic_variants: accepted Arabic-script transliterations, written by annotators.
    """
    latin: str
    arabic_variants: List[str] = field(default_factory=list)


def _contains(norm_text: str, norm_needle: str) -> bool:
    if not norm_needle:
        return False
    return re.search(r"(?<!\S)" + re.escape(norm_needle) + r"(?!\S)", norm_text) is not None


def classify_term(term: Term, hyp: str) -> str:
    """Return 'latin', 'transliterated' or 'missing'. Latin wins if both are present."""
    h = normalize(hyp)
    if _contains(h, normalize(term.latin)):
        return "latin"
    if any(_contains(h, normalize(v)) for v in term.arabic_variants):
        return "transliterated"
    return "missing"


def term_preservation(items: Sequence[tuple]) -> Dict[str, float]:
    """items: (list[Term], hypothesis). Returns three counts and the latin-preservation rate."""
    counts = {"latin": 0, "transliterated": 0, "missing": 0}
    for terms, hyp in items:
        for t in terms:
            counts[classify_term(t, hyp)] += 1
    total = sum(counts.values())
    out: Dict[str, float] = dict(counts)
    out["total"] = total
    out["latin_rate"] = counts["latin"] / total if total else float("nan")
    return out


def bootstrap_ci(values: Sequence[float], n_boot: int = 1000, seed: int = 0, alpha: float = 0.05):
    """Percentile bootstrap CI of the mean over clips (resample clips with replacement)."""
    import random
    rng = random.Random(seed)
    n = len(values)
    if n == 0:
        raise ValueError("no values")
    means = sorted(sum(values[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot))
    return means[int(alpha / 2 * n_boot)], means[int((1 - alpha / 2) * n_boot) - 1]


def bootstrap_corpus_ratio(pairs, n_boot: int = 1000, seed: int = 0, alpha: float = 0.05):
    """Percentile bootstrap CI of a corpus-level ratio sum(err)/sum(n), resampling clips."""
    import random
    rng = random.Random(seed)
    n = len(pairs)
    if n == 0:
        raise ValueError("no pairs")
    vals = []
    for _ in range(n_boot):
        s = [pairs[rng.randrange(n)] for _ in range(n)]
        vals.append(sum(e for e, _ in s) / sum(k for _, k in s))
    vals.sort()
    return vals[int(alpha / 2 * n_boot)], vals[int((1 - alpha / 2) * n_boot) - 1]
