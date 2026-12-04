"""Tests for EarleyFast. Run:  python -m unittest discover tests"""
import os, random, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from grammar import Grammar
from earley import recognize
from earley_fast import recognize_fast
from test_earley import CASES


class TestEarleyFast(unittest.TestCase):
    def test_known_cases(self):
        """Same accept / reject lists as the plain recognizer."""
        for name, (text, accepted, rejected) in CASES.items():
            g = Grammar.from_text(text)
            for s in accepted:
                with self.subTest(grammar=name, string=s):
                    self.assertTrue(recognize_fast(g, s))
            for s in rejected:
                with self.subTest(grammar=name, string=s):
                    self.assertFalse(recognize_fast(g, s))

    def test_agrees_with_plain_earley_on_random_strings(self):
        """Differential test: both recognizers must give the same answer."""
        random.seed(311)
        alphabets = {"0^n 1^n": "01", "left recursion": "a+", "ambiguous": "ab",
                     "epsilon rules": "ab", "unit cycle": "ab",
                     "balanced parentheses": "()", "palindromes": "ab"}
        for name, (text, _, _) in CASES.items():
            g = Grammar.from_text(text)
            for _ in range(200):
                s = "".join(random.choice(alphabets[name]) for _ in range(random.randint(0, 8)))
                with self.subTest(grammar=name, string=s):
                    self.assertEqual(recognize(g, s), recognize_fast(g, s))


if __name__ == "__main__":
    unittest.main()
