"""Finite tests for the approximation and the two ways of evaluating a term."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def projection(values, degree):
    """Orthogonal projection via subset averages and inclusion-exclusion."""
    n = len(next(iter(values)))
    out = dict.fromkeys(values, 0)
    for j in range(degree + 1):
        factor = sum((-1)**(r-j)*comb(n-j, r-j) for r in range(j, degree+1))
        for mask in combinations(range(n), j):
            cells = defaultdict(list)
            for x in values:
                cells[tuple(x[i] for i in mask)].append(x)
            for xs in cells.values():
                avg = F(sum(values[x] for x in xs), len(xs))
                for x in xs:
                    out[x] += factor*avg
    return out


def energy(values):
    rem = F(sum(a*a for a in values.values()), len(values))
    levels = []
    for i in range(len(next(iter(values)))+1):
        p = projection(values, i)
        err = sum((values[x] - p[x])**2 for x in values)/len(values)
        levels.append(rem-err)
        rem = err
    assert rem == 0 and min(levels) >= 0
    return levels


def pair_energy():
    # Two binary and one ternary symbol. Repetitions in a pair are essential.
    orders = (2, 2, 3)
    words = list(product(*map(range, orders)))
    bits = list(product(range(2), repeat=3))
    f = {x: int((x[0] or x[2] == 2) and (x[1] or x[2] != 1)) for x in words}
    full = energy(f)
    assert full[3] > 0
    total = [0]*4
    for a, b in product(words, repeat=2):
        g = {z: f[tuple((a, b)[v][i] for i, v in enumerate(z))] for z in bits}
        total = [u+v for u, v in zip(total, energy(g))]
    for j, v in enumerate(total):
        assert v/len(words)**2 == sum(full[i]*F(comb(i, j), 2**i) for i in range(j, 4))
    return len(words)**2, full


def sandwich():
    rng = Random(124)
    orders = (3, 2, 2, 2)
    words = list(product(*map(range, orders)))
    cases = strict = 0
    for _ in range(24):
        flags = []
        for _ in range(6):
            i, j = rng.sample(range(4), 2)
            table = {(s, t): rng.randrange(2) for s in range(orders[i]) for t in range(orders[j])}
            flags.append({x: table[x[i], x[j]] for x in words})
        for degree in range(5):
            d = dict.fromkeys(words, 0)
            g = dict.fromkeys(words, 0)
            l2 = 0
            gap = 0
            for a in flags:
                p = projection(d, degree)
                for x in words:
                    l2 += (p[x]-d[x])**2
                    g[x] += a[x]*(1-p[x])
                    d[x] |= a[x]
            for x in words:
                u = (1-g[x])**2
                v = (1-sum(a[x] for a in flags))*u
                assert v <= 1-d[x] <= u
                gap += u-v
                cases += 1
                strict += int(v < u)
            assert gap <= len(flags)**2*l2
    return cases, strict


def encode(x, rows):
    return tuple(sum(a*b for a, b in zip(x, row)) % 2 for row in rows)


def orientations():
    # Even size. The binary matrix with zero diagonal and ones elsewhere
    # is its own inverse. At fixed weight such rows would just reveal bits.
    n = 10
    plain = [tuple(int(i != j) for j in range(n)) for i in range(n)]
    for x in product(range(2), repeat=n):
        assert encode(encode(x, plain), plain) == x
    # Use a different matrix to exercise the phase bound on live pairs.
    rng = Random(18)
    rows = [tuple(rng.randrange(2) for _ in range(n)) for _ in range(8)]
    def inputs(v, z):
        for b in product(range(2), repeat=4):
            yield b, tuple(t for a in b for t in (a, 1-a)) + (v, z)
    tested = killed = 0
    for v, z in ((1, 0), (0, 1)):
        worlds = [(b, encode(x, rows)) for b, x in inputs(v, z)]
        for j in range(1, 4):
            for js in combinations(range(len(rows)), j):
                phase = encode([int(i in js) for i in range(len(rows))], zip(*rows))
                live = {i for i in range(4) if phase[2*i] != phase[2*i+1]}
                for a in range(3):
                    for flips in combinations(range(4), a):
                        s = sum((-1)**(sum(y[i] for i in js)+sum(b[i] for i in flips))
                                for b, y in worlds)
                        assert abs(s) == (16 if set(flips) == live else 0)
                        tested += 1
                        if live.difference(flips):
                            assert s == 0
                            killed += 1
    return tested, killed


if __name__ == "__main__":
    print("binary choices and original energies", pair_energy())
    print("envelopes and positive gaps", sandwich())
    print("characters and forced cancellations", orientations())
