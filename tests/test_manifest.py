import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from validate_manifest import validate


def row(cid, spk, split, consent=True):
    return dict(clip_id=cid, speaker_id=spk, split=split, duration_s=3.0, sha256="x", mode="read",
                device="phone", consent=consent, licence="TBD", transcript="t", terms=[])


def check(rows):
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8") as f:
        f.write("\n".join(json.dumps(r) for r in rows))
    try:
        return validate(f.name)
    finally:
        os.unlink(f.name)


class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(check([row("a", "S1", "dev"), row("b", "S2", "test")]), [])

    def test_speaker_leak(self):
        self.assertTrue(any("both" in e for e in check([row("a", "S1", "dev"), row("b", "S1", "test")])))

    def test_no_consent(self):
        self.assertTrue(check([row("a", "S1", "dev", consent=False)]))

    def test_duplicate(self):
        self.assertTrue(check([row("a", "S1", "dev"), row("a", "S1", "dev")]))


if __name__ == "__main__":
    unittest.main()
