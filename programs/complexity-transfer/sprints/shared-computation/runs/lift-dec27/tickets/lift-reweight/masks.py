"""Exact small checks for transport.md. No numerical optimization."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

from finite import ch


def tensor():
    # One-step toy q has squared norm 17/9 or 1/9, of uniform mean one.
    # The explicit list has four sign vectors on each pair of coordinates.
    words = range(16)
    labels = range(4)
    bits = range(2)
    ones = (F(1),)

    def q(s, x, i):
        return F(2+2*ch(s, 1 << (i % 2))*ch(x, 1 << i), 3), F(1, 3)

    def block(x, sites, off, dual):
        v = []
        for s in labels:
            z = [prod(q(s, x, i)[a] for a, i in zip(choice, sites))
                 for choice in product(bits, repeat=len(sites))]
            if dual:
                # A winning list index is chosen using the whole row.
                c = F(2) / sum(t*t for t in z) if s == (x >> off) & 3 else 0
            else:
                c = F(1, 2)
            v.extend(c*t for t in z)
        return v

    def pair(x, state, dual=False):
        def half(which, off):
            if which is None:
                return ones
            return block(x, which, off, dual)
        return [a*b for a in half(state[0], 0) for b in half(state[1], 2)]

    def dot(a, b):
        assert len(a) == len(b)
        return sum(v*w for v, w in zip(a, b))

    def transform(a):
        return [[sum(z*ch(x, s) for x, z in enumerate(column))/16
                 for column in zip(*a)] for s in words]

    # The encodings on the two halves may have an empty prefix or be absent.
    chain = [(None, None), ((), None), ((0,), None), ((0, 1), None),
             ((0, 1), ()), ((0, 1), (2,)), ((0, 1), (2, 3)),
             ((0,), (2, 3)), ((), (2, 3)), (None, (2, 3))]
    paths = []
    for state in chain:
        values = [pair(x, state) for x in words]
        dual = [pair(x, state, True) for x in words]
        assert all(dot(a, b) == 1 for a, b in zip(values, dual))
        coeff = transform(values)
        assert sum(dot(a, a) for a in coeff) == 1
        # Contribution at this word to the multiplier functional.
        paths.append([[ch(x, s)*dot(dual[x], coeff[s]) for s in words] for x in words])

    edges = 0
    for before, after in zip(paths, paths[1:]):
        for old, new in zip(before, after):
            # Across one append, probabilities at S and S+i have conserved
            # sum. The test permits negative contributions.
            if old == new:
                continue
            hit = [i for i in (1, 2, 4, 8)
                   if all(old[s]+old[s ^ i] == new[s]+new[s ^ i] for s in words)]
            assert len(hit) == 1
            i = hit[0]
            edges += 1
            for j in words:
                w = [(7*s + 3*j + (s & j)) % 13 - 5 for s in words]
                assert dot(new, w)-dot(old, w) == sum(
                    (w[s]-w[s | i])*(new[s]-old[s]) for s in words if not i & s)
    print(len(paths), "tensor stages,", edges, "nonconstant row steps,",
          16*edges, "multiplier changes")


def rejected():
    n = 6
    masks = [1 << i for i in range(n)]
    full = (1 << n)-1
    masses = {0: F(3, 7), 3: F(2, 7), 12: F(1, 7), 48: F(1, 7)}
    rows = list(masses)
    columns = [(j, y) for j in masks for y in range(full+1) if not y & j]
    total = len(columns)
    small = min(masses.values())
    proj = {j: {x & ~j for x in rows} for j in masks}
    for j in masks:
        differences = [(x ^ x2) & ~j for x, x2 in combinations(rows, 2)]
        assert 0 not in differences and len(set(differences)) == len(differences)

    def check(w):
        live = {j: [s for s in range(full+1) if not s & j] for j in masks}
        avg = {j: F(sum(w(j, s) for s in live[j]), len(live[j])) for j in masks}
        rejected_col = [(j, y) for j, y in columns if y not in proj[j]]

        def value(x, j, y):
            return sum(w(j, s)*ch(x ^ y, s) for s in live[j])
        table = {(x, j, y): value(x, j, y)
                 for x in rows for j, y in columns}
        signed = sum(masses[x]*table[x, j, y] for x in rows
                     for j, y in rejected_col)/total
        assert all(table[x, j, y] == sum((w(j, s)-avg[j])*ch(x ^ y, s)
                                          for s in live[j])
                   for x in rows for j, y in rejected_col)

        d2 = F(0)
        energy = F(0)
        for i in masks:
            for j in masks:
                if j != i:
                    energy += F(sum((w(j, s)-w(j, s | i))**2
                                    for s in live[j] if not s & i), n)
            for a in (-1, 1):
                pos = [x for x in rows if ch(x, i) == a]
                neg = [(j, y) for j, y in rejected_col if i != j and ch(y, i) == -a]
                for k in range(1, 1 + len(pos)):
                    for u in combinations(pos, k):
                        mass = sum(masses[x] for x in u)
                        z = [sum(masses[x]*table[x, j, y] for x in u)
                             for j, y in neg]
                        # Maximize over every column subset by sorting for
                        # each sign at each cardinality.
                        for sign in (-1, 1):
                            seen = F(0)
                            for t, v in enumerate(sorted(z, reverse=sign > 0), 1):
                                seen += v
                                d2 = max(d2, seen*seen/(total*t*mass))
        center = sum(sum((w(j, s)-avg[j])**2 for s in live[j]) for j in masks)/n
        assert center*2 <= energy
        assert signed*signed <= d2*n*len(rows)
        harmonic = sum(F(1, t) for t in range(1, total+1))
        assert energy <= 12*n*harmonic*d2/small
        print("signed rejection", signed, "optimal rectangle D^2", d2,
              "full edge sum", energy)

    check(lambda j, s: int(s.bit_count() <= 2))
    check(lambda j, s: (3*s+5*j+7*s*j) % 17-9)
    special = lambda j, s: int(j == 2 and s & 1 != 0)
    check(special)
    # All three live squared changes vanish, yet at J={2} the endpoint
    # values differ. Bits are encoded here by integer powers of two.
    for s, t in zip((0, 2, 3), (2, 3, 1)):
        assert all(special(j, s) == special(j, t) for j in masks if not j & (s | t))
    assert special(2, 0) != special(2, 1)
    print(total, "columns and three-edge failure of the extension condition")


if __name__ == "__main__":
    tensor()
    rejected()
