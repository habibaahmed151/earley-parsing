"""Test cases for the Earley recognizer. Run:  python -m unittest discover tests"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from grammar import Grammar
from earley import recognize

CASES = {
    "0^n 1^n": ("S -> 0 S 1 | eps",
                ["", "01", "0011", "000111"], ["0", "1", "10", "011", "001", "0101"]),
    "left recursion": ("E -> E + a | a",
                       ["a", "a+a", "a+a+a"], ["", "+", "a+", "+a", "aa"]),
    "ambiguous": ("S -> S S | a",
                  ["a", "aa", "aaa", "aaaa"], ["", "b", "ab"]),
    "epsilon rules": ("S -> A B\nA -> eps | a\nB -> eps | b",
                      ["", "a", "b", "ab"], ["ba", "aa", "bb", "abb"]),
    "unit cycle": ("A -> B\nB -> A | a",
                   ["a"], ["", "aa", "b"]),
    "balanced parentheses": ("S -> ( S ) S | eps",
                             ["", "()", "(())", "()()", "(()())"], [")(", "(", "())", "(()"]),
    "palindromes": ("S -> a S a | b S b | a | b | eps",
                    ["", "a", "aa", "aba", "abba", "baab"], ["ab", "abb", "aab"]),
}


class TestEarley(unittest.TestCase):
    def test_all_cases(self):
        for name, (text, accepted, rejected) in CASES.items():
            g = Grammar.from_text(text)
            for s in accepted:
                with self.subTest(grammar=name, string=s, expected="accept"):
                    self.assertTrue(recognize(g, s))
            for s in rejected:
                with self.subTest(grammar=name, string=s, expected="reject"):
                    self.assertFalse(recognize(g, s))

    def test_nullable(self):
        g = Grammar.from_text("S -> A B\nA -> eps | a\nB -> eps | b\nC -> c")
        self.assertEqual(g.nullable, {"S", "A", "B"})

    def test_grammar_size(self):
        g = Grammar.from_text("S -> 0 S 1 | eps")  # sizes 4 and 1
        self.assertEqual(g.size(), 5)


if __name__ == "__main__":
    unittest.main()
