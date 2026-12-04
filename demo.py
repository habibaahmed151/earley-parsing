"""Demo: the three solved examples from the presentation, on both recognizers."""
from grammar import Grammar
from earley import recognize, print_chart
from earley_fast import recognize_fast

EXAMPLES = [
    ("Example 1: S -> 0S1 | eps", "S -> 0 S 1 | eps", ["", "01", "0011", "011"]),
    ("Example 2: left recursion, E -> E+a | a", "E -> E + a | a", ["a", "a+a", "a+a+a", "a+", "+a"]),
    ("Example 3: ambiguity, S -> S S | a", "S -> S S | a", ["a", "aaa", "ab", ""]),
]

if __name__ == "__main__":
    for title, text, sentences in EXAMPLES:
        g = Grammar.from_text(text)
        print(f"=== {title}")
        print(f"grammar size |G| = {g.size()}")
        for s in sentences:
            a, b = recognize(g, s), recognize_fast(g, s)
            assert a == b, "the two recognizers disagree!"
            print(f"  input {s!r:8} -> {'ACCEPT' if a else 'REJECT'}")
        print()
    print("=== Chart of Example 1 on input '01' (plain Earley)")
    print_chart(Grammar.from_text("S -> 0 S 1 | eps"), "01")
