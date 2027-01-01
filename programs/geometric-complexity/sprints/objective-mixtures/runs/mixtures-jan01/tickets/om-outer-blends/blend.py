"""Exact checks of blend.md. Values are unnormalized until the final common scaling."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb

EPS = Fraction(1, 1 << 20)
MODES = ((0, 1), (0, 0), (1, 1), (1, 0))
COUNT = Counter()


def bits(n):
    return product((0, 1), repeat=n)


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def loss(j, s, t):
    return t*(1-s) + (s-t)*j + comb(j, 2)


def triples():
    r = 5
    for a in bits(r):
        for ix in combinations(range(r), 3):
            for v in bits(3):
                j = sum(a[i] == b for i, b in zip(ix, v))
                for h in (Fraction(1, 2**80), Fraction(1)):
                    value = (1-h)*loss(1, 0, 1) + h*(loss(j, 0, 1) + loss(3-j, 0, 1))/2
                    assert value == h*(j in (0, 3))
                    COUNT["tiny_or_full"] += 1


def probes():
    # Square normalized by the squared norm. No floating point unit vector.
    unit = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for a, b in product(bits(3), repeat=2):
        u, v = a, b
        if not any(u):
            u = v
        if not any(u):
            u = unit[0]
        if not any(v) or v == u:
            v = unit[1] if u == unit[0] else unit[0]
        x, y, z = u
        p, q, r = v
        n = (y*r-z*q, z*p-x*r, x*q-y*p)
        assert dot(n, n) and dot(n, a) == dot(n, b) == 0
        for delta, alpha, beta in [(0, 2, 1), (1, 0, 0), (1, 2**80, 1), (2**80, 1, 1)]:
            m = 37
            s = sum(delta*dot(n, e)**2 for e in unit)
            assert s + m*(alpha*dot(n, a)**2 + beta*dot(n, b)**2) == delta*dot(n, n)
            COUNT["probes"] += 1


def clip(x, c):
    return max(-c, min(c, x))


def signs():
    # All endpoint errors on the six distinct pairs. Scale C and c by 8.
    n = 4
    pairs = list(combinations(range(n), 2))
    for a, b in product(bits(n), repeat=2):
        for A, B in [(1, 1), (2, 1), (3, 2), (2**80, 1), (2**80+1, 2**80), (1, 0)]:
            h = A+B
            x = [A*p+B*q for p, q in zip(a, b)]
            u = max(x)
            v = max(min(xi, u-xi) for xi in x)
            if any(a) and (not B or any(b)):
                assert h in (u, u+v, 2*u-v)
                COUNT["mass_trials"] += 1
            d = [min(xi, h-xi) for xi in x]
            R = [2*xi-h for xi in x]
            U = [r-clip(r, h-2*max(d)) for r in R]
            levels = [3*(i+1)*w for i, w in enumerate(d)]
            top = max(levels)
            if top:
                pivot = levels.index(top)
                assert pivot == max(i for i in range(n) if a[i] != b[i])
            for endpoints in bits(len(pairs)):
                c = [[8*h if i == j else 0 for j in range(n)] for i in range(n)]
                for (i, j), high in zip(pairs, endpoints):
                    p8 = 8*(A*a[i]*a[j]+B*b[i]*b[j]) + (2*high-1)*h
                    c[i][j] = c[j][i] = 4*p8+8*(h-2*x[i]-2*x[j])
                for i in range(n):
                    vals = [8*l+clip(e, 8*t) for l, e, t in zip(levels, c[i], d)]
                    if top:
                        assert vals.index(max(vals)) == pivot and vals.count(max(vals)) == 1
                    V8 = clip(max(vals)-8*top, 8*d[i])
                    orient = (2*a[pivot]-1)*V8 if top else 0
                    heavy = 8*R[i] if not top or A > 2*B else 8*U[i]+orient
                    light = 8*R[i] if not top else 8*U[i]-orient
                    assert (2*a[i]-1)*heavy >= 4*A
                    assert not B or (2*b[i]-1)*light >= 4*B
                    COUNT["sign_slots"] += 1

def orientations(flips):
    # Exact counts on a projection to three selectors. Each color tuple has M copies.
    # Within each primary color, sort by tuple and then by copy. A short block
    # consists of two consecutive copies. Flip its order in the indicated selectors.
    M = 2**15
    colors = list(product(range(4), repeat=3))
    counts = Counter()
    for u in colors:
        for v in colors:
            if u != v:
                hit = tuple(int((u[i], u) > (v[i], v)) for i in range(3))
                counts[hit] += M*M
        for direction in (0, 1):
            counts[(direction,)*3] += comb(M, 2)-M//2
            counts[tuple(direction ^ f for f in flips)] += M//2
    return counts


def correlated():
    size = 2**21
    den = size*(size-1)
    template = orientations((0, 0, 0))
    for mask in bits(3):
        counts = orientations(mask)
        assert sum(counts.values()) == den
        for labels in bits(3):
            assert counts[labels] >= den*64*EPS
            assert counts[labels] == counts[tuple(1-x for x in labels)]
        for i, j in combinations(range(3), 2):
            for pair in bits(2):
                def freq(c):
                    return sum(w for a, w in c.items() if (a[i], a[j]) == pair)
                change = abs(freq(template)-freq(counts))
                assert change <= EPS*den
                COUNT["varying_pairs"] += (change > 0)
                COUNT["pair_bounds"] += 1
        for v in product((1, 2, 3), repeat=3):  # neither label is omitted as a unit
            hits = {a: sum((u >> b) & 1 for u, b in zip(v, a)) for a in counts}
            value = sum(w*loss(hits[a], 0, 1) for a, w in counts.items())
            assert value - den*4*EPS*3 >= den*8*EPS*5
            COUNT["stage_reserves"] += 1
    assert COUNT["varying_pairs"]


def ties():
    # Contributions of just the two changed ordered pairs. All other contributions
    # are common. Keep position bits and both labels of each selector.
    def pair(f):
        return tuple((u, 1-u) + tuple(bit for b in f for bit in (b ^ u, 1-(b ^ u)))
                     for u in (0, 1))

    old = pair((0, 0, 0))
    new = pair((1, 0, 0))
    laws = []
    for parity, core, additions in ((0, old, new), (1, new, old)):
        law = Counter()
        for flip in bits(3):
            if sum(flip) % 2 == parity:
                law.update(pair(flip))
        law.update(core)
        law.update(additions)
        laws.append(law)
        # At equal added weights r_i = 0. Both sides have a common omitted filler.
        for a, b in (additions, additions[::-1]):
            diff = tuple(a[i]-b[i] for i in range(2))
            assert sorted(diff) == [-1, 1]
            COUNT["opposite_limits"] += 1
    assert laws[0] != laws[1]

    def moments(law):
        return [sum(w*a[i]*a[j] for a, w in law.items()) for i in range(8) for j in range(i, 8)]
    assert moments(laws[0]) == moments(laws[1])
    for v in bits(8):
        for s, t in MODES:
            values = [sum(w*loss(dot(a, v), s, t) for a, w in law.items()) for law in laws]
            assert values[0] == values[1]
            COUNT["equal_prices"] += 1

def joint():
    # Full and partial bit replacement on eight coordinates. For each case all
    # provisional choices, word labels and modes. This local identity allows any
    # binary list and any signed terminal coefficients with the required margins.
    k = 8
    a = (1, 0, 0, 1, 1, 0, 0, 1)
    for small in (True, False):
        m = 2 if small else k
        L = [(2*a[i]-1)*(k+i) for i in range(m)]
        for column in bits(m):
            y = column+a[m:]
            errors = tuple(abs(p-q) for p, q in zip(a, y))
            gaps = [max(0, l)-l*x for l, x in zip(L, column)]
            reduced = [g-k*e for g, e in zip(gaps, errors)]
            assert min(reduced) >= 0
            for v in bits(k):
                b = sum(bool(v[i] or v[i+1]) for i in (2, 4, 6))
                real, changed = dot(a, v), dot(y, v)
                R, H = dot(y[:2], v[:2]), dot(a[2:], v[2:])
                cross = [errors[i]+errors[j]+(a[i]*a[j]-y[i]*y[j])*v[i]*v[j]
                         for i, j in combinations(range(k), 2)]
                assert min(cross) >= 0
                for s, t in MODES:
                    W = 2*b-1 if small and b >= 3 and t-s == 1 else 0
                    if small and b >= 3:
                        if R+s-t < 0:
                            parts = [2*b-sum(v[2:]), sum(v[2:])-H, comb(H, 2)]
                            COUNT["shift_used"] += 1
                        else:
                            parts = [loss(R, s, t)+W, (R+s-t)*H, comb(H, 2)]
                    else:
                        parts = [loss(changed, s, t)]
                    assert min(parts) >= 0 and sum(parts) == loss(changed, s, t)+W
                    singles = [errors[i]+(s-t)*(a[i]-y[i])*v[i] for i in range(k)]
                    assert min(singles) >= 0
                    assert (loss(real, s, t)+W+sum(gaps)
                            == sum(parts)+sum(cross)+sum(singles)+sum(reduced))
                    COUNT["joint"] += 1
                    COUNT["losing_joint"] += sum(gaps) > 0


def internal():
    # The actual u=max x node and three R terminals of one trial. Include a
    # negative and positive dependency and every deterministic lifted choice.
    k = 6
    sigma = (-1, -1, 1)
    B = 1+3*2*k
    for a, b in product(bits(3), repeat=2):
        for A, D in ((0, 0), (1, 0), (1, 1), (2**80, 1)):
            x = tuple(A*p+D*q for p, q in zip(a, b))
            u = max(x)
            L = [2*k*f*(2*xi-u) for f, xi in zip(sigma, x)]
            support = B*u + sum(max(0, l) for l in L)
            winners = 0
            for i, y in product(range(3), bits(3)):
                total = B-2*k*dot(sigma, y)
                assert 1 <= total <= 2*B-1
                val = total*x[i]+4*k*sum(f*xi*yi for f, xi, yi in zip(sigma, x, y))
                deficit = total*(u-x[i])+sum(max(0, l)-l*q for l, q in zip(L, y))
                assert support-val == deficit >= 0
                winners += deficit == 0
                COUNT["lift_choices"] += 1
                COUNT["lift_losers"] += deficit > 0
            assert winners
            COUNT["multiple_choices"] += winners > 1


if __name__ == "__main__":
    triples()
    probes()
    signs()
    correlated()
    ties()
    joint()
    internal()
    for label, total in sorted(COUNT.items()):
        print(label, total)
