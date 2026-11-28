import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from egycs.corrector import correct, load_lexicon, synthetic_pairs
from egycs.normalize import normalize
LEX = load_lexicon(os.path.join(os.path.dirname(__file__), "..", "data", "lexicon_seed.json"))

class T(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(correct("عملت ريفيو", LEX), "عملت review")
    def test_article_prefix(self):
        self.assertEqual(correct("الديدلاين بكرة", LEX), "ال deadline بكره")
    def test_multiword(self):
        self.assertEqual(correct("ميرج ريكويست جديد", LEX), "merge request جديد")
    def test_untouched(self):
        self.assertEqual(correct("حاجه تانيه", LEX), "حاجه تانيه")
    def test_synthetic_roundtrip_is_label_only(self):
        # The rule corrector inverts the generator by construction, so this checks wiring, NOT quality.
        for hyp, tgt in synthetic_pairs(LEX, 20):
            self.assertEqual(correct(hyp, LEX), normalize(tgt))
if __name__ == "__main__":
    unittest.main()
