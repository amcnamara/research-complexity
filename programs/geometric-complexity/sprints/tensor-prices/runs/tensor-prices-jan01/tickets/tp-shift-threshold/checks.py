"""Exact integer replays of the three-address and square lists. No rank search."""
from collections import Counter
from itertools import product
from random import Random


def code(signs):
    z = 1
    for j, bit in enumerate(reversed(signs), start=1):
        z = (1 << j) + (z if bit else -z)
    return z


def fold(z, n):
    for j in range(n, 0, -1):
        z -= 1 << j
        yield max(0, z), max(0, -z)
        z = abs(z)
    assert z == 1


def codes(k, label):
    return [[code([label(i, j, t) for t in range(k)]) for j in range(k)] for i in range(k)]


def packed(table, a, b, c, row):
    """Integer factors multiplied on the two sides to give P^3 times (1)."""
    k = len(table)
    p = 2 << k
    z = table[a][b]
    for i in range(k):
        yield int(i == a) if row else p*(p*p*(i != a)-(table[i][b]-z)**2)
    for t in (0, p):
        for j in range(k):
            if row:
                yield p*p*(b != j)-(z-t)**2+(table[a][j]-t)**2
            else:
                yield (j == b)*(z if t else p-z)
    for j, (u, v) in enumerate(fold(z, k)):
        hit = int(c == j)
        if row:
            yield from (4*p*(u-hit), 4*p*hit, 4*p*v)
        else:
            yield from (v, v-hit, u)
    for j in range(k):
        yield (p*p-4)*p*(c == j) if row else int(c != j)


def sparse(seq, n):
    seq = list(seq)
    assert len(seq) == n and min(seq) >= 0
    return {i: val for i, val in enumerate(seq) if val}


def inner(x, y):
    return sum(x[i]*y[i] for i in x.keys() & y.keys())


def triples(rng, stats):
    for k in range(1, 11):
        for signs in product((0, 1), repeat=k):
            values = list(fold(code(signs), k))
            assert tuple(int(u > 0) for u, v in values) == signs
            stats["sign words"] += 1
    for k in (2, 3, 4, 7):
        masks = range(256) if k == 2 else [rng.getrandbits(k**3) for _ in range(4)]
        p = 2 << k
        cells = list(product(range(k), repeat=3))
        for mask in masks:
            def label(a, b, c):
                return (mask >> ((a*k+b)*k+c)) & 1

            table = codes(k, label)
            vectors = {x: sparse(packed(table, *x, label(*x)), 7*k) for x in cells}
            for x in cells:
                if not label(*x):
                    continue
                for y in cells:
                    if label(*y):
                        continue
                    expected = p**3 * sum(u != v for u, v in zip(x, y)) - 4*p
                    assert inner(vectors[x], vectors[y]) == expected
                    stats["triple entries"] += 1
                    stats["equal last address"] += (x[-1] == y[-1])


def run_counts(stats):
    for m in range(1, 258):
        h = m.bit_length()
        runs = [1 << i for i in range(h-1)] + [m+1-(1 << (h-1))]
        assert sum(runs) == m and min(runs) > 0
        assert {sum(x*y for x, y in zip(runs, b)) for b in product((0, 1), repeat=h)} == set(range(m+1))
        stats["run lengths"] += 1


def half_distance(z, m, row, scale):
    """Two labels per fold, two orientations of the final remaining bit."""
    for _ in range(m.bit_length()):
        t = z-m//2
        yield 4*scale*max(0, t) if row else max(0, -t)
        yield 4*scale*max(0, -t) if row else max(0, t)
        z, m = abs(t), (m+1)//2
    for bit in (0, 1):
        yield scale*(z == bit) if row else int(z != bit)


def concat(*parts):
    return {(t, i): v for t, p in enumerate(parts) for i, v in p.items()}


def multiply(u, v, scale):
    return {(i, j): scale*a*b for i, a in u.items() for j, b in v.items()}


