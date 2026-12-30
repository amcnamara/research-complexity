"""Exact checks for payments (7)–(8) and sector sums (13)–(15)."""

from fractions import Fraction as F
from itertools import combinations, product


def payments():
    delta = F(1, 128)
    strengths = [10] + [1]*11
    # Coefficients on the two left totals are c, -c, on both right totals zero.
    weights = [2*c for c in strengths]
    total = sum(weights)
    light = [i for i, u in enumerate(weights) if 5*u <= total]
    blocks = [[]]
    for i in light:
        if 5*(weights[i] + sum(weights[j] for j in blocks[-1])) > total:
            blocks.append([])
        blocks[-1].append(i)
    assert len(blocks) <= 9 and len(weights) - len(light) <= 4
    theta = (1-delta)*total/(2*delta)
    edges = list(product(range(2), range(2, 4)))

    def totals(x, pay):
        out = [F(0)]*4
        for (a, j), w, l in zip(edges, x, pay):
            assert 0 <= l <= w
            out[a] += l
            out[j] += w-l
        return out

    def loss(x, received, bits):
        return sum(v*f for v, f in zip(received, bits)) - sum(
            w*bits[a]*bits[j] for w, (a, j) in zip(x, edges))

    checked = maps = 0
    for x in product((1-delta, 1+delta), repeat=4):
        half = totals(x, [v/2 for v in x])
        for mode in range(5):
            # Whole payments in both extreme directions and three mixed schedules.
            old = []
            for i in range(len(weights)):
                def fraction(k):
                    if mode < 2:
                        return int((k < 2) == (mode == 1))
                    return F((k*mode + i) % 5, 4)
                old.append(totals(x, [v*fraction(k) for k, v in enumerate(x)]))

            def ell(b):
                return theta*(x[0]-1) + sum(c*(a[0]-a[1]-half[0]+half[1])
                                            for c, a in zip(strengths, b))
            for block in blocks:
                idle = total - sum(weights[i] for i in block)
                seed = [b if i in block else half for i, b in enumerate(old)]
                value = ell(seed)
                assert abs(value) <= (1-delta)*idle
                neutral = totals(x, [v/2 - value*(1 if a == 0 else -1)/(2*idle)
                                     for (a, _), v in zip(edges, x)])
                new = [b if i in block else neutral for i, b in enumerate(old)]
                assert ell(new) == 0
                maps += 1
                for i, bits in product(block, product((0, 1), repeat=4)):
                    assert loss(x, old[i], bits) == loss(x, new[i], bits) >= 0
                    checked += 1
    print("payments: blocks, maps, losses", list(map(len, blocks)), maps, checked)


