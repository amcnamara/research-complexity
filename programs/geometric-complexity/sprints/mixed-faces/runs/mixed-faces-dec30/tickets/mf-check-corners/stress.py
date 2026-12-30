"""Exact adversarial checks. Run with assertions enabled."""
from fractions import Fraction as Q
from itertools import product


def cube(m):
    return list(product((0, 1), repeat=m))


def price(u, v, side, q, H):
    m = len(u)
    x = v if side else u
    loss = sum(a != b for a, b in zip(x, q))
    return m*loss + sum(H[a*m+b] * (u[a]*v[b] - (u[a]*q[b] if side else q[a]*v[b]))
                        for a, b in product(range(m), repeat=2))


def literals(values, m):
    """Extend the function on the entire free cube before breaking ties."""
    zero = (0,)*m
    base = values[zero]
    diff = [values[tuple(int(j == i) for j in range(m))]-base for i in range(m)]
    floor = base + sum(min(0, d) for d in diff)
    assert floor == min(values.values()) >= 0
    return [(max(-d, 0) + floor*(i == 0), max(d, 0) + floor*(i == 0))
            for i, d in enumerate(diff)]


def transfer(m):
    """Exhaustive local rows suffice, since columns have exactly one label."""
    words, ones = cube(m), (1,)*m
    cells = list(product(range(m), repeat=2))
    kept = left = right = 0
    for H in product((-1, 1), repeat=m*m):
        for side, q in product((0, 1), words):
            # The omitted-column row factors. For the joint omission use left.
            L = literals({v: price(ones, v, side, q, H) for v in words}, m)
            R = literals({u: price(u, ones, side, q, H) for u in words}, m)
            coeff = {}
            for (a, b), i, k in product(cells, range(2), range(2)):
                x, y, bit = (k, i, q[b]) if side else (i, k, q[a])
                c = abs(x-bit)+(x-bit)*H[a*m+b]*y
                assert c >= 0
                coeff[a, b, i, k] = c
            assert len(coeff) == 4*m*m
            for u, v in product(words, repeat=2):
                if u == ones:
                    z = sum(L[i][k] for i, k in enumerate(v))
                    left += 1
                elif v == ones:
                    z = sum(R[i][k] for i, k in enumerate(u))
                    right += 1
                else:
                    z = sum(coeff[a, b, u[a], v[b]] for a, b in cells)
                    kept += 1
                assert z == price(u, v, side, q, H)
    print("m, retained, omitted left, omitted right", m, kept, left, right)


def mixtures():
    """Two labels with unequal weights. Every test against every other tie."""
    m = 2
    cells = list(product(range(m), repeat=2))
    tests = list(product(product((0, 1), cube(m)), repeat=2))
    total = 0
    for winner in tests:
        support = []
        for j, (side, q) in enumerate(winner):
            for k, y in enumerate(cube(m)):
                u, v = (y, q) if side else (q, y)
                support.append((j, u, v, (j+1)*(k+1)))
        # All coordinates use the same denominator, the total integer weight.
        for test in tests:
            L, A = 0, [0]*(m*m)
            for j, u, v, w in support:
                side, q = test[j]
                x = (u, v)[side]
                L += w*sum(a != b for a, b in zip(x, q))
                for a, b in cells:
                    A[m*a+b] += w*(u[a]*v[b] - (u[a]*q[b] if side else q[a]*v[b]))
            assert (L == 0) == (test == winner)
            assert sum(map(abs, A)) <= m*L
            if L == 0:
                assert not any(A)
            # Opposite signs attain the minimum over H.
            H = tuple(-1 if e > 0 else 1 for e in A)
            assert m*L - sum(map(abs, A)) == sum(
                w*price(u, v, *test[j], H) for j, u, v, w in support)
            total += 1
    print("fractional mixtures", total)


