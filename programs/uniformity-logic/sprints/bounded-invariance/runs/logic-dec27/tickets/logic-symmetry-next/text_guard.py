"""Three-variable interpretation of two-successor texts. See text.md."""

from itertools import islice, permutations
from math import factorial
import re

from direct import E, S, I, EMPTY, NextSentence, dom, power, ran, union
from grid import emit


class Text(NextSentence):
    def __init__(self, q):
        super().__init__()
        if q < 1:
            raise ValueError("alphabet must be nonempty")
        m = 2
        while factorial(m) < q:
            m += 1
        self.k = k = m+1
        self.codes = list(islice(permutations(range(1, k)), q))
        step = [power(E, i) for i in range(k+1)]
        first = I - ran(S)
        agree = S & step[k]
        double = agree @ agree
        self.starts = a = (first | ran(first @ agree) | dom(double)
                           | (dom(agree) & ran(agree)) | ran(double))
        self.require("start", a)
        self.subset("prefix", S @ a, a @ S)
        self.subset("out-degree", ~E @ E, I)
        self.subset("in-degree", E @ ~E, I)
        self.subset("full block", a, dom(step[k-1]))
        positions = [ran(a @ p) for p in step[:k]]
        self.subset("cover", I, union(positions))
        for j in range(k):
            for i in range(j):
                self.subset("partition", positions[i] & positions[j], EMPTY)

        self.first = a @ S @ a
        self.same("alignment", a @ step[k] @ a, self.first)
        self.letter = []
        heads = []
        for code in self.codes:
            matches = a
            for i, j in zip(code, code[1:]):
                matches = matches & dom((step[i] @ S) & step[j])
            self.letter.append(matches)
            heads.append(matches @ step[code[0]])
        self.subset("allowed letter", a, union(self.letter))
        head = union(heads)
        self.second = head @ power(S, m) @ ~head

    def translate(self, f):
        """Emit the guard conjoined with a source sentence in tuple syntax.

        The constructors are eq, first, second, letter, not, and, exists.
        Source variables are the strings x, y, z. Letter indices start at 0.
        """
        names = ("x", "y", "z")

        def atom(term, i, j):
            return re.sub(r"\(([xyz]) < ([xyz])\)", r"S(\1,\2)", emit(term, i, j))

        def test(term, i):
            j = next(j for j in names if j != i)
            return f"(exists {j} {atom(term, i, j)})"

        def go(node, bound):
            op, *args = node
            if op == "not":
                p, = args
                return f"(not {go(p, bound)})"
            if op == "and":
                p, r = args
                return f"({go(p, bound)} and {go(r, bound)})"
            if op == "exists":
                i, p = args
                if i not in names:
                    raise ValueError("unknown name")
                return f"(exists {i} ({test(self.starts, i)} and {go(p, bound | {i})}))"
            if op == "letter":
                c, i = args
                if i not in bound or not 0 <= c < len(self.codes):
                    raise ValueError("bad letter atom")
                return test(self.letter[c], i)
            i, j = args
            if i not in bound or j not in bound:
                raise ValueError("unbound endpoint")
            if op == "eq":
                return f"({i} = {j})"
            rel = {"first": self.first, "second": self.second}[op]
            return f"(not ({i} = {i}))" if i == j else atom(rel, i, j)

        return f"({self.text()} and {go(f, set())})"
