"""Hour-one supervisor checks. Exact local identities and conditional frequencies."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, log, log1p


def local_identities():
    # Evaluate the constant, linear, and quadratic parts by unisolvent probes.
    probes = ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (1, 1))
    count = 0
    for a, b, c, d, top, bottom, l, r in product(range(3), repeat=8):
        flow = ((F(a, 3), F(b, 3)), (F(c, 3), F(d, 3)))
        added = (F(top, 5), F(bottom, 5))
        lost = (F(l, 7), F(r, 7))
        m = [sum(row) + delta for row, delta in zip(flow, added)]
        prev = [sum(col) + delta for col, delta in zip(zip(*flow), lost)]
        for x in probes:
            y = [sum(w*v for w, v in zip(row, x))/mass if mass else F(0)
                 for row, mass in zip(flow, m)]
            lhs = sum(lost[j]*(1-x[j])**2 + added[j]*y[j]**2 for j in range(2))
            lhs += sum(flow[i][j]*(x[j]-y[i])**2 for i, j in product(range(2), repeat=2))
            rhs = sum(added)
            rhs += sum(prev[j]*(1-x[j])**2 - m[j]*(1-y[j])**2 for j in range(2))
            assert lhs == rhs
            count += 1
    return count


def symmetry(h, singles, r):
    # One original double, all other occupied cells singles. Names of empty
    # cells cannot affect the conditional distribution. Keep the full multiset.
    table = defaultdict(Counter)
    collisions = 0
    cells = range(singles + 1)
    for old in cells:
        for pair in combinations(range(h), 2):
            for sites in product(range(h), repeat=singles):
                marks = [(old, p) for p in pair]
                marks.extend(zip((i for i in cells if i != old), sites))
                for choices in combinations(marks, r):
                    for extra in product(range(h), repeat=r):
                        promoted = tuple(sorted(i for (i, p), q in zip(choices, extra)
                                                if i != old and p != q))
                        collisions += any(i != old and p == q for (i, p), q in zip(choices, extra))
                        augmented = marks + [(i, q) for (i, _), q in zip(choices, extra)]
                        full = tuple(tuple(sorted(p for j, p in augmented if i == j)) for i in cells)
                        table[full, len(promoted)][promoted] += 1
    ambiguous = 0
    for (full, u), counts in table.items():
        candidates = sum(len(x) == len(set(x)) == 2 for x in full)
        assert len(counts) == comb(candidates, u)
        assert len(set(counts.values())) == 1
        ambiguous += len(counts) > 1
    assert ambiguous and collisions
    return len(table), ambiguous, collisions


def scale_bounds():
    # Scalar inequalities only. No masks, data or reconstruction routine.
    count = 0
    for m, z in product([1, 2, 3, 10, 50, 1000, 10**6, 10**15],
                        [1e-6, .02, .5, .99, 1., 1.99, 2., 3., 5., 10., 40.]):
        ell = min(log1p(m), z)
        theta = 1 - exp(-z)
        s = max(1, int(ell))
        assert s <= m and theta**s >= theta/2
        assert (1 + m/(exp(z)-1)) * log(64*s) <= 16*m/ell
        assert (1 + 2/theta)*(m/s + 1) <= 16*m/ell
        count += 1
    return count


if __name__ == "__main__":
    print("flow identities", local_identities())
    for h, singles in [(2, 4), (3, 3)]:
        for r in (1, 2, 3):
            print("sites, singles, additions", h, singles, r,
                  "conditioning classes, ambiguous classes, draws with collisions",
                  *symmetry(h, singles, r))
    print("scale cases", scale_bounds())