def middle():
    cases = 0
    for n in range(1, 9):
        masks = [u for u in range(1 << n) if u.bit_count() == (n+1)//2]
        for diff in product((-1, 0, 1), repeat=n):
            a = sum(1 << i for i, x in enumerate(diff) if x == 1)
            b = sum(1 << i for i, x in enumerate(diff) if x == -1)
            value = max(2*abs((u & a).bit_count()-(u & b).bit_count()) for u in masks)
            assert value >= a.bit_count() + b.bit_count()
            cases += 1
    print("middle-weight separation cases", cases)


def reuse():
    # All projections of one support on three first-bank labels, m = 3.
    # Within each label the two flips can be arbitrarily correlated.
    n, p = 2, 3
    words = range(1 << n)
    denominator = len(words)**p
    total = 0
    max_sum = 0
    for sets in product(range(1 << len(words)), repeat=p):
        available = [[q for q in words if not (s >> q) & 1] for s in sets]
        sums = {z: [0]*n for z in (1, 2, 3, 6)}
        aggregate = 0
        for q in product(*available):
            counts = [sum((s >> (w ^ (1 << a))) & 1 for s, w in zip(sets, q))
                      for a in range(n)]
            aggregate += max(counts)
            for z, vals in sums.items():
                for a, k in enumerate(counts):
                    vals[a] += z**k
        for z, vals in sums.items():
            cap = 1
            for s in sets:
                cap *= len(words)+(z-2)*s.bit_count()
            assert max(vals) <= cap
        assert aggregate <= 2*denominator
        max_sum = max(max_sum, aggregate)
        total += 1
    print("support triples, largest mean reuse", total, Q(max_sum, denominator))


def spike():
    """Split one term of the four-literal-per-cell decomposition.
    The prescribed active bit is 0 and flips to 1. The first free tail
    bit activates 1 + H[a,b]. Keep two labels and all 16 tail signs."""
    m, p = 5, 2
    n = m-1
    B = 4*p*m*m + 1
    N = 1 << (n*n)
    totals = [0, 0]
    means = [[0]*(n*n) for _ in totals]
    for H in product((-1, 1), repeat=n*n):
        peak = 2*int(all(h == 1 for h in H))
        for i, v in enumerate((peak, 1+H[0]-peak)):
            assert v >= 0
            totals[i] += v
            if v:
                for j, h in enumerate(H):
                    means[i][j] += v*h
    assert sum(totals) == N and totals[0] == 2
    assert Q(2*N, totals[0]) > 64*B*m >= Q(2*N, totals[1])
    assert Q(totals[0], N) <= Q(1, 32*B)
    assert [x+y for x, y in zip(*means)] == [N]+[0]*(n*n-1)
    for y in cube(n):
        if sum(y) != 2:
            continue
        # Add the other m-1 cells. Their means are one apiece.
        kept = m-1 + (Q(totals[1], N) if y[0] else 1)
        assert 0 <= m-kept <= Q(1, 32)
        for j in range(n):
            a = Q(means[1][j], N)*y[0] + int(j > 0)*y[j]
            assert abs(y[j]-a) <= m-kept
    print("spike ratio, cutoff", N, 64*B*m)


def rounding():
    # Include exact ties and small nonzero vectors for which rounding is sparse.
    n = 4
    signs = list(product((-1, 1), repeat=n))
    cases = 0
    for v in product(range(-2, 3), repeat=n):
        D = sum(a*a for a in v)
        if not D:
            continue
        dots = [sum(a*x for a, x in zip(v, sig)) for sig in signs]
        assert sum(x**4 for x in dots) == len(signs)*(3*D**2-2*sum(a**4 for a in v))
        for scale in (1, 2, 4, 8, 31):
            t = Q(D, scale**2)
            codes = [(2*x+scale)//(2*scale) for x in dots]
            assert all(abs(2*x-2*scale*k) <= scale for x, k in zip(dots, codes))
            price = 8*t + Q(sum(map(abs, codes)), len(signs))/(4*t)
            assert price <= 20*t
            cases += 1
    print("rounding checks", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    transfer(2)
    transfer(3)
    mixtures()
    middle()
    reuse()
    spike()
    rounding()
