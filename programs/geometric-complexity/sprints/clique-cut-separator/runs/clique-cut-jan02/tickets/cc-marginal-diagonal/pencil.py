"""Finite identity and stress checks for the plane argument. No floating point."""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def shape(words):
    # Depth of largest stretched full binary subtree.
    if len(words) <= 1:
        return 0
    points = sorted(words)
    level = (points[0] ^ points[-1]).bit_length() - 1
    lo = shape([u for u in words if not u & (1 << level)])
    hi = shape([u for u in words if u & (1 << level)])
    return max(lo, hi) + (lo == hi)


def history_test(n=14, r=100):
    # Local states on one synthetic line. In units 2(r-1), gamma = r-3.
    k = 3*r
    x = [k**j for j in reversed(range(1, n+1))]
    data = []
    for word in range(1 << n):
        chosen = [z for i, z in enumerate(x) if word & (1 << (n-1-i))]
        t = sum(chosen)+1
        data.append((word, t, sum(z*z for z in chosen)))
    assert shape([item[0] for item in data]) == n
    # Exponentially many histories satisfy the skip and take tests alone.
    for word, t, _ in data:
        q = t
        for i, y in enumerate(x):
            take = bool(word & (1 << (n-1-i)))
            assert q > 0 and (q > y if take else (r-1)*q <= 4*y)
            q -= take*y
        assert q == 1
    rng = Random(547)
    best = count = longest = 0
    # Adversarial quadratics matching three prescribed paths, and tangent examples.
    for trial in range(32):
        a, b, c = rng.sample(data, 3)
        u, v, w = a[1], b[1], c[1]
        divisor = (u-v)*(u-w)*(v-w)
        if divisor < 0:
            b, c = c, b
            v, w, divisor = w, v, -divisor

        def scaled_value(t):
            if trial%2 == 0:
                return (r-3)*((t-u)**2+a[2])*divisor
            return (r-3)*(a[2]*(t-v)*(t-w)*(v-w) -
                          b[2]*(t-u)*(t-w)*(u-w) + c[2]*(t-u)*(t-v)*(u-v))

        assert scaled_value(u) == (r-3)*a[2]*divisor
        if trial%2:
            assert all(scaled_value(t) == (r-3)*s*divisor for _, t, s in (b, c))
        # At each level store the surviving prefixes of the sampled paths.
        seen = [set() for _ in range(n+1)]
        for word, t, _ in data:
            q = t
            residual = scaled_value(t)
            seen[0].add(0)
            for i, y in enumerate(x):
                if abs(residual) > divisor*2*(r-1)*q*q:
                    break
                seen[i+1].add(word >> (n-1-i))
                if q > y:
                    q -= y
                    residual -= (r-3)*divisor*y*y
        leaves = []
        for i in range(n+1):
            for z in seen[i]:
                if i == n or not (2*z in seen[i+1] or 2*z+1 in seen[i+1]):
                    leaves.append(z << (n-i))
        height = shape(leaves)
        assert height < 7
        best = max(best, height)
        count = max(count, len(leaves))
        longest = max(longest, len(seen[-1]))
    return len(data), trial+1, count, best, longest


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def recover(rows):
    # Indices outside the target only. The pair oracle forbids diagonal calls.
    def pair(i, j):
        assert i != j
        return dot(rows[i], rows[j])
    result = []
    for i in range(len(rows)):
        a, b, c, d = [j for j in range(5) if j != i][:4]
        det = pair(a, c)*pair(b, d)-pair(a, d)*pair(b, c)
        assert det
        value = F(pair(i, c)*(pair(b, d)*pair(a, i)-pair(a, d)*pair(b, i)) +
                  pair(i, d)*(pair(a, c)*pair(b, i)-pair(b, c)*pair(a, i)), det)
        assert value == dot(rows[i], rows[i])
        result.append(value)
    return result


def positive_weights(rare, fillers):
    # A general law with at most two rare hits. Fill all positions uniformly
    # in the two-hit stratum and use forced filler labels in the one-hit strata.
    r = len(rare)
    k, f, C = 3*r, 2*r, 2**(9*r)
    assert f == len(fillers)
    pairs = sum(a*b for a, b in combinations(rare, 2))
    total_one = 0
    for v in rare:
        a = F(r-2, f-1)
        low = F((r-2)*v*(sum(rare)-v), f)
        given = [v*z-low for z in fillers]
        s = sum(given)/(r-1)
        weights = [(u-a*s)/(1-a) for u in given]
        assert min(weights) > 0 and sum(weights) == s
        assert all((1-a)*w+a*s == u for u, w in zip(given, weights))
        total_one += s
    error = (max(fillers)**2-C*C+pairs+total_one)/(C*C)
    assert error < F(1, 128*k*k)
    a, b = F(r-2, f-2), F((r-2)*(r-3), (f-2)*(f-3))
    assert 1-2*a+b >= F(1, 4)
    assert 54*error < F(2, r*(r-1))


def wide(r):
    k, C = 3*r, 2**(9*r)
    x = [2**i + C*(i >= r) for i in range(k)]
    y = [2**(k-1-i) + C*(i >= r) for i in range(k)]
    for v in (x, y):
        positive_weights(v[:r], v[r:])
    rows = list(zip(x, y))
    diagonals = recover(rows)
    assert min(diagonals) > 0
    bins = len({v.numerator.bit_length() for v in diagonals})
    assert bins >= r//2 and max(diagonals).numerator.bit_length() < (k*(k-1)//2)**2
    # Compare the metric gap in column coordinates of the observed matrix.
    a, b = rows[:2]
    det = a[0]*b[1]-a[1]*b[0]
    scaled = [(b[1], -a[1]), (-b[0], a[0])]
    def metric(u, v):
        return dot(a, a)*u[0]*v[0]+dot(b, b)*u[1]*v[1]+dot(a, b)*(u[0]*v[1]+u[1]*v[0])
    h, l = scaled
    assert metric(h, h) == metric(l, l) == det**2 and metric(h, l) == 0
    for delta in (-1, 1):
        t = tuple(2**257*j + delta*i for i, j in zip(h, l))
        assert metric(h, t) == delta*det**2
    return bins


def obstruction(r):
    k, f, C = 3*r, 2*r, 2**(9*r)
    d = F(1, 100*C)
    B = [2**i for i in range(r-1)]
    rare = [d]+B
    # On the pair and single strata the fillers are uniform.
    low = sum(a*b for a, b in combinations(rare, 2))
    single = [(f*(z*C+10*(i == 0))-(r-2)*z*(sum(rare)-z))/(r-1)
              for i, z in enumerate(rare)]
    assert min(single) > 0 and sum(single)+low < C*C
    rows = [(0, b) for b in B] + [(10, d)] + [(1, C)]*f
    # Pick four basis rows consisting of two rare and two filler labels,
    # with six available to survive deletion of any one.
    for i in range(k):
        a, c = [rows[j] for j in range(3) if j != i][:2]
        b, e = [rows[j] for j in range(r, r+3) if j != i][:2]
        det = dot(a, c)*dot(b, e)-dot(a, e)*dot(b, c)
        assert det
    assert (10*(r-2)-f)*C > f*C+sum(B)
    assert C*d/10-1 < 0
    assert max((100*C)**2*dot(v, v) for v in rows) < 2**(100*k)
    return len(B)


if __name__ == "__main__":
    print("histories, quadratics, max leaves, depth, final prefixes", history_test())
    for r in (10, 24, 86, 120):
        print("size, wide bins, obstruction bins", 3*r, wide(r), obstruction(r))
