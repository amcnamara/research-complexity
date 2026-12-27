"""FO3 terms for a perfect matching and one undirected spanning cycle.

Use the pinned three-name term operations and printer. The internal second
atom slot is printed as S and is supplied only undirected cycle edges.
No traversal rank, orientation, marker or letter enters as a predicate.
"""

from itertools import islice, permutations
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "logic-symmetry-next"))
from direct import E, EMPTY, I, S, NextSentence, Sentence, dom, power, ran, union


def codes(q):
    if q < 1:
        raise ValueError("empty alphabet")
    r = 2
    while factorial(r) - factorial(r-1) < q:
        r += 1
    return tuple(islice((p for p in permutations(range(1, r+1)) if p[-1] != r), q))


def circle(order):
    """Unordered adjacency as a symmetric relation."""
    v = list(order)
    if len(v) < 3 or len(set(v)) != len(v):
        raise ValueError("expected a simple cycle")
    edges = set(zip(v, v[1:]+v[:1]))
    return edges | {(y, x) for x, y in edges}


def internal(word):
    return union(~a @ b for a, b in zip(word, word[1:]))


class Cycle(NextSentence):
    def __init__(self, q):
        super().__init__()
        self.codes = codes(q)
        self.m = m = len(self.codes[0])+1
        self.scale = 2*m+2
        self.same("symmetry", E, ~E)
        self.subset("loops", E & I, EMPTY)
        self.same("total", dom(E), I)
        self.subset("function", ~E @ E, I)
        self.orient(m)
        self.read(m)

    def orient(self, m):
        # Distance layers on the actual undirected cycle.
        layer, reach = [I], I
        for _ in range(m+1):
            more = I | (reach @ S)
            layer.append(more - reach)
            reach = more

        common = E & S
        u = [(dom(common) @ layer[j+1]) & (common @ layer[j+2])
             for j in range(m)]
        y = union(u) @ E
        first = u[0] @ E
        self.roots = x = dom(y & (first @ layer[m-1]))
        a = [x @ common, x] + [x @ p for p in u]
        b = [x @ (y & (first @ layer[j])) for j in range(m)]
        f = internal(a) | internal(b)
        self.arrows = v = f | ((I - dom(f)) @ S @ (I - ran(f)))
        self.same("orientation", S, v | ~v)
        self.subset("opposition", v & ~v, EMPTY)
        self.same("outgoing", dom(v), I)
        self.same("incoming", ran(v), I)
        self.subset("outdegree", ~v @ v, I)
        self.subset("indegree", v @ ~v, I)
        self.cut = h = ran(b[-1]) @ v @ ran(a[0])
        self.unique("one cut", dom(h))
        self.line = v - h

    def read(self, m):
        # The source guard is logic-synth-matching/matching.md at 911a1e1f
        # with the chosen code table and with the cut successor everywhere.
        k, t = m+2, self.line
        shift = [power(t, i) for i in range(k+1)]
        self.points = a = dom(t & E)
        self.require("marker", a)
        j = a @ shift[2] @ E
        b = ran(j)
        self.subset("first complete", a, dom(shift[k-1]))
        self.subset("second complete", b, dom(shift[m-1]))
        left = [ran(a @ shift[i]) for i in range(k)]
        right = [ran(b @ shift[i]) for i in range(m)]
        seen = EMPTY
        for p in left+right:
            self.subset("overlap", seen & p, EMPTY)
            seen = seen | p
        self.subset("cover", I, seen)
        z = union(right)
        self.subset("suffix", z @ t, t @ z)
        self.colour = []
        for code in self.codes:
            same_pair = j
            for i, dest in enumerate(code, 1):
                same_pair = same_pair & (shift[2+i] @ E @ ~shift[dest])
            self.colour.append(dom(same_pair))
        self.same("letter", a, union(self.colour))
        self.p = a @ shift[k] @ a
        self.q = j @ shift[m] @ ~j

    def failures(self, order, edges):
        """Evaluate the term DAG on one supplied graph and cycle."""
        if sorted(order) != list(range(len(order))):
            raise ValueError("cycle does not span the given carrier")
        return Sentence.violations(self, len(order), edges, circle(order))

    def streams(self, alphabet, initial, final):
        """Conjoin the event tests for a finite serialized automaton.

        Each colour supplies (side, symbol, old state, new state).
        Initial and final are sets of states. See result.md for the
        machine-to-automaton step, which this function takes as input.
        """
        if len(alphabet) != len(self.colour) or any(c[0] not in ("F", "R") for c in alphabet):
            raise ValueError("wrong annotated alphabet")
        a, p, q = self.points, self.p, self.q

        def select(test):
            return union(c for c, item in zip(self.colour, alphabet) if test(item))

        self.subset("initial", a - ran(p), select(lambda x: x[2] in initial))
        self.subset("final", a - dom(p), select(lambda x: x[3] in final))
        front = select(lambda x: x[0] == "F")
        rear = a - front
        self.subset("first front", a - ran(q), front)
        self.subset("last rear", a - dom(q), rear)
        for state in dict.fromkeys(x[3] for x in alphabet):
            self.subset("state", select(lambda x: x[3] == state) @ p,
                        p @ select(lambda x: x[2] == state))
        self.subset("alternate", rear @ q, q @ front)
        for symbol in dict.fromkeys(x[1] for x in alphabet if x[0] == "F"):
            self.subset("paired", select(lambda x: tuple(x[:2]) == ("F", symbol)) @ q,
                        q @ select(lambda x: tuple(x[:2]) == ("R", symbol)))
        self.subset("gap", q @ q, union(power(p, i) for i in range(1, 5)))
