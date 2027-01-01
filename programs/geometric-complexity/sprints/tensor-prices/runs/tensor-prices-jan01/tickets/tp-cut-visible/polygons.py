"""Exact projection and comparison controls for visible.md, using two actual masks."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def losses():
    # n=36, r=3, k=9. On this segment the two prices are w_12 and w_13.
    words = Counter()
    for s, t, *v in product((0, 1), repeat=11):
        hits = v[0]+v[1]+v[3], v[0]+v[2]+v[4]
        loss = tuple(t*(1-s)+(s-t)*j+j*(j-1)//2 for j in hits)
        assert min(loss) >= 0
        words[loss] += 1
    assert sum(words.values()) == 2048
    assert (1, 0) in words and (0, 1) in words
    return words


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mult(k, x):
    return k*x[0], k*x[1]


def dot(x, y):
    return x[0]*y[0]+x[1]*y[1]


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def primitive(x):
    a, b = x
    d = gcd(a, b)
    assert d
    if b < 0 or (b == 0 and a < 0):
        d = -d
    return a//d, b//d


def directions(words, r):
    base = {primitive(x) for x in words if any(x)}
    gens = base.copy()
    for x, y in product(base, repeat=2):
        if x == y:
            continue
        for sign in (-1, 1):
            rays = {primitive(add(mult((r+1)*sum(y), x), mult(sign*j*sum(x), y)))
                    for j in range(1, r+2)}
            assert len(rays) == r+1
            gens.update(rays)
    return gens


def polygon(gens):
    # Upper half-plane directions sorted counterclockwise, then their opposites.
    first = sorted(gens, key=lambda g: Fraction(-g[0], abs(g[0])+g[1]))
    edges = first + [mult(-1, g) for g in first]
    v, q = [], (0, 0)
    for g in edges:
        v.append(q)
        q = add(q, g)
    n = len(v)
    assert q == (0, 0) and len(set(v)) == n
    normals = [(b, -a) for a, b in edges]
    interior = [add(normals[i-1], normals[i]) for i in range(n)]
    for i, w in enumerate(normals):
        h = sum(max(0, dot(w, g)) for g in gens)
        assert all(dot(w, u) <= h for u in v)
        assert {k for k, u in enumerate(v) if dot(w, u) == h} == {i, (i+1) % n}
        c = interior[i]
        assert all(dot(c, g) != 0 for g in gens)
        assert dot(c, v[i]) == sum(max(0, dot(c, g)) for g in gens)
        # No two retained directions reverse at this physical projected edge.
        assert sum(dot(c, g)*dot(interior[(i+1) % n], g) < 0 for g in gens) == 1
    return v, normals, interior


def shifts(v, interior, words):
    # Direction to translate in (5) as a nonnegative combination of the
    # outgoing edges. The determinant clears all rational coefficients.
    data, gamma = [], 1
    for i, z in enumerate(v):
        u = add(v[(i+1) % len(v)], mult(-1, z))
        b = add(v[i-1], mult(-1, z))
        d = det(u, b)
        assert d > 0
        columns = {}
        for x in words:
            score = dot(interior[i], x)
            assert score or not any(x)
            bad = score < 0
            direction = x if bad else mult(-1, x)
            j, k = det(direction, b), det(u, direction)
            assert j >= 0 and k >= 0
            assert mult(d, direction) == add(mult(j, u), mult(k, b))
            gamma = max(gamma, (j+k+d-1)//d)
            columns[x] = bad, d, j, k
        data.append(columns)
    return gamma, data


def price_samples(normals, interior):
    # Homogeneous numerators. Divide by the sum to obtain the mask law.
    prices = {(1, 1 << 180), (1 << 180, 1)}
    for a, b in normals + interior:
        if min(a, b) >= 0:
            prices.add(primitive((a, b)))
    return sorted(prices)


def check_column_obstruction(v, normals, interior, scale):
    # Pair 12 at the row missing 12. Its exposed edge is horizontal.
    i = normals.index((0, 1))
    high, low = v[i], v[(i+1) % len(v)]
    assert high[1] == low[1] == max(y for _, y in v)
    assert high[0] > low[0] and interior[(i+1) % len(v)][0] < 0
    price = (1, 1 << 180)
    assert all(dot(price, high) > dot(price, z) for z in v if z != high)
    beta = scale*(high[0]-low[0])
    # Least total weight for the required value on that row, using the
    # low endpoint alone. Every other point of the face contributes less.
    mass = Fraction(beta+1, beta)
    assert mass > 1 and mass*beta == beta+1
    # At the other mask the same coefficient overpays. The minimum
    # predictor instead underpays by exactly one on this distant row.
    other = (1, 0)
    gap = scale*(max(dot(other, z) for z in v) - dot(other, high))
    assert gap > 0 and mass*(gap+beta) > gap+beta+1
    for w, shortfall in ((price, 0), (other, 1)):
        loss = scale*(max(dot(w, z) for z in v) - dot(w, low))
        S = loss + dot(w, (1, 0))
        Y = loss + min(w)
        assert S - Y == shortfall


def rectangles():
    # For each left family, the maximal allowed right family maximizes
    # its disjoint count. Test the bound for all 256 left families.
    best = 0
    for code in range(256):
        left = [i for i in range(8) if (code >> i) & 1]
        right = [j for j in range(8) if all((i & j).bit_count() != 1 for i in left)]
        best = max(best, sum((i & j) == 0 for i in left for j in right))
    assert best == 8


def replay(radius, refine):
    words = losses()
    gens = directions(words, radius)
    if refine:
        more = {(113, 149), (-139, 101), (-157, 173)}
        assert gens.isdisjoint(more)
        gens.update(more)
    v, normals, interior = polygon(gens)
    n = len(v)
    gamma, data = shifts(v, interior, words)
    inv_error = 1 << 80
    scale = gamma*inv_error
    check_column_obstruction(v, normals, interior, scale)
    # Three additional vertices, each above its own unused singleton slot.
    # For the first marker duplicate the origin. Then use the center and
    # an edge midpoint that wins only on a tie in the visible graph.
    f = normals.index((1, 1))
    extra = [(0, 0), (0, n//2), (f, (f+1) % n)]
    count = Counter()
    rows = price_samples(normals, interior)
    for w in rows:
        h = max(dot(w, p) for p in v)
        T = [h-dot(w, p) for p in v]
        winners = [i for i, z in enumerate(T) if not z]
        assert len(winners) in (1, 2)
        dist = [min(min(abs(i-j), n-abs(i-j)) for j in winners) for i in range(n)]
        g = min(w)  # both coordinate words occur
        assert Fraction(g) == min(Fraction(dot(w, x), sum(x)) for x in words if any(x))
        for x, multiplicity in words.items():
            M = dot(w, x)
            Y = []
            for i, z in enumerate(T):
                bad, d, j, k = data[i][x]
                # Nonnegative column weights with denominator d*scale.
                c = scale*d-j-k
                assert c >= 0
                image = c*z+j*T[(i+1) % n]+k*T[i-1]
                assert image == d*(scale*z-M if bad else scale*z+M)
                S = scale*z+M
                y = scale*z+sum(x)*g if bad else image//d
                Y.append(y)
                assert 0 <= y <= S and inv_error*(S-y) <= S
                if not any(x):
                    assert y == scale*z
                if dist[i] <= radius:
                    assert y == S
                    if z:
                        count['required losers'] += multiplicity
                        if len(winners) == 2:
                            count['tied losers'] += multiplicity
                        if bad and M:
                            count['uses minimum'] += multiplicity
                elif y < S:
                    count['remote errors'] += multiplicity
                count['entries'] += multiplicity
            for i, j in extra:
                # Interpolate at the two indicated vertices, doubled units.
                p = add(v[i], v[j])
                z = 2*h-dot(w, p)
                assert z == T[i]+T[j]
                S, y = 2*M+scale*z, Y[i]+Y[j]
                assert 0 <= y <= S and inv_error*(S-y) <= S
                if z == 0 or not any(x) or (i == j and dist[i] <= radius):
                    assert y == S
                if i != j and z == 0:
                    count['nonvertex contacts'] += multiplicity
                count['entries'] += multiplicity
    for key in ('required losers', 'tied losers', 'uses minimum',
                'remote errors', 'nonvertex contacts'):
        assert count[key] > 0
    assert count['entries'] == len(rows)*(n+3)*2048
    print(f'R={radius}, refined={refine}, vertices={n}, prices={len(rows)}, '
          f'gamma={gamma}, {dict(count)}')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions are required.')
    rectangles()
    print('word profiles', len(losses()))
    for r in (1, 2, 5):
        for refined in (False, True):
            replay(r, refined)
