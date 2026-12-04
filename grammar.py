"""Grammar representation for the Earley parser (CS311 Phase 2)."""
from collections import namedtuple

# A production A -> rhs.  rhs is a tuple of symbols; the empty tuple means epsilon.
Rule = namedtuple("Rule", ["lhs", "rhs"])

EPSILON_WORDS = {"eps", "epsilon", "ε", "''"}


class Grammar:
    """A context-free grammar G = <N, Sigma, R, S>."""

    def __init__(self, rules, start):
        self.rules = list(rules)
        self.start = start
        # Nonterminals are exactly the symbols that appear on a left-hand side.
        self.nonterminals = {r.lhs for r in self.rules}
        # Index: nonterminal -> its rules (fast lookup for PREDICT).
        self.rules_for = {}
        for r in self.rules:
            self.rules_for.setdefault(r.lhs, []).append(r)
        self.nullable = self._compute_nullable()

    def is_nonterminal(self, symbol):
        return symbol in self.nonterminals

    def _compute_nullable(self):
        """Nonterminals A with A =>* epsilon, found by fixed-point iteration."""
        nullable = set()
        changed = True
        while changed:
            changed = False
            for r in self.rules:
                if r.lhs not in nullable and all(s in nullable for s in r.rhs):
                    nullable.add(r.lhs)
                    changed = True
        return nullable

    def size(self):
        """|G|: sum of the sizes (1 + arity) of all productions."""
        return sum(1 + len(r.rhs) for r in self.rules)

    @classmethod
    def from_text(cls, text):
        """Parse a grammar written like:  S -> 0 S 1 | eps
        The first rule's left-hand side is the start symbol.
        Symbols are separated by spaces."""
        rules, start = [], None
        for line in text.strip().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            lhs, rhs_part = line.split("->")
            lhs = lhs.strip()
            start = start or lhs
            for alternative in rhs_part.split("|"):
                symbols = tuple(alternative.split())
                if len(symbols) == 1 and symbols[0] in EPSILON_WORDS:
                    symbols = ()
                rules.append(Rule(lhs, symbols))
        return cls(rules, start)


def tokenize(sentence):
    """Split a sentence into tokens: by spaces if it has any, else by character."""
    return sentence.split() if " " in sentence else list(sentence)
