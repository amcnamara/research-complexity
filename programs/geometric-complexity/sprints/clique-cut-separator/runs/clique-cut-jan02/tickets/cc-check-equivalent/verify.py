"""Exact finite stress tests for the independent rank review. Run with python3 -B."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb

BITS = 24
JOBS = 16 * 7 * BITS


def choose(x, i):
    # Polynomial extension in x even at the interpolation points x=0,...,4.
    if i < 0:
        return 0
    assert i <= 2
    return (1, x, x * (x - 1) // 2)[i]


def count(m, hits, marked):
    """Masks close to a reference, containing all marked labels."""
    a, b, c, d = marked
    assert a <= hits
    return sum(choose(hits - a, i) * choose(m - hits - b, j)
               * choose(m - hits - c, i - c) * choose(m + hits - d, j - d)
               for i in range(3) for j in range(3 - i))


def coefficients(f):
    # Interpolate 256*f at five points. Each denominator divides 24 before
    # contributions are combined. Assert the stronger integrality afterward.
    poly = [Fraction(0)] * 5
    for i in range(5):
        row = [Fraction(256 * f(i))]
        for j in range(5):
            if i != j:
                row = [(a - j * b) / (i - j)
                       for a, b in zip([0] + row, row + [0])]
        poly = [u + v for u, v in zip(poly, row)]
    assert all(x.denominator == 1 for x in poly)
    return tuple(map(int, poly))


def enumerate_masks():
    tested = 0
    for m in (4, 8):
        labels = set(range(3 * m))
        hitset = set(range(m))
        for hits in (1, 2):
            ref = set(range(hits)) | set(range(m, 2 * m - hits))
            groups = [ref & hitset, ref - hitset, hitset - ref, labels - (ref | hitset)]
            observed = Counter()
            for mask in combinations(sorted(labels), m):
                a = set(mask)
                if len(a & hitset) != hits or len(ref - a) > 2:
                    continue
                for l in range(3):
                    observed.update(combinations(mask, l))
            for l in range(3):
                for chosen in combinations(sorted(labels), l):
                    marked = tuple(len(g.intersection(chosen)) for g in groups)
                    assert observed[chosen] == count(m, hits, marked)
                    tested += 1
    return tested


def types(hits):
    marked = [s for s in product(range(3), repeat=4) if sum(s) <= 2 and s[0] <= hits]
    tables = {}
    for s in marked:
        poly = coefficients(lambda m: count(m, hits, s))
        for m in (8, 17, 1 << BITS, 1 << 53):
            assert sum(a * m**j for j, a in enumerate(poly)) == 256 * count(m, hits, s)
        tables[s] = poly
    return tables


def signed_encodings():
    tables = [types(i) for i in (1, 2)]
    q = [x + y for x, y in zip(*(t[(0, 0, 0, 0)] for t in tables))]
    q[0] += 2 * 256
    seen = set()
    for card in (1, 2):
        options = [[p for s, p in t.items() if sum(s) == card] for t in tables]
        for pa, pb, extra in product(*options, range(3)):
            listed = [x + y for x, y in zip(pa, pb)]
            listed[0] += 256 * extra
            if card == 1:  # a complementary membership edge
                listed = [x - y for x, y in zip(q, listed)]
            for anchor, change in product(range(2), (-1, 0, 1)):
                coeff = (-change, 0, *(x - anchor * y for x, y in zip(listed, q)))
                assert all(abs(a) < (1 << BITS) for a in coeff)
                seen.add((anchor, coeff))
    cases = 0
    for ell in (BITS, BITS + 1, 53, 127):
        m = 1 << ell
        top = m**7
        support = sum(((1 << BITS) - 1) << (i * ell) for i in range(7))
        assert support.bit_count() == BITS * 7
        for anchor, coeff in seen:
            p = anchor * top
            n = 0
            for j, a in enumerate(coeff):
                term = abs(a) << (j * ell)
                assert not ((p | n) & term)
                if a >= 0:
                    p |= term
                else:
                    n |= term
            assert p < 2 * top and n < top
            assert not ((p | n) & ~(support | top))
            assert p - n == anchor * top + sum(a * m**j for j, a in enumerate(coeff))
            cases += 1
    return len(seen), cases

def fields(m, b, t, w, values):
    tested = 0
    for u, h, j in product(values, range(b, t), (0, 1, 2, 2 * m, 2 * m + 1)):
        bit = 1 << h
        add_p, add_n = (j + j % 2) << t, (j % 2) << t
        for (p, n), (p2, n2), d in [
            ((u, 0), (u + bit, bit), False),
            ((bit, bit - u), (2 * bit, 2 * bit - u), True),
        ]:
            for x, y in ((p, n), (p2, n2)):
                assert x < 2 << t and y < 1 << t
                assert x & add_p == y & add_n == 0
                assert (x | add_p) - (y | add_n) == u + (j << t)
                assert max(x | add_p, y | add_n) < 1 << w
            assert n ^ n2 == bit and p ^ p2 == (3 if d else 1) * bit
            assert (p2 - p) == (n2 - n) == bit
            tested += 1
    return tested


def tails():
    # Exact coefficients against independent formal E,D symbols.
    tested = 0
    for t in (1, 2, 7, 32, 128):
        for mode in (0, 1, 2):
            p = [0 if mode == 0 else (-1)**i * (1 << (i * i)) for i in range(t+1)]
            q = [-v if mode == 1 else 2 * v for v in p]
            delta = [Fraction(0)] * (2 * t)
            values = [v for i in range(t) for v in (p[i] + q[i], p[i+1] + q[i] - p[i])]
            for i in reversed(range(t)):
                delta = [a/2 for a in delta]
                delta[2*i] += Fraction(1, 2)
                delta[2*i+1] -= Fraction(1, 2)
                opposite = [-a for a in delta]
                opposite[2*i] += 1
                top = Fraction(p[t], 1 << (t - i))
                for expansion, target in ((delta, p[i] - top), (opposite, q[i] + top)):
                    assert sum(map(abs, expansion)) <= 2
                    assert sum(a * v for a, v in zip(expansion, values)) == target
                    tested += 1
    return tested


def deadlines():
    accepted = 0
    collisions = 0
    for jobs, n in product((1, 2, 3), range(1, 5)):
        for due in combinations_with_replacement(range(1, 19), n):
            if sum(Fraction(jobs + 1, t) for t in due) >= 1:
                continue
            used = set()
            for t in due:
                free = [i for i in range(1, t) if i not in due and i not in used]
                assert len(free) >= jobs
                used.update(free[:jobs])
            assert len(used) == jobs * n and not used.intersection(due)
            accepted += 1
            collisions += len(set(due)) < n
    return accepted, collisions


if __name__ == "__main__":
    print("mask incidences", enumerate_masks())
    print("distinct signed types, sparse realizations", signed_encodings())
    e = BITS
    print("field checks", fields(4, 4, 9, 14, range(1, 16))
          + fields(1 << e, 3*e, 10*e, 12*e, (1, 2, (1 << (3*e)) - 1)))
    print("exact price expansions", tails())
    print("feasible schedules, including repeated deadlines", deadlines())
