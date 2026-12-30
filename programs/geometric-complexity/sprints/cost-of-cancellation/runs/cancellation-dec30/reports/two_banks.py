"""Finite checks of the two-bank lower-bound argument. Python standard library."""
from itertools import product
from random import Random


def bits(k):
    return list(product((0, 1), repeat=k))


def tests(r, m, p=2):
    n = r*m
    sides = bits(r)
    words = bits(n)
    actions = list(product(sides, words))
    cells = [(a, b) for a in range(n) for b in range(n) if a//m == b//m]
    masks = {(j, x, y): {(j, a, b, x[a], y[b]) for a, b in cells}
             for j in range(p) for x in words for y in words}
    prices = products = 0
    for menu in product(actions, repeat=p):
        # The four simplex vertices read the sign and the chosen bank.
        for side, q in menu:
            for l in range(r):
                vals = [(1 if c == side[l] else 0)*(2*q[l*m]-1)*s
                        for c in [0, 1] for s in [-1, 1]]
                assert sorted(vals) == [-1, 0, 0, 1]
                assert vals.index(1) == 2*side[l]+q[l*m]
        live = set().union(*masks.values())
        for j, (side, q) in enumerate(menu):
            for x in words:
                for y in words:
                    if all((x, y)[side[a//m]][a] == q[a] for a in range(n)):
                        live -= masks[j, x, y]
        for s, x, y in product(bits(p), words, words):
            cost = (sum(s)-1)**2 + sum(
                s[j]*int((x, y)[side[a//m]][a] != q[a])
                for j, (side, q) in enumerate(menu) for a in range(n))
            for a, b in cells:
                def delta(j, u, v):
                    side, q = menu[j]
                    return q[a]*v if side[a//m] == 0 else u*q[b]

                price = x[a]*y[b]-sum(s[j]*delta(j, x[a], y[b]) for j in range(p))
                assert (cost == 0 and price == 0) or (p+1)*cost > abs(price)
                prices += 2
                if sum(s) == 1:
                    j = s.index(1)
                    recovered = sum(u*v-delta(j, u, v)
                                    for _, c, d, u, v in masks[j, x, y] & live
                                    if (a, b) == (c, d))
                    assert recovered == price
                    products += 1
    print("r m", r, m, "signed shifts", prices, "readouts", products)


def intersections():
    rng = Random(181502)
    count = 0
    for b, size, t in [(24, 8, 3), (25, 19, 4), (125, 50, 16)]:
        for _ in range(12):
            a = [set(rng.sample(range(b), t)) for x in range(size)]
            c = [set(rng.sample(range(b), t)) for y in range(size)]
            freq = [sum(i in u for u in a) for i in range(b)]
            order = sorted(range(b), key=freq.__getitem__, reverse=True)
            for heavy in range(1, b):
                drop = set(order[:heavy])
                total = sum(len((u & v)-drop) for u in a for v in c)
                assert (heavy+1)*total <= size*size*t*t
                count += 1
    print("tail bounds", count)


def projections():
    # For an affine translate a difference of two allowed left factors,
    # at fixed right factor, lies in the corresponding linear space.
    # Test coordinate boxes with every subset of fixed entries.
    m = 3
    words = bits(m)
    table = [sum((u*v) << (a*m+b) for a, u in enumerate(x)
                 for b, v in enumerate(y)) for x in words for y in words]
    count = 0
    for mask in range(1 << (m*m)):
        if 4*(m*m-mask.bit_count()) > m*m:
            continue
        for q in set(t & mask for t in table):
            hits = sum(t & mask == q for t in table)
            assert hits**2 * 2**m <= 4*len(table)**2
            count += 1
    print("affine fibers", count)


def orientation():
    # Check for every pair of orientations how the fixed-word sets split
    # at their agreement blocks and factor on their disagreement blocks.
    rng = Random(22)
    r = 4
    words = bits(r)
    count = 0
    for a, b in product(words, repeat=2):
        if a == b:
            continue
        l = set(rng.sample(words, 9))
        h = set(rng.sample(words, 7))
        def common(x):
            return tuple(v for i, v in enumerate(x) if a[i] == b[i])
        def take(x, y, order):
            return tuple((x, y)[s][i] for i, s in enumerate(order))
        observed = sum(take(x, y, a) in l and take(x, y, b) in h
                       for x in words for y in words)
        expected = sum(common(u) == common(v) for u in l for v in h)
        assert observed == expected * (2**len(common(words[0])))
        count += 1
    print("orientation pairs", count)


if __name__ == "__main__":
    tests(1, 2)
    tests(2, 1)
    intersections()
    projections()
    orientation()
