import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from egycs.harness import evaluate
from egycs.adapters import MockAdapter

ROWS = [
 {"clip_id": "a", "speaker_id": "S1", "split": "test", "duration_s": 2.0, "transcript": "الـ deadline بكرة",
  "terms": [{"latin": "deadline", "arabic_variants": ["ديدلاين"]}]},
 {"clip_id": "b", "speaker_id": "S2", "split": "dev", "duration_s": 2.0, "transcript": "x y", "terms": []},
]

class T(unittest.TestCase):
    def test_hand_computed(self):
        # ref normalised: "ال deadline بكره" (3 words)? tatweel removed -> "الـ" becomes "ال"
        # hyp "ال ديدلاين بكره": 1 substitution / 3 words
        m = MockAdapter({"a.wav": "ال ديدلاين بكرة"})
        r = evaluate(m, ROWS, "unused", "test")
        self.assertEqual(r["n_clips"], 1)
        self.assertAlmostEqual(r["wer"], 1 / 3)
        self.assertEqual((r["terms"]["latin"], r["terms"]["transliterated"], r["terms"]["missing"]), (0, 1, 0))
        self.assertTrue(r["simulation"])

    def test_dev_split_excluded_from_test(self):
        r = evaluate(MockAdapter({"a.wav": "x"}), ROWS, "u", "test")
        self.assertNotIn("b", [c["clip_id"] for c in r["per_clip"]])

    def test_empty_split(self):
        with self.assertRaises(ValueError):
            evaluate(MockAdapter({}), ROWS, "u", "nope")

if __name__ == "__main__":
    unittest.main()


class TestResume(unittest.TestCase):
    def test_cache_resume(self):
        import tempfile
        from egycs.harness import Partial
        rows = [dict(ROWS[0], clip_id=str(i)) for i in range(3)]
        calls = []

        class A(MockAdapter):
            def transcribe(self, p):
                calls.append(p); return "x"
        c = os.path.join(tempfile.mkdtemp(), "c.jsonl")
        with self.assertRaises(Partial):
            evaluate(A({}), rows, "u", "test", c, budget_s=-1)  # budget already spent: nothing run
        evaluate(A({}), rows, "u", "test", c)
        n = len(calls)
        evaluate(A({}), rows, "u", "test", c)
        self.assertEqual(len(calls), n)  # second full run uses cache only
