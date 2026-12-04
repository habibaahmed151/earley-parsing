# Earley Parsing in Python (CS311 Final Project)

**Student:** Habiba Ahmed Mohamed  |  **ID:** 24030124  
**Course:** CS311 Introduction to Theoretical Computer Science

## What this project is

A from-scratch Python implementation of **Earley's algorithm** for context-free grammars,
including the speed-up from the research paper below. Given a grammar and a sentence,
the program decides whether the sentence belongs to the language of the grammar
(a *recognizer*).

## Paper

Andreas Opedal, Ran Zmigrod, Tim Vieira, Ryan Cotterell, Jason Eisner.
**Efficient Semiring-Weighted Earley Parsing.** ACL 2023.

- arXiv: https://arxiv.org/abs/2307.02982
- DOI / publication link: [add DOI from the ACL Anthology]

The paper describes Earley's algorithm as a deduction system and shows how splitting
PREDICT and COMPLETE into two rules each (using wildcard items) lowers the worst-case
time from O(N^3 |G||R|) to O(N^3 |G|).

## Files

| File | Purpose |
|---|---|
| `grammar.py` | `Rule` and `Grammar` classes, grammar parsing from text, nullable set |
| `earley.py` | Plain Earley recognizer (PREDICT / SCAN / COMPLETE) with a chart printer |
| `earley_fast.py` | **EarleyFast** from the paper: PRED1, PRED2, SCAN, COMP1, COMP2 |
| `demo.py` | The three solved examples from the presentation |
| `bench.py` | Speed comparison: plain Earley vs EarleyFast |
| `tests/` | Unit tests (known cases and random differential tests) |
| `sample_outputs.txt` | Recorded output of all the commands below |

## How to run

Requires Python 3.8+. No external libraries are used, so there is no `requirements.txt`.

```
python demo.py                          # solved examples
python earley.py                        # plain Earley, with a printed chart
python earley_fast.py                   # EarleyFast
python -m unittest discover tests -v    # all tests
python bench.py                         # speed comparison
```

### Using it on your own grammar

```python
from grammar import Grammar
from earley_fast import recognize_fast

g = Grammar.from_text("E -> E + a | a")   # first rule's left side = start symbol
print(recognize_fast(g, "a+a"))            # True
print(recognize_fast(g, "a+"))             # False
```

Grammar format: one rule per line, symbols separated by spaces, `|` between
alternatives, `eps` for the empty string. Symbols that never appear on a left-hand
side are terminals. A sentence without spaces is split into characters.

## Sample input and output

```
Example 1: S -> 0S1 | eps
  input ''       -> ACCEPT
  input '01'     -> ACCEPT
  input '0011'   -> ACCEPT
  input '011'    -> REJECT
```

More in `sample_outputs.txt`.

## Test cases

Seven grammars, each with accepted and rejected strings: `0^n 1^n`, left recursion,
an ambiguous grammar, epsilon rules, a unit cycle, balanced parentheses, and
palindromes. In addition, a differential test runs 1400 random strings through both
recognizers and checks they always agree.

## Simplifications compared with the paper

- **Recognizer only.** No semiring weights, no parse trees, and no prefix weights
  (Sections 6 and 6.1 of the paper).
- **No EarleyFSA** (Section 7): grammars are plain productions, not a finite-state automaton.
- **No grammar preprocessing** (Appendices E and F: removing unary cycles and nullary
  productions). The paper needs this for weighted parsing; the unweighted recognizer
  here uses sets of items, so it terminates without it.
- **No lookahead and no prioritized agenda** (Appendices G.2 and H). A plain agenda with
  hash-table indices is used instead.
- **Python instead of Cython**, so absolute running times are larger than in the paper.
  The relative speed-up between the two algorithms is what `bench.py` shows.

## Implementation notes

The code was written independently from the paper's description (Table 1, Sections 4 and 5).
The authors' public code was not used.

## References

- Opedal et al., *Efficient Semiring-Weighted Earley Parsing*, ACL 2023, arXiv:2307.02982.
- J. Earley, *An efficient context-free parsing algorithm*, Communications of the ACM 13(2), 1970.
