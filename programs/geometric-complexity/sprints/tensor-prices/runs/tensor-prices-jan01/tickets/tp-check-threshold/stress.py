"""Independent exact tests for the shifted Hamming estimates. Run with Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

checks = Counter()


def six(k, yes, dist):
    """Construct a row and a column separately. The dot product is scaled by P^3."""
    p = 2 << k

    @lru_cache(None)
    def code(a, b):
        # Binary digits of (Z-1)/2 are the signs of the prefix products.
        positive = True
        word = 0
        for c in range(k):
            positive = positive == bool(yes((a, b, c)))
            word = 2 * word + positive
        return 2 * word + 1

    @lru_cache(None)
    def vector(x, row):
        a, b, c = x
        assert row == bool(yes(x))
        z = t = code(a, b)
        out = []
        for j in range(k):
            u, v = max(t - (p >> (j+1)), 0), max((p >> (j+1)) - t, 0)
            assert (u > 0) == bool(yes((a, b, j)))
            t = u + v
            if row:
                h = code(a, j)
                base = p*p*dist(1, b, j)
                out.extend((int(a == j), base-z*z+h*h, base-(z-p)**2+(h-p)**2,
                            4*p*(u-(c == j)), 4*p*v, p*(c == j)))
            else:
                out.extend((p*(p*p*dist(0, j, a)-(code(j, b)-z)**2),
                            (b == j)*(p-z), (b == j)*z, v, u,
                            4*v+p*p*dist(2, j, c)-4))
        assert len(out) == 6*k and min(out) >= 0 and t == 1
        return out

    def value(x, y):
        lhs = sum(i*j for i, j in zip(vector(x, True), vector(y, False), strict=True))
        assert lhs == p**3*sum(dist(i, a, b) for i, (a, b) in enumerate(zip(x, y))) - 4*p
        return Q(lhs, p**3)

    return Q(4, p*p), value


def bits():
    for n in range(1, 10):
        sizes = [(n+2-i)//3 for i in range(3)]
        words = list(product(*(range(1 << t) for t in sizes)))
        indices = {x: i for i, x in enumerate(words)}
        k = 1 << max(sizes)
        assert k == 1 << ((n+2)//3)
        for mask in (range(1, (1 << len(words))-1) if n <= 3 else [None]):
            def label(x):
                j = indices.get(x, 0)
                if mask is None:
                    return (j.bit_count() + (j & (j >> 1)).bit_count()) % 2
                return mask >> j & 1

            def cost(i, a, b):
                return (a ^ b).bit_count()

            eta, value = six(k, label, cost)
            rows = [x for x in words if label(x)]
            cols = [y for y in words if not label(y)]
            for x, y in product(rows, cols):
                assert value(x, y) + eta == (indices[x] ^ indices[y]).bit_count()
                checks["bit entries"] += 1
            checks["bit predicates"] += 1


def folds(a, b, m):
    total = 0
    h = m.bit_length()
    for _ in range(h):
        t = m // 2
        total += 4*(max(a-t, 0)*max(t-b, 0) + max(t-a, 0)*max(b-t, 0))
        m -= t
        a, b = abs(a-t), abs(b-t)
    assert 0 <= a <= 1 and 0 <= b <= 1
    return total + a*(1-b) + b*(1-a)


def grid(d):
    # Binary digits of counts 0 through 4. One cut for all word pairs.
    m, k = 4, 1 << d
    n = d*m

    def digits(counts):
        return tuple(sum(((a >> j) & 1) << i for i, a in enumerate(counts))
                     for j in range(3))

    def label(t):
        # The unused entries may be filled freely. Exercise all three addresses.
        a, b, c = t
        if (a | (b ^ (k-1)) | c).bit_count() <= 1:  # all but one count equal 2
            return a.bit_count() % 2
        return (a.bit_count() + b.bit_count() + c.bit_count() + (a & b).bit_count()) % 2

    def cost(i, a, b):
        return (a ^ b).bit_count()

    eta, value = six(k, label, cost)
    delta = eta/(3*m)
    e = delta**2/(2*n)
    assert 0 < e < delta <= 1

    def entry(x, y):
        a = tuple(t.bit_count() for t in x)
        b = tuple(t.bit_count() for t in y)
        correction = residual = agree = distance = T = 0
        for u, v, i, j in zip(x, y, a, b):
            correction += 3*(i-j)**2 - (i ^ j).bit_count()
            assert 3*(i-j)**2 >= (i ^ j).bit_count()
            T += folds(i, j, m)
            distance += (u ^ v).bit_count()
            for l in range(m):
                s, t = u >> l & 1, v >> l & 1
                residual += s*(1-t)*(m-i+j) + (1-s)*t*(i+m-j)
                agree += s*t + (1-s)*(1-t)
        S = Q(T, m)
        A = Q(residual, m)
        U = (value(digits(a), digits(b)) + correction)/(3*m)
        W = U + delta*agree/n
        assert S == Q(sum((i-j)**2 for i, j in zip(a, b)), m)
        assert A + S == distance and U == S-delta and W == S-delta*distance/n
        assert min(A, S, U, W) >= 0
        checks[f"d={d} words"] += 1
        return distance, A, S, U, W

    entries = []
    for i, lo in product(range(d), range(m)):
        counts = [2]*d
        counts[i] = lo
        x = [(1 << a)-1 for a in counts]
        y = x.copy()
        y[i] |= 1 << lo
        if sum(counts) % 2 == 0:
            x, y = y, x
        for j in range(m):
            def rot(t):
                return ((t << j) | (t >> (m-j))) & ((1 << m)-1)

            for yr in (y, [rot(t) for t in y]):
                entries.append(entry(x, yr))
    assert min(t[0] for t in entries) == 1 and max(t[0] for t in entries) == n-1
    # Equal first and second addresses are possible even with opposite labels.
    for i, width in product(range(d), (1, 2, 4)):
        x = [0]*d
        x[i] = (1 << width)-1
        entries.append(entry(x, [0]*d))
    assert len({t[2] for t in entries}) == 3
    for (l, a, s, u, w), (r, b, t, v, z) in product(sorted(set(entries)), repeat=2):
        # The two mixed products always use a short list on one side.
        lhs = a*r + s*b + (s*v+u*t)/2 + delta*(w+z)/2 + e**2
        assert lhs == (l-e)*(r-e)
        checks[f"d={d} square values"] += 1


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [t/x for t in v]
                break
            v = [t-x*u for t, u in zip(v, pivots[i])]
    return len(pivots)


def unit_shift():
    # Compare a full affine cut, a boundary cut and a singleton exception.
    for n, label, r in [(5, lambda w: w.bit_count() <= 2, 6),
                        (5, lambda w: w in (0, 31), 2),
                        (1, lambda w: w == 0, 0)]:
        words = range(1 << n)
        cols = [y for y in words if not label(y)]
        mat = [[(x ^ y).bit_count()-1 for y in cols] for x in words if label(x)]
        assert rank(mat) == r
        if r:
            i, j = next((i, j) for i, row in enumerate(mat)
                        for j, v in enumerate(row) if v > 0)
            assert any(0 in row for row in mat)
            assert rank(([x*mat[i][j] for x in row] for row in mat)) == r
        checks["unit shift cuts"] += 1


if __name__ == "__main__":
    bits()
    for dimension in (6, 7):
        grid(dimension)
    unit_shift()
    print(dict(checks))
