"""Small benchmark: plain Earley vs EarleyFast on a grammar with many rules.

Grammar:  S -> S X | X ;  X -> A1 | ... | Am ;  Ai -> t     (input: t^n)
Many different rules finish over the same span, which is exactly where
EarleyFast merges work (COMP1 / PRED1) and plain Earley repeats it.
"""
import time
from grammar import Grammar
from earley import recognize
from earley_fast import recognize_fast


def make_grammar(m):
    lines = ["S -> S X | X", "X -> " + " | ".join(f"A{i}" for i in range(m))]
    lines += [f"A{i} -> t" for i in range(m)]
    return Grammar.from_text("\n".join(lines))


def timed(fn, g, s):
    start = time.perf_counter()
    result = fn(g, s)
    return result, time.perf_counter() - start


if __name__ == "__main__":
    n = 25
    sentence = ["t"] * n
    print(f"input length N = {n}")
    print(f"{'rules m':>8} {'|G|':>6} {'Earley (s)':>11} {'EarleyFast (s)':>15} {'speed-up':>9}")
    for m in (10, 50, 100, 200):
        g = make_grammar(m)
        ok1, t1 = timed(recognize, g, sentence)
        ok2, t2 = timed(recognize_fast, g, sentence)
        assert ok1 == ok2 is True
        print(f"{m:>8} {g.size():>6} {t1:>11.3f} {t2:>15.3f} {t1 / t2:>8.1f}x")
