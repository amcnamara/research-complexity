"""Exact small tests of the conditional matching moments and grouped labels."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod

ZERO, ONE = -2, -1


def fall(value, k):
    return prod(value - i for i in range(k))


class Counts:
    """Blocks I and II. Index -1 means constant one and -2 means constant zero."""

    def __init__(self, n, m):
        self.n, self.m = n, m
        self.forms = []
        self.edges = {}
        self.flags = {}
        self.gates = []
        self.sites = []
        self.columns = []
        self.layers = [[ONE] * (n + 1)]
        for i in range(1, m):
            layer = []
            for _ in range(2 * n):
                f = self.bit()
                self.flags[f] = i
                layer.append(f)
            self.layers.append(layer)
        self.layers.append([ONE] * n)
        for i in range(m):
            self.graph(i, [ONE] * n + self.layers[i], self.layers[i + 1] * 2)
        self.graph(m, [ONE] * (n + 1), [None] * n)
        assert (
            len(self.forms)
            == 3 * len(self.edges) - len(self.sites) + 2 * n * (m - 1) + n
        )
        assert len(self.gates) == 2 * len(self.edges)

    def bit(self, form=None):
        i = len(self.forms)
        self.forms.append((i,) if form is None else tuple(form))
        return i

    def graph(self, i, rows, cols):
        matrix = []
        for a, r in enumerate(rows):
            row = []
            for b, c in enumerate(cols):
                e = self.bit()
                self.edges[e] = i, a, b, r, c
                row.append(e)
            matrix.append(row)
        for side, (sites, lines) in enumerate(
            ((rows, matrix), (cols, zip(*matrix, strict=True)))
        ):
            for active, es in zip(sites, lines, strict=True):
                if active is None:
                    active = self.bit(es)
                    self.columns.append(active)
                u = ZERO
                for a, e in enumerate(es):
                    v = active if a == len(es) - 1 else self.bit(es[: a + 1])
                    self.gates.append((i, side, (u, e, v)))
                    u = v
                self.sites.append((i, side, active, es))


def test(n, m):
    sys = Counts(n, m)
    target = [n + Q(1, 2**i) for i in range(m)] + [Q(n)]
    delta = Q(1, 2 ** (m - 1))

    @cache
    def base(support):
        rows = set()
        cols = set()
        forced = set()
        count = Counter()
        for e in support:
            if e in sys.flags:
                forced.add(e)
                continue
            i, a, b, f, g = sys.edges[e]
            if (i, a) in rows or (i, b) in cols:
                return Q(0)
            rows.add((i, a))
            cols.add((i, b))
            count[i] += 1
            for flag in (f, g):
                if flag is not None and flag != ONE:
                    forced.add(flag)
        # Repeated occurrences of one flag in distinct graphs or opposite
        # copies charge only one factor in the joint inclusion probability.
        sizes = Counter(sys.flags[f] for f in forced)
        value = Q(1)
        for i, h in sizes.items():
            value *= fall(target[i], h) / fall(2 * n, h)
        for i, h in count.items():
            value /= fall(n + target[i] if i < m else n, h)
        assert 0 <= value <= 1
        return value

    @cache
    def moment(support):
        if ZERO in support:
            return Q(0)
        terms = [sys.forms[j] for j in support if j != ONE]
        return sum((base(frozenset(sub)) for sub in product(*terms)), Q(0))

    # Compare a full grouped truth table to the simpler linear residual
    # after multiplying both by several logical monomials.
    patterns = Counter()
    for u, e, v in product((0, 1), repeat=3):
        if v - u - e:
            present = {i for i, b in enumerate((u, e, v)) if b}
            absent = sorted({0, 1, 2} - present)
            for s in product((0, 1), repeat=len(absent)):
                extra = {i for b, i in zip(s, absent, strict=True) if b}
                patterns[tuple(sorted(present | extra))] += (-1) ** len(extra)
    checks = 0
    raw = Q(0)
    errors = 0
    for i, side, gate in sys.gates:
        u, e, v = gate
        tests = [(), (next(iter(sys.flags)),), (e,), (u,), (v,)]
        for j, t in enumerate(tests):

            def at(*args):
                return moment(frozenset(t + args))

            value = sum(
                c * at(*(gate[b] for b in key)) for key, c in patterns.items() if c
            )
            linear = at(v) - at(u) - at(e)
            assert value == linear
            assert abs(value) <= delta
            if i != m - 1 or side:
                assert not value
            if j == 0 and i < m:
                raw += (-1) ** side * 2**i * value
                errors += bool(value)
            checks += 1
    assert raw == 1
    assert errors == 3 * n

    # Test a covered center, a collision, two copies of a single flag,
    # an edge and the same flag in the next graph, and a free column.
    first = sys.sites[0][3]
    shared = sys.layers[1][0]
    paired = sys.sites[1][3][2 * n]
    next_edge = next(
        e for e, (i, _, _, u, _) in sys.edges.items() if i == 1 and u == shared
    )
    # This pair forces one flag twice. Replacing it by two independent
    # flags would already change the product on this monomial.
    prob = target[1] / (2 * n)
    forced = base(frozenset([first[0], paired])) * fall(n + target[0], 2)
    assert forced == prob and forced != prob**2
    assert base(frozenset([first[0], paired, next_edge])) > 0
    probes = [
        (first[0], first[1]),
        (first[0], paired),
        (first[0], next_edge),
        (shared, next_edge),
        (sys.columns[0],),
    ]
    for i, side, f, es in sys.sites:
        for t in probes:
            val = moment(frozenset(t + (f,))) - sum(
                moment(frozenset(t + (e,))) for e in es
            )
            assert abs(val) <= delta
            if i != m - 1 or side:
                assert not val
            checks += 1
    return len(sys.forms), len(sys.gates), checks, errors, raw


if __name__ == "__main__":
    for stages in [2, 3, 5]:
        print(
            stages,
            "stages, bits/gates/checks/nonzero residuals/weighted sum",
            test(4, stages),
        )
