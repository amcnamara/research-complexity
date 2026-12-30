"""Exact, finite checks of the counting, bias and price identities. No optimizer."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, gcd
from random import Random


def thin():
    # E = (u,v,2u-v+1). The first two weak rows impose u-v=1.
    # Their signs are unchanged by any strictly positive real multiplier.
    rows = ((1, -1, -1), (-1, 1, 1), (0, 1, -2), (-1, 0, 6))
    points = []
    for u, v in product(range(13), repeat=2):
        w = 2*u-v+1
        if not 0 <= w <= 12:
            continue
        slack = [a*u+b*v+c for a, b, c in rows]
        if min(slack) < 0:
            continue
        points.append((u, v, w))
        active = [row[:2] for row, t in zip(rows, slack) if t == 0]
        spans = any(a*d != b*c for (a, b), (c, d) in combinations(active, 2))
        assert spans == (u in (3, 6))
    assert points == [(3, 2, 5), (4, 3, 6), (5, 4, 7), (6, 5, 8)]
    p, w, q, _ = points
    assert all(a+b == 2*c for a, b, c in zip(p, q, w))
    assert any((a+b) % 2 for a, b in zip(p, w))
    assert tuple(2*a-b for a, b in zip(p, q)) not in points
    # A shear of two coordinates with inverse transpose (a, b-3a).
    for a, b in product(range(-6, 7), repeat=2):
        for x, y in product(range(2), repeat=2):
            assert a*(x+3*y)+(b-3*a)*y == a*x+b*y
        assert abs(b-3*a) <= 24
    assert abs(-6-3*6) == 24
    # Scale the two perfect matching incidence vectors by 1/(4B).
    for radius in (1, 3):
        for a, b, c, d in product(range(-radius, radius+1), repeat=4):
            assert abs(Q(max(a+d, b+c), 4*radius)) <= Q(1, 2)
    print("tilted slice", points, "shear and scaling OK")


def volume(y):
    """Rank and maximum gcd of maximal minors of augmented planar rows."""
    areas = [abs((u-x)*(t-b)-(v-b)*(s-x))
             for (x, b), (u, v), (s, t) in combinations(y, 3)]
    if any(areas):
        return 3, max(areas)
    if len(y) > 1:
        return 2, max(gcd(x-u, b-v) for (x, b), (u, v) in combinations(y, 2))
    return 1, 1


def retries():
    assert volume([(0, 0), (10**12, 1), (10**12-1, 1)]) == (3, 1)
    # Include a same-rank contraction before a rank drop.
    points = [(0, 0), (0, 1), (1, 1), (2**20, 1), (2**20-1, 1), (0, 2**20)]
    tiny = Q(1, 2**800)
    events = [0, 0]
    for row in [(1, 1, tiny), (0, 1, 0), (tiny, 1, 0), (1, tiny, 0), (-1, 2**20, tiny)]:
        for mask in range(1, 1 << len(points)):
            y = [p for i, p in enumerate(points) if mask >> i & 1]
            a, b, c = row
            while True:
                sizes = [a*x+b*v+c for x, v in y]
                if max(sizes) == 0:
                    break
                z = [p for p, s in zip(y, sizes) if (1 << 24)*s <= max(sizes)]
                if not z:
                    break
                r, v = volume(y)
                j, w = volume(z)
                assert j <= r and w <= v
                if j == r:
                    assert w*(1 << 24) <= r*v
                events[int(j == r)] += 1
                y = z
    assert min(events) > 0
    print("rank drops and same-rank contractions", events)


def single():
    triples = 0
    for m in range(2, 7):
        for p in permutations(range(m)):
            # Relabel so the other order is the identity.
            if p == tuple(range(m)):
                continue
            a = next(j for j in range(1, m) if set(p[:j]) != set(range(j)))
            diff = sum(2*b+1 for b in p[:a])-a*a
            assert 3*diff >= 6
            assert max(abs(2*(2*j+1)-(2*b+1))
                       for j, b in enumerate(p)) <= 2*(m*m+1)
            triples += 1
    print("single changed orders up to relabeling", triples)


def groups(h):
    k, r = 3, 16
    m = r*h
    g = range(k)
    rng = Random(19+h)
    # Use distinct even parity words, followed by complements.
    mask = [(i << 1) | (i.bit_count() % 2) for i in range(m)]
    code = [u | ((255-u) << 8) for u in mask]
    assert all(v.bit_count() == r//2 for v in code)
    assert all((v ^ w).bit_count() >= r//4 for v, w in combinations(code, 2))
    rows = [(i, a, j) for i, j in combinations(g, 2) for a in range(m)]
    orders = {row: rng.sample(range(m), m) for row in rows}
    ranks = {row: [order.index(b)+1 for b in range(m)] for row, order in orders.items()}
    L, P = 32*h*m, 128*m**3
    base = 3*((k+2)*P+2*m*m+1-m)

    def score(x, z, s, p, u):
        # s,p,u are counts. Expand into the integral physical entries of (2).
        count = list(map(len, x))
        val = 0
        for i in g:
            a = count[i]
            val += a*(1-m)+a*(a-1)+h*p[i]*a
            val += L*sum((code[b] & z[i]).bit_count()*2-z[i].bit_count()
                         for b in x[i])
            val -= 7*L//16*s[i]*a + 64*h*h*m*(u[i]-s[i])*z[i].bit_count()
            val += P//r**2 * (u[i]**2+s[i]**2+p[i]**2)
            for j in g:
                if i >= j:
                    val -= P//r**2 * s[i]*p[j]
                else:
                    val -= 2*(P//r**2)*(s[i]*s[j]+p[i]*p[j])
                    val -= sum(2*ranks[i,b,j][c]-1 for b in x[i] for c in x[j])
        return 3*val

    assert max(3*n for n in (4*m, h, L, 7*L//16, 64*h*h*m,
                              2*(P//r**2))) == 768*m*h*h
    # A wrong pair of endpoint flags cannot be saved even by its upper bound.
    for s, p in product(product((0, 1), repeat=k), repeat=2):
        S, T = sum(s), sum(p)
        A = (S-1)**2+(T-1)**2+sum(s[i]*p[j] for i in g for j in g if i >= j)
        if A:
            assert m*m*T+32*m**3*S < P*A

    u = [r]*k
    tested = 0
    for (i, a, j), order in orders.items():
        s, p, z = [0]*k, [0]*k, [0]*k
        s[i], p[j], z[i] = r, r, code[a]
        x = [[] for _ in g]
        x[i] = [a]
        for size in range(m+1):
            x[j] = order[:size]
            assert score(x, z, s, p, u) == base
            tested += 1
            if 0 < size < m:
                # Same subset at the center with adjacent ranks exchanged.
                x[j] = order[:size-1] + [order[size]]
                other = score(x, z, s, p, u)
                assert other == base-6 and 2*base-other == base+6
        # Code defect, extra selector, extra group and partial banks.
        z[i] ^= 1
        assert score(x, z, s, p, u) == base-3*L
        z[i] ^= 1
        x[i].append((a+1) % m)
        assert score(x, z, s, p, u) < base
        x[i].pop()
        x[3-i-j] = list(range(m))
        assert score(x, z, s, p, u) < base
        x[3-i-j] = []
        for bank, loc in ((s, i), (p, j), (u, i)):
            for value in range(r):
                bank[loc] = value
                assert score(x, z, s, p, u) < base
            bank[loc] = r
    print("groups, size, tied prefixes", k, m, tested)



def recode():
    changed = 0
    for d, b in ((2, 4), (3, 3), (6, 2)):
        powers = [(2*b+1)**j for j in range(d)]
        for w in product(range(-b, b+1), repeat=d):
            u = sum(x*y for x, y in zip(w, powers))
            v = (u, *(u+i for i in w[1:]))
            assert (not any(w)) or min(v) > 0 or max(v) < 0
            assert w[0] == v[0] + sum(p*(v[0]-i) for p, i in zip(powers[1:], v[1:]))
            changed += 1
        outside = (-(2*b+2), 1) + (0,)*(d-2)
        assert sum(x*y for x, y in zip(outside, powers)) == -1
        # v = (-1,0,-1,...) no longer has a strict common sign.
    print("unimodular pullbacks", changed)


def ternary():
    # Blocks use the row prices, with zero profit for all unused bits.
    for a in range(37):
        for j in range(7):
            assert j*(j-1)//2 + min(3, j) - j*a <= max(0, 18-6*a)
    pairs = 0
    for q in (1, 2, 3):
        labels = range(4*q-1)
        n = 6*len(labels)
        for h in range(1, 2*n+1):
            assert 2*h*n-h*(h-1)//2 > h*n
        for row, col in product(combinations(labels, q), repeat=2):
            meet = len(set(row) & set(col))
            gain = 18*meet-36*(meet*(meet-1)//2)
            assert 18-gain == 18*(1-meet)**2
            for hit in (True, False):
                z = (1, 0) if hit else (0, -1)
                a = (1-z[0], -1-z[1])
                # Disjoint price coordinates consist of the two banks
                # and one observation entry. The anchor clique is fixed.
                for obs in (-1, 0, 1):
                    pts = [(z[0]+i*a[0], z[1]+i*a[1], j*obs)
                           for i, j in ((0, 0), (1, 0), (0, 1), (-1, -1), (1, 1))]
                    assert all(abs(v) <= 1 for pt in pts for v in pt)
                    assert all(w == x+y-c == 2*c-l for c, x, y, l, w in zip(*pts))
            pairs += 1
    print("ternary row/column tests", pairs)



def envelopes():
    # Unbounded wedge 0 <= x <= 1, y >= 0, x+y >= 0.
    # Move the first two lower bounds to -2e, and x+y to -e.
    # The split old origin gets two normal cones.
    e = Q(1, 37)
    vertices = [(-2*e, e), (e, -2*e), (1+e, -2*e)]
    ties = 0
    for a, b in product(range(-8, 9), range(-8, 1)):
        cover = (a <= b, b <= a <= 0, 0 <= a)
        assert any(cover)
        for active, (x, y), old in zip(cover, vertices, (0, 0, a)):
            if active:
                assert all(a*x+b*y >= a*u+b*v for u, v in vertices)
                assert old == max(a, 0)
        ties += sum(cover) > 1
    # If c <= phi^f, the positive-root identity phi^f = F_f phi + F_(f-1)
    # reduces the check to one integer square comparison.
    prev, curr = 0, 1
    for f in range(1, 101):
        if f >= 2:
            def term(n, j):
                return comb(n-j, j) if 0 <= 2*j <= n else 0
            for j in range(f//2+1):
                for c in (term(f, j)+term(f-2, j-1), 2*term(f-1, j)):
                    assert max(0, 2*(c-prev)-curr)**2 <= 5*curr**2
        prev, curr = curr, prev+curr
    print("tied cones", ties, "facet-count bounds through 100 inequalities")


if __name__ == "__main__":
    thin()
    retries()
    single()
    for multiplier in (1, 2):
        groups(multiplier)
    recode()
    ternary()
    envelopes()
