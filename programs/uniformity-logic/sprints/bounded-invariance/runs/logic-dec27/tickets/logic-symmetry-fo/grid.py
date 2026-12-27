"""Three-name first-order sentence generator. No guessed predicates.

Terms are binary. A unary test is stored on the diagonal. A rule requires
a term to be empty or nonempty. The final text expands every shared term.
"""

from dataclasses import dataclass
from functools import cache, reduce
from operator import or_


@dataclass(frozen=True, eq=False)
class Term:
    op: str
    args: tuple = ()

    def __matmul__(self, other):
        return Term("comp", (self, other))

    def __invert__(self):
        return Term("rev", (self,))

    def __and__(self, other):
        return Term("inter", (self, other))

    def __or__(self, other):
        return Term("union", (self, other))

    def __sub__(self, other):
        return Term("diff", (self, other))


I, ALL, E, LT = map(Term, ("diag", "all", "edge", "lt"))
EMPTY = I - I


def union(terms):
    return reduce(or_, terms, EMPTY)


def dom(p):
    return I & (p @ ALL)


def ran(p):
    return dom(~p)


def some_from(p, test):
    return dom(p @ test)


def emit(term, i, j):
    """Translate as in Form.lean, with distinct endpoint registers."""
    op, args = term.op, term.args
    if op == "edge":
        return f"E({i},{j})"
    if op == "lt":
        return f"({i} < {j})"
    if op == "diag":
        return f"({i} = {j})"
    if op == "all":
        return f"({i} = {i})"
    if op == "rev":
        return emit(args[0], j, i)
    a, b = args
    if op == "comp":
        k, = set("xyz") - {i, j}
        return f"(exists {k} ({emit(a, i, k)} and {emit(b, k, j)}))"
    join = {"union": "or", "inter": "and", "diff": "and not"}[op]
    return f"({emit(a, i, j)} {join} {emit(b, i, j)})"


class Sentence:
    def __init__(self):
        self.rules = []

    def require(self, why, a):
        self.rules.append((why, True, a))

    def subset(self, why, a, b):
        self.rules.append((why, False, a - b))

    def same(self, why, a, b):
        self.subset(why, a, b)
        self.subset(why, b, a)

    def unique(self, why, a):
        self.require(why, a)
        self.subset(why, a @ ALL @ a, I)

    def text(self):
        out = []
        for _, positive, term in self.rules:
            clause = f"(exists x (exists y {emit(term, 'x', 'y')}))"
            out.append(clause if positive else "not " + clause)
        return "(" + " and\n".join(out) + ")"

    def violations(self, count, edges, order=None):
        """Evaluate the terms on ONE supplied model in its auxiliary order.

        Relations are tuples of row bitsets. This tests finite witnesses,
        without searching for models or orders. By default the ranks are
        in numerical order. Supply a comparison relation to test guards.
        """
        diag = tuple(1 << i for i in range(count))
        full = (1 << count) - 1

        def rows(pairs):
            data = [0] * count
            for i, j in pairs:
                if not (0 <= i < count and 0 <= j < count):
                    raise ValueError("pair outside the carrier")
                data[i] |= 1 << j
            return tuple(data)

        primitive = {
            "diag": diag, "all": (full,) * count, "edge": rows(edges),
            "lt": (rows(order) if order is not None else
                   tuple(full ^ ((1 << (i + 1)) - 1) for i in range(count))),
        }

        def column_numbers(mask):
            while mask:
                bit = mask & -mask
                yield bit.bit_length() - 1
                mask -= bit

        @cache
        def value(term):
            op, args = term.op, term.args
            if not args:
                return primitive[op]
            left = value(args[0])
            if op == "rev":
                result = [0] * count
                for i, row in enumerate(left):
                    for j in column_numbers(row):
                        result[j] |= 1 << i
                return tuple(result)
            right = value(args[1])
            if op == "comp":
                if args[1] is ALL:
                    return tuple(full if r else 0 for r in left)
                return tuple(reduce(or_, (right[j] for j in column_numbers(row)), 0)
                             for row in left)
            if op == "inter":
                return tuple(a & b for a, b in zip(left, right))
            if op == "union":
                return tuple(a | b for a, b in zip(left, right))
            assert op == "diff"
            return tuple(a & ~b for a, b in zip(left, right))

        try:
            return {why for why, positive, term in self.rules
                    if any(value(term)) != positive}
        finally:
            value.cache_clear()


class Grid(Sentence):
    """Use bits 0..3 for left, right, top, bottom. All remaining bits are free."""

    def __init__(self, bits):
        super().__init__()
        if bits < 4:
            raise ValueError("need four boundary bits")
        self.width = k = 3 * bits + 3
        # Redundant on the order-invariance domain, useful on raw structures.
        self.subset("irreflexive", LT & I, EMPTY)
        self.subset("comparable", ALL, I | LT | ~LT)
        self.subset("transitive", LT @ LT, LT)
        succ = LT - (LT @ LT)
        shift = [I]
        for _ in range(k):
            shift.append(shift[-1] @ succ)
        self.cells = a = dom(E & succ)
        self.subset("out-degree", ~E @ E, I)
        self.subset("in-degree", E @ ~E, I)
        self.subset("complete", a, dom(shift[k-1]))
        self.subset("cover", I, ran(a @ union(shift[:k])))
        self.subset("disjoint", a @ union(shift[1:k]) @ a, EMPTY)

        def link(group, i, j):
            self.subset("block edges", ~shift[i] @ group @ shift[j], E)

        self.bit = [a & dom((shift[p] @ E) & shift[p+2]) for p in range(3, k, 3)]
        ends = [(a, 1)]
        for j in reversed(range(bits)):
            p = 3 * (j + 1)
            cases = [(a - self.bit[j], (p+2, p+1, p)),
                     (self.bit[j], (p, p+2, p+1))]
            for flag, (start, mid, last) in cases:
                for previous, offset in ends:
                    link(previous & flag, offset, start)
                link(flag, start, mid)
                link(flag, mid, last)
            ends = [(flag, seq[-1]) for flag, seq in cases]
        for group, offset in ends:
            link(group, offset, 2)
        self.subset("tail", ran(a @ shift[2]) @ E, E @ a)

        left, right, top, bottom = self.bit[:4]
        n = a @ shift[2] @ E @ a
        self.horizontal = h = (a - right) @ n
        self.vertical = v = (a - bottom) @ shift[k] @ a
        wrap = right @ n
        self.same("H domain", dom(h), a - right)
        self.same("H range", ran(h), a - left)
        self.same("V domain", dom(v), a - bottom)
        self.same("V range", ran(v), a - top)
        self.same("wrap domain", dom(wrap), right - bottom)
        self.same("wrap range", ran(wrap), left - top)
        self.subset("increasing", h, LT)
        self.unique("northwest", left & top)
        for flag in (top, bottom):
            self.same("row boundary", flag @ h, h @ flag)
        for flag in (left, right):
            self.same("column boundary", flag @ v, v @ flag)
        self.same("rectangle", h @ v, v @ h)
        self.same("wrap", wrap @ v, v @ wrap)