def shadow(d, b):
    # d = pq - 2. Use two further independent weight evaluations as planar prices.
    n = 2**b
    eps = F(1, 8*(d+1)*n)
    vertices = {}
    for bits in product((0, 1), repeat=d+b):
        h = prev = F(0)
        z = []
        for bit in bits:
            v = 1-eps*prev if bit else eps*prev
            h = eps**2*h + v - eps*prev
            assert h == v*v and abs(v-bit) <= eps
            z.append(v)
            prev = v
        tau = sum(v/2**i for i, v in enumerate(z[d:], 1))
        vertices[bits] = (prev, h, tuple(z[:d]), tau)
    data = list(vertices.values())
    ts = sorted(v[0] for v in data)
    assert len(set(ts)) == 2**(d+b)
    planes = {(v, tau) for _, _, v, tau in data if v[0] == 1}
    assert len(planes) == 2**(d+b-1) and all(0 <= t < 1 for _, t in planes)

    def read(v, x):
        return sum(a*r for a, r in zip(v[2], x)) - v[3]

    # A common finite K for all the probes below. K dominates every bounded term.
    gaps = []
    for t, h, _, _ in data:
        s = t if t else ts[1]/4
        scores = [s*u-r/2 for u, r, _, _ in data]
        assert scores.count(max(scores)) == 1 and max(scores) == s*t-h/2
        gaps.append(sorted(scores)[-1]-sorted(scores)[-2])
    big = 1 + int(2*(d+1)/min(gaps))
    for chosen in data:
        s = chosen[0] if chosen[0] else ts[1]/4
        for a, c in ((s, F(-1, 2)), (-s, F(-1, 2))):
            for x in [(-1,)*d, (1,)*d]:
                scores = [(fast*(-big**2*a) + big*(a*v[0]+c*v[1]) + sign*read(v, x),
                           fast, v) for fast, sign, v in product((0, 1), (-1, 1), data)]
                best = max(q for q, _, _ in scores)
                for q, fast, v in scores:
                    if q == best:
                        assert fast == (a < 0)
                        assert v == (chosen if a > 0 else data[0])
    chosen = []
    for i, j in product(range(d), range(n)):
        prefix = tuple(int(i == a) for a in range(d))
        suffix = tuple((j >> l) & 1 for l in reversed(range(b)))
        chosen.append((i, j, vertices[prefix+suffix]))
    seen = set()
    grid = []
    for k in product(range(n+1), repeat=d):
        x = tuple(F(2*r-1, 2*n) for r in k)
        signs = []
        for i, j, v in chosen:
            y = read(v, x)
            assert abs(y - (x[i]-F(j, n))) <= (d+1)*eps
            assert y != 0 and (y > 0) == (j < k[i])
            signs.append(y > 0)
        seen.add(tuple(signs))
        grid.append(x)
    assert len(seen) == len(grid) == (n+1)**d
    count = 0
    if d == 2:
        def height(x):
            return sum(abs(read(v, x)) for v in data)
        for x, y in combinations(grid, 2):
            mid = tuple((s+t)/2 for s, t in zip(x, y))
            assert 2*height(mid) < height(x)+height(y)
            count += 1
    print("shadow: d, b, exposed, distinct planes, signatures, midpoint tests",
          d, b, len(data), len(planes), len(seen), count)


def retention():
    d, b = 2, 4
    n = 2**b
    eps = F(1, 8*(d+1)*n)
    forms = []
    for i, j in product(range(d), range(n)):
        bits = [int(a == i) for a in range(d)] + [(j >> a) & 1 for a in reversed(range(b))]
        z = [F(0)]
        for bit in bits:
            z.append(1-eps*z[-1] if bit else eps*z[-1])
        tau = sum(v/2**h for h, v in enumerate(z[d+1:], 1))
        forms.append((i, j, z[1:d+1], tau))
    for a in range(b+1):
        m = 2**a
        sites = [F(2*j, m)-1 for j in range(m+1)]

        def cell(t):
            dist = min(abs(t-q) for q in sites)
            winners = tuple(q for q in sites if abs(t-q) == dist)
            return winners, max(-1, max(winners)-F(1, m)), min(1, min(winners)+F(1, m))

        for left, right in zip(sites, sites[1:]):
            p = (left+right)/2
            assert cell(p) == ((left, right), p, p)
        groups = {}
        total = 0
        most = 0
        for k in product(range(n+1), repeat=d):
            x = [F(2*v-1, 2*n) for v in k]
            key, low, high = zip(*(cell(t) for t in x))
            left = [0]*d
            right = [n]*d
            omitted = [0]*d
            for i, j, v, tau in forms:
                lower = sum(p*q for p, q in zip(low, v))-tau
                upper = sum(p*q for p, q in zip(high, v))-tau
                if lower >= 0:
                    left[i] = max(left[i], j+1)
                elif upper <= 0:
                    right[i] = min(right[i], j)
                else:
                    omitted[i] += 1
            most = max(most, *omitted)
            bound = 1
            for l, r, s, u in zip(left, right, k, omitted):
                assert l <= s <= r and r-l <= u <= 2*n//m+1
                bound *= r-l+1
            groups.setdefault(key, []).append(bound)
            total += F(1, bound)
        assert all(len(g) <= min(g) for g in groups.values())
        assert total <= len(groups) <= 2**(d*(2*a+2))
        print("retention: sites, faces, maximum omissions, midpoint ties",
              len(sites), len(groups), most, m)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    payments()
    shadow(2, 2)
    shadow(4, 2)
    retention()
