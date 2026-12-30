"""Exact tests for the slice, change-of-measure and joint averaging bounds."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import gcd, prod
from random import Random


def extend(basis, row):
    """Integer elimination. Return a new pivot or None. Do not mutate basis."""
    for i, b in sorted(basis.items()):
        if row[i]:
            row = tuple(x*b[i] - y*row[i] for x, y in zip(row, b))
            g = gcd(*row)
            if g > 1:
                row = tuple(x//g for x in row)
    return next(((i, row) for i, v in enumerate(row) if v), None)


def add(basis, row):
    entry = extend(basis, row)
    if entry:
        i, b = entry
        basis[i] = b
        return True
    return False


def outer(x, y):
    return tuple(a*b for a in x for b in y)


def profile(d):
    m = len(d)
    h = sum(2**(i+v) for i, v in enumerate(d))
    assert h**m <= (2**m - 1)**m * 2**sum(d)
    return h


def spans():
    rng = Random(908)
    count = exact = diagrams = 0
    for m in range(1, 9):
        for d in combinations_with_replacement(range(m+1), m):
            profile(d[::-1])
            diagrams += 1
    for m in (2, 3, 4):
        words = list(product(range(2), repeat=m))
        unit = [w for w in words if sum(w) == 1]
        for j in range(42):
            space = {}
            if j <= m:  # Any j complete rows, including the two extremes
                for x, y in product(unit[:j], unit):
                    add(space, outer(x, y))
            else:
                for _ in range(rng.randrange(1, m*m+1)):
                    u, v = rng.choices(words, k=2)
                    w = outer(u, v)
                    if rng.randrange(3) == 0:
                        other = outer(*rng.choices(words, k=2))
                        w = tuple(a-2*b for a, b in zip(w, other))
                    add(space, w)
            slices, total = [], 0
            for x in words:
                enlarged = space.copy()
                for y in unit:
                    add(enlarged, outer(x, y))
                dim = m + len(space) - len(enlarged)
                hits = sum(extend(space, outer(x, y)) is None for y in words)
                assert hits <= 2**dim
                total += hits
                slices.append((dim, x))
            left, d = {}, []
            for dim, x in sorted(slices, reverse=True):
                if add(left, x):
                    d.append(dim)
                else:
                    assert len(left) or not any(x)
            assert len(d) == m and sum(d) <= len(space)
            assert total <= 2**m + profile(d)
            eq = (total - 2**m)**m == (2**m - 1)**m * 2**len(space)
            if j <= m:
                assert eq
            exact += eq
            count += 1
    return diagrams, count, exact


def expansion():
    # Every family of three supports on a 2 x 2 product space. Unequal
    # independent marginals give infrequent, certain and absent slots.
    masks = range(8)
    ids = range(3)
    mass = (1, 3, 7, 21)
    n = sum(mass)
    points = list(product(range(2), repeat=2))
    count = 0
    for required in product(masks, repeat=4):
        c = []
        for i in ids:
            supp = [w for w, s in enumerate(required) if (s >> i) & 1]
            c.append(Q(sum(mass[w] for w in supp), n))
            proj = [{points[w][b] for w in supp} for b in (0, 1)]
            a, b = [Q(sum(mass[w] for w in range(4) if points[w][b] in proj[b]), n)
                    for b in (0, 1)]
            assert 4*c[i] <= 4*a*b <= (a+b)**2
        # Any positive tuning parameter works in the measure identity.
        q = [min(Q(1), 4*x) for x in c]
        ref = [prod(q[i] if (r >> i) & 1 else 1-q[i] for i in ids) for r in masks]
        assert sum(ref) == 1
        use = [Q(0)]*3
        for w, s in enumerate(required):
            forced = prod(q[i] for i in ids if (s >> i) & 1)
            assert forced > 0
            norm = 0
            for r in masks:
                covers = (s & r) == s
                prob = prod(q[i] if (r >> i) & 1 else 1-q[i]
                            for i in ids if not ((s >> i) & 1)) if covers else 0
                assert prob * forced == ref[r] * covers
                norm += prob
                for i in ids:
                    if (r >> i) & 1:
                        use[i] += mass[w]*prob
            assert norm == 1
        assert all(use[i] == n*(c[i]+(1-c[i])*q[i]) for i in ids)
        count += 1
    return count

def joint():
    tests = 0
    for p in (1, 2, 3):
        for counts in product(range(5), repeat=p):
            # Same local draw for two rows with opposite thresholds and a
            # duplicate of the first row. Their survivals can be correlated.
            # Two additional rows partition the first draw. This forces a
            # nonzero reserve and nonzero charge even on the worst test.
            half = (2,) + (0,)*(p-1)
            rows = [counts, tuple(4-v for v in counts), counts, half, half]
            h = [Q(sum(c), 4) for c in rows]
            live = [[i for i, c in enumerate(rows)
                     if all((3-x if i == 4 else x) >= t for x, t in zip(draw, c))]
                    for draw in product(range(4), repeat=p)]
            a = min(map(len, live))
            B = min(sum(h[i] for i in L) for L in live)
            assert a >= 1 and B >= Q(1, 2)
            for w in (Q(0), Q(1, 2), Q(1)):
                avg = Q(sum(sum(w+h[i] for i in L) for L in live), len(live))
                assert avg == sum((w+h[i])*prod(1-Q(t, 4) for t in c)
                                  for i, c in enumerate(rows))
                assert w*a + B <= avg <= len(rows)*((p+w)/(p+1))**(p+1)
                tests += 1
    for p in (1, 2, 7, 128, 1024):
        for w in (Q(0), Q(1, 2), Q(1)):
            hit = (1-w)/(p+1)
            assert (w+p*hit)*(1-hit)**p == ((p+w)/(p+1))**(p+1)
    return tests


if __name__ == "__main__":
    print("profiles, subspaces, equalities", *spans())
    print("support families", expansion())
    print("joint averages", joint())