def square(d, m, rng, stats):
    n = d*m
    q = 1
    while q**3 < m+1:
        q += 1
    k = q**d
    p = 2 << k
    den, g = 3*m*p**3, 4*p  # delta = g/den
    e_den = 2*n*den**2  # e = g^2/e_den
    assert 0 < g*g < e_den
    mask = rng.getrandbits(10)
    # An arbitrary fixed labeling. Use dependence on every address, even with leading zeros.
    def label(a, b, c):
        return (mask >> ((3*a+5*b+7*c+a*b+c*a) % 10)) & 1

    table = codes(k, label)
    def digit(w, j):
        return w//(q**j) % q

    def info(x):
        blocks = [(x >> (m*i)) & ((1 << m)-1) for i in range(d)]
        weights = [b.bit_count() for b in blocks]
        address = [sum(digit(w, j)*q**i for i, w in enumerate(weights)) for j in range(3)]
        return blocks, weights, address, label(*address)

    def lists(x):
        blocks, weights, adr, row = info(x)
        raw, agree, excess, sq, reserve = [], [], [], [], []
        for block, w in zip(blocks, weights):
            for h in range(m):
                bit = (block >> h) & 1
                margin = m-w if bit else w
                for orient in (0, 1):
                    raw.append(int(bit == orient if row else bit != orient))
                    agree.append(int(bit == orient))
                    if row:
                        excess.extend([(bit == orient)*margin, int(bit == orient)])
                    else:
                        excess.extend([(bit != orient)*(den//m), (bit != orient)*(den//m)*margin])
            sq.extend(half_distance(w, m, row, den//m))
            for a in range(m+1):
                dist = sum(digit(a, j) != digit(w, j) for j in range(3))
                reserve.append(int(w == a) if row else p**3*(3*(w-a)**2-dist))
        for a in adr:
            for b in range(k):
                dist = sum(digit(a, j) != digit(b, j) for j in range(d))
                reserve.append(int(a == b) if row else p**3*(dist-(a != b)))
        reserve.extend(packed(table, *adr, row))
        l = sparse(raw, 2*n)
        a = sparse(excess, 4*n)  # den*A
        s = sparse(sq, 2*d*(m.bit_length()+1))  # den*S
        u = sparse(reserve, d*(m+1)+10*k)  # den*U
        r = concat(a, u)  # den*R
        w = concat({i: (n if row else 1)*v for i, v in u.items()},
                   {i: (g if row else 1)*v for i, v in sparse(agree, 2*n).items()})  # n*den*W
        return l, a, s, u, r, w

    def pair(first, second, row):
        l, a, s, _, r, w = first
        ll, aa, ss, _, rr, ww = second
        j = {0: 1}
        c1, c2, c3 = (2*n*n*den**3, 2*n*n*den**2, 2*n*g*den**2) if row else (1, 1, 1)
        return concat(multiply(a, ll, c1), multiply(l, aa, c1), multiply(s, rr, c2),
                      multiply(r, ss, c2), multiply(w, j, c3), multiply(j, ww, c3),
                      {0: g**4 if row else 1})

    points = list(range(1 << n))
    rng.shuffle(points)
    left = [x for x in points if info(x)[-1]][:10]
    right = [x for x in points if not info(x)[-1]][:10]
    assert left and right
    items = {x: lists(x) for x in left+right}
    for x, y in product(left, right):
        h = (x ^ y).bit_count()
        t = sum((i-j)**2 for i, j in zip(info(x)[1], info(y)[1]))
        expected = [h, den*h-den//m*t, den//m*t, den//m*t-g, den*h-g, n*den//m*t-g*h]
        assert [inner(u, v) for u, v in zip(items[x], items[y])] == expected
        stats["word entries"] += 1
    for _ in range(90):
        x, u = rng.choices(left, k=2)
        y, v = rng.choices(right, k=2)
        rpair = pair(items[x], items[u], True)
        cpair = pair(items[y], items[v], False)
        expected = (e_den*(x ^ y).bit_count()-g*g)*(e_den*(u ^ v).bit_count()-g*g)
        assert inner(rpair, cpair) == expected
        stats["square entries"] += 1


if __name__ == "__main__":
    random = Random(9927)
    totals = Counter()
    triples(random, totals)
    run_counts(totals)
    for blocks, length in ((3, 4), (4, 3), (5, 2), (6, 2), (7, 2)):
        square(blocks, length, random, totals)
    print(dict(totals))
