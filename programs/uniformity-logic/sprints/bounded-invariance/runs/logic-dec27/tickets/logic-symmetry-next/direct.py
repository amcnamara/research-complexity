"""FO3(E,S) with a genuine auxiliary successor. See direct.md for the pin.

The prior printer names the second binary symbol 'lt'. We instantiate
it by S throughout, supply only consecutive pairs, and print S(x,y).
Nothing here guesses an order or searches for a satisfying structure.
"""

from functools import cache
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-symmetry-fo"))
from grid import ALL, E, EMPTY, I, LT as S, Sentence, Term, dom, ran, union
from machine import History
from geometry import check_text


def power(r, n):
    if n < 0:
        raise ValueError("negative exponent")
    if not n:
        return I
    if n == 1:
        return r
    half = power(r, n // 2)
    even = half @ half
    return even @ r if n % 2 else even


class NextSentence(Sentence):
    """The only relation letters in the expanded sentence are E and S."""

    def text(self):
        raw = super().text()
        out = re.sub(r"\(([xyz]) < ([xyz])\)", r"S(\1,\2)", raw)
        if "<" in out:
            raise ValueError("untranslated atom")
        return out

    def check_printing(self):
        # Parse all tokens, scopes and endpoints before the lexical renaming.
        # Then verify the renaming is invertible and the old token is absent.
        original = Sentence()
        original.rules = self.rules
        check_text(original)
        out = self.text()
        assert re.sub(r"S\(([xyz]),([xyz])\)", r"(\1 < \2)", out) == original.text()
        return len(out)

    def violations(self, n, edges, traversal=None):
        if traversal is None:
            traversal = range(n)
        if sorted(traversal) != list(range(n)):
            raise ValueError("the auxiliary input must be one spanning traversal")
        return super().violations(n, edges, zip(traversal, traversal[1:]))


def adapt(old):
    """Keep the grid and machine predicates. Replace their use of order.

    Check that every remaining use of the old comparison lies inside
    the definition of immediate succession, and replace that term by S.
    """
    @cache
    def replace(term):
        if (term.op == "diff" and term.args[0] is S
                and term.args[1].op == "comp" and term.args[1].args == (S, S)):
            return S
        if term is S:
            raise ValueError("a comparison survived outside a successor")
        if not term.args:
            return term
        return Term(term.op, tuple(map(replace, term.args)))

    out = NextSentence()
    remove = {"irreflexive", "transitive", "comparable", "increasing"}
    removed = [label for label, _, _ in old.rules if label in remove]
    if sorted(removed) != sorted(remove):
        raise ValueError("unexpected original guards")
    out.rules = [(name, sign, replace(t)) for name, sign, t in old.rules
                 if name not in remove]
    a, h = replace(old.cells), replace(old.horizontal)
    c = a @ power(S, old.width) @ a
    out.subset("endpoint", dom(h), dom(c))
    out.subset("shift", h @ c, c @ h)
    out.width = old.width
    replace.cache_clear()
    return out


def compile_machine(machine):
    """One sentence for every cutoff, for the specified transition table."""
    return adapt(History(machine))
