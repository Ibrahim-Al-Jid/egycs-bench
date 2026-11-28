"""Hand-made cases. Expected values were computed by hand, not by running the code."""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from egycs import normalize, wer, cer, Term, classify_term, term_preservation, bootstrap_ci
from egycs.metrics import bootstrap_corpus_ratio


class TestNormalize(unittest.TestCase):
    def test_alef_variants(self):
        self.assertEqual(normalize("أحمد إبراهيم آمن"), "احمد ابراهيم امن")

    def test_ta_marbuta_and_ya(self):
        self.assertEqual(normalize("مدرسة"), "مدرسه")
        self.assertEqual(normalize("على"), "علي")

    def test_diacritics_tatweel(self):
        self.assertEqual(normalize("مُحَمَّد"), "محمد")
        self.assertEqual(normalize("مـحـمد"), "محمد")

    def test_latin_lowercase_and_punct(self):
        self.assertEqual(normalize("Deadline, الأسبوع!"), "deadline الاسبوع")

    def test_arabic_digits(self):
        self.assertEqual(normalize("٣ ايام"), "3 ايام")


class TestWerCer(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(wer([("a b c", "a b c")]), 0.0)

    def test_one_substitution_of_four(self):
        self.assertAlmostEqual(wer([("a b c d", "a x c d")]), 0.25)

    def test_deletion_and_insertion(self):
        self.assertAlmostEqual(wer([("a b c d", "a b c")]), 0.25)
        self.assertAlmostEqual(wer([("a b", "a b c d")]), 1.0)

    def test_corpus_level_not_mean_of_means(self):
        # 1 error / 2 words and 0 errors / 8 words -> 1/10, not (0.5+0)/2
        self.assertAlmostEqual(wer([("a b", "a x"), ("c d e f g h i j", "c d e f g h i j")]), 0.1)

    def test_normalisation_applied(self):
        self.assertEqual(wer([("أحمد", "احمد")]), 0.0)

    def test_cer(self):
        # "abcd" vs "abxd": 1 error / 4 chars
        self.assertAlmostEqual(cer([("abcd", "abxd")]), 0.25)

    def test_empty_reference_raises(self):
        with self.assertRaises(ValueError):
            wer([("", "a")])


class TestTerms(unittest.TestCase):
    deadline = Term("deadline", ["ديدلاين", "ديد لاين"])

    def test_latin(self):
        self.assertEqual(classify_term(self.deadline, "الـ Deadline بكرة"), "latin")

    def test_transliterated(self):
        self.assertEqual(classify_term(self.deadline, "الديدلاين بكرة"), "missing")  # attached article: no match
        self.assertEqual(classify_term(self.deadline, "ال ديدلاين بكرة"), "transliterated")

    def test_missing(self):
        self.assertEqual(classify_term(self.deadline, "الموعد بكرة"), "missing")

    def test_no_substring_match(self):
        self.assertEqual(classify_term(Term("git"), "digital"), "missing")

    def test_multiword(self):
        t = Term("merge request", ["ميرج ريكويست"])
        self.assertEqual(classify_term(t, "عملت merge request امبارح"), "latin")
        self.assertEqual(classify_term(t, "عملت ميرج ريكويست امبارح"), "transliterated")

    def test_preservation_counts(self):
        items = [([self.deadline, Term("bug", ["باج"])], "deadline و باج"),
                 ([Term("merge request", ["ميرج ريكويست"])], "حاجه تانيه")]
        r = term_preservation(items)
        self.assertEqual((r["latin"], r["transliterated"], r["missing"], r["total"]), (1, 1, 1, 3))
        self.assertAlmostEqual(r["latin_rate"], 1 / 3)

    def test_empty_is_nan(self):
        self.assertTrue(math.isnan(term_preservation([([], "x")])["latin_rate"]))


class TestBootstrap(unittest.TestCase):
    def test_constant_values(self):
        self.assertEqual(bootstrap_ci([0.5] * 10), (0.5, 0.5))

    def test_deterministic_and_ordered(self):
        a = bootstrap_ci([0.0, 1.0, 0.0, 1.0, 1.0], seed=1)
        self.assertEqual(a, bootstrap_ci([0.0, 1.0, 0.0, 1.0, 1.0], seed=1))
        self.assertLessEqual(a[0], a[1])


class TestCorpusBootstrap(unittest.TestCase):
    def test_constant_ratio(self):
        self.assertEqual(bootstrap_corpus_ratio([(1, 4)] * 5), (0.25, 0.25))

    def test_brackets_point_estimate(self):
        pairs = [(0, 10), (5, 10), (1, 10), (9, 10), (2, 10)]
        lo, hi = bootstrap_corpus_ratio(pairs)
        self.assertLessEqual(lo, 17 / 50)
        self.assertGreaterEqual(hi, 17 / 50)


if __name__ == "__main__":
    unittest.main()
