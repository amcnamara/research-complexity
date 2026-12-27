"""Independent paired evaluation of the physical and truncated circuits in scope.md."""
from collections import Counter
from fractions import Fraction
from functools import cache
from dense import (n, m, size, full, stars, edges, ports, cuts, odd, bit, subsets,
                   indices, walsh, distribution, space)

rows = (1 << size) - 1


@cache
def support(x):
    return {a for a, c in enumerate(walsh((x >> i) & 1 for i in range(size))) if c}


class Check:
    """Keep real signals as bit planes on rows and columns, proxies on rows only."""

    def __init__(self):
        self.gates = 0
        self.kept = {0}
        self.errors = Counter()
        self.nonnegligible = []

    def gate(self, a, b, op, mode="exact"):
        self.gates += 1
        actual = op(a[0], b[0])
        proxy = {"exact": actual & rows, "zero": 0, "one": rows}[mode]
        target = support(proxy)
        self.kept |= target
        mask = proxy ^ op(a[1], b[1])
        if mask:
            self.errors[mode] += 1
            if target:
                self.nonnegligible.append((mask, target))
        return actual, proxy

    def fold(self, seq, op, mode="exact"):
        it = iter(seq)
        ans = next(it)
        for z in it:
            ans = self.gate(ans, z, op, mode)
        return ans

    def parity(self, seq):
        it = iter(seq)
        u = next(it)
        for w in it:
            u = tuple(self.fold((self.gate(u[j], w[s ^ j], int.__and__)
                                 for j in (0, 1)), int.__or__) for s in (0, 1))
        return u


def run(limit):
    law = distribution()
    basis, W, _ = space(law)
    assert 1 <= limit < len(basis)
    columns = [(d, r) for d in law for r in odd]
    OR, AND = int.__or__, int.__and__
    c = Check()
    Z = {}
    for w, a in ports:
        row = sum(1 << i for i in range(size) if i & stars[w] == a)
        col = sum(1 << j for j, (d, r) in enumerate(columns)
                  if bit(a & d) == (r >> w) & 1)
        Z[w, a] = (row | (col << size), row)
        c.kept |= support(row)
    X = [tuple(c.fold((Z[w, a] for w in uv for a in subsets(stars[w])
                       if (a >> e) & 1 == b), OR) for b in (0, 1))
         for e, uv in enumerate(edges)]
    tested = [c.parity(X[e] for e in indices(mask)) for mask in basis]
    F = c.fold((u[0] for u in tested), AND, "zero")
    J = tested[0][1]
    for j, u in enumerate(tested[1:], 2):
        J = c.gate(J, u[1], OR, "exact" if j <= limit else "one")
        assert len(support(J[0] & rows)) == 1 << j
    assert J[1] == rows and J[0] & rows == rows ^ (F[0] & rows)
    assert support(F[0] & rows) == W
    Y = [tuple(c.fold((Z[w, a] for a in subsets(star) if bit(a) == b), OR)
               for b in (0, 1)) for w, star in enumerate(stars)]
    G = c.parity(Y)[0]
    marks = {}
    I = {}
    for w, a in ports:
        r = next(r for r in odd if r not in marks.values() and (r >> w) & 1 == bit(a))
        marks[w, a] = r
        I[w, a] = c.fold((Y[i][(r >> i) & 1] for i in range(n)), AND, "zero")
    H = {}
    for e in range(m):
        for b in (0, 1):
            V = c.fold((I[w, a] for w, a in ports
                        if w in edges[e] and (a >> e) & 1 == b), OR, "zero")
            H[e, b] = c.fold((F, X[e][b], c.gate(G, V, OR, "zero")), AND, "zero")
    aggregate = []
    for w, star in enumerate(stars):
        parts = [c.fold([Z[w, a]] + [H[e, a >> e & 1] for e in indices(star)],
                        AND, "zero") for a in subsets(star)]
        aggregate.append(c.fold(parts, OR, "zero"))
    main = c.gate(G, J, AND, "one")
    T = c.gate(main, c.fold(aggregate, OR, "zero"), OR)
    assert T[0] & rows == T[1] == rows
    lost = (main[0] & rows) ^ rows
    assert lost == F[0] & rows and lost.bit_count()*len(W) == size
    for j, (d, r) in enumerate(columns):
        assert (T[0] >> (size+j)) & 1 == (d != full or r in marks.values())
    assert len(c.nonnegligible) == 1
    err, target = c.nonnegligible[0]
    assert target == {0} and err.bit_count() * 2**(limit+1) == size
    # Verify the projected demand energy (17) at this one nonzero error.
    # The Boolean discrepancy has fixed sign. All sums use denominator size.
    fh = walsh((err >> i) & 1 for i in range(size))
    assert sum(x*x for x in fh) == size * err.bit_count()
    for d in law:
        coset = {q & d for q in cuts}
        coeff = [fh[cuts[w] & d] for w in range(1 << (n-1))]
        vals = walsh(coeff)
        assert sum(x*x for x in vals) == len(odd) * sum(fh[a]**2 for a in coset)
        assert sum(x*x for x in vals) <= len(odd) * size * err.bit_count()
    print("prefix", limit, "gates", c.gates, "lost on deletion", lost.bit_count(),
          "kept frequencies", len(c.kept), "mismatches", dict(c.errors),
          "retained price", Fraction(err.bit_count(), size), "masks", len(law))


if __name__ == "__main__":
    run(1)
    run(2)
