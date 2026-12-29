"""Finite exact witnesses for width.md. No search over matching instances."""
from fractions import Fraction
from itertools import permutations, product
from dictionary import Face, binary_reading, reciprocal, switch
from test_dictionary import config


I = (1, 2, 3, 4)
ports = [(i, 7+3*(i-1)) for i in I]
signs = list(product((-1, 1), repeat=4))


def mean(vectors):
    v = vectors[0]
    return {key: Fraction(sum(x[key] for x in vectors), len(vectors)) for key in v}


def sample(f, targets, s, split):
    # Only exit choices. Row 1 serves as the alternative for all except bit 1.
    for t, u in product((0, 1), repeat=2) if split else [(0, 0), (1, 1)]:
        x = {i: (u if i == 1 else t) for i in I}
        mate = {j: 1 for j in f.J}
        for (i, j), value in zip(targets, s):
            flag = x[i] if value == 1 else 1-x[i]
            mate[j] = i if flag else (1 if i != 1 else 2)
        bits = config(f, x, mate)
        full = binary_reading(f.h, bits)
        small = f.reduce(full)
        for (i, j), value in zip(targets, s):
            y = small['y', j, i]
            w = small['w', i, j]
            assert 4*w-2*x[i]-2*y+1 == value
        yield full


def balance(f, targets, split):
    omit = {reciprocal(i, j) for i, j in targets}
    result = {}
    for s in signs:
        readings = list(sample(f, targets, s, split))
        old = [{k: r[k] for k in f.keep if k not in omit} for r in readings]
        averages = mean(old)
        xor = mean([switch(r, to_xor=True) for r in old])
        if result:
            assert averages == prior and xor == prior_xor
        prior, prior_xor = averages, xor
        for i, p in enumerate(targets):
            assert mean([{0: r[reciprocal(*p)]} for r in readings])[0] == (1+s[i])/4
        result[s] = readings
    print("balanced", len(prior), "old coordinates,", len(readings), "labels per sign")
    return result


def negate(s):
    return tuple(-t for t in s)


def product_width():
    # Four binary pairs cover both matching and mixed witnesses, no optimization.
    for k in range(5):
        err = set()
        for x in product((0, 1), repeat=4):
            for y in product((0, 1), repeat=4):
                for c in signs:
                    diff4 = sum(c[i]*(4*x[i]*y[i] - 2*x[i] - 2*y[i] + 1)
                                for i in range(k, 4))
                    err.add(abs(diff4))
        assert max(err) == 4-k
    print("quarter per omitted product attained at every budget")


def collision(readings):
    # k=2, r=4. Three signs in a face and three in its opposite.
    blend = [(3, (1,1,1,1)), (3, (1,1,-1,1)), (2, (1,1,-1,-1))]

    def features(s, r):
        a, b, c, d = s
        return (2*c+a*b*d+5*r['a', 1, 2], 2*d-b+a*b-2*r['a', 7, 1])

    def moments(side):
        total = [0]*4
        for mult, pos in blend:
            s = pos if side == 1 else negate(pos)
            assert s[:2] == (side, side)
            for r in readings[s]:
                f1, f2 = features(s, r)
                w = r[reciprocal(1, 7)] + r[reciprocal(2, 10)]
                for i, val in enumerate([f1, f2, w, s[0]+s[1]]):
                    total[i] += mult*val
        return tuple(Fraction(t, 16) for t in total)

    p, q = moments(1), moments(-1)
    assert p[:2] == q[:2] and p[2]-q[2] == 1 and p[3]-q[3] == 4
    print("nonlinear feature collision", p, q)

    # Continuous price map, with a collision away from sign corners.
    def code(a, b, c, d):
        return 2*c+a*b*d, 2*d-b+a*b

    price = (1, 1, Fraction(-1, 4), Fraction(1, 2))
    assert code(*price) == code(*negate(price))
    assert sum(map(abs, price)) == Fraction(11, 4)
    # Common square addition changes the absolute support, not the gap.
    for price in product(range(-2, 3), repeat=2):
        shifts = [sum(a*b for a, b in zip(price, point))
                  for point in product((0, 1), repeat=2)]
        bases = [sum(a*b for a, b in zip(price, side)) for side in (p, q)]
        assert max(bases[0]+z for z in shifts) == max(bases[1]+z for z in shifts)


def matching_control():
    # Forbid (row 1, column 2) in K_{3,3}.
    observed = {}
    for perm in permutations((1, 2, 3)):
        if perm[0] == 2:
            continue
        x, y, z = (int(t == j) for j, t in enumerate(perm, 1))
        assert z == x*y
        observed[x, y] = perm
    assert len(observed) == 4
    f = Face(24, [])
    masks = []
    for s in signs:
        sides = []
        for t in (0, 1):
            mate = {}
            for b, sig in enumerate(s):
                y = t if sig > 0 else 1-t
                for row, target in enumerate(observed[t, y], 1):
                    j, k = 6*b + row, 6*b + target + 3
                    mate[j], mate[k] = k, j
            h = binary_reading(f.h, config(f, {}, mate))
            assert f.expand(f.reduce(h)) == h
            sides.append({(b,i): h[reciprocal(6*b+i, 6*b+i+3)]
                          for b in range(4) for i in (1, 2, 3)})
        assert all(v == (Fraction(1, 2) if i < 3 else Fraction(1+s[b], 4))
                   for (b,i), v in mean(sides).items())
        masks.append(s)
    print("matching, four disjoint blocks,", len(masks), "sign pairs")


def split_maps(t):
    """Threshold mixture and complementary ramp, using exact fractions."""
    rho = tuple(min(1, max(-1, 2*z)) for z in t)
    price = tuple(2*z-b for z, b in zip(t, rho))
    thresholds = [Fraction(1+x, 2) for x in rho]
    law = {}
    cuts = sorted(set([0, 1] + thresholds))
    for a, b in zip(cuts, cuts[1:]):
        s = tuple(1 if u >= b else -1 for u in thresholds)
        law[s] = b-a
    return price, law


def hybrid():
    # One fixed nonlinear reading, one continuous price and two saturated slots.
    t = (1, -1, Fraction(1, 4), Fraction(-3, 4))
    def channel(c):
        return 2*c[3] + c[0]
    def extra(s):
        return 2*s[2]+s[0]*s[1]*s[3]-2*s[0]+s[1]*s[3]
    c, p = split_maps(t)
    d, q = split_maps(negate(t))
    assert channel(c) == channel(d) == 0
    assert sum(extra(s)*v for s,v in p.items()) == sum(extra(s)*v for s,v in q.items())
    assert c == (1, -1, 0, Fraction(-1, 2))
    assert sum(map(abs, c)) == Fraction(5, 2)
    # Using the same unmodified t as mixture means and prices would fail.
    assert any(abs(z) < 1 and z for z in t)
    size = 0
    for t in product([Fraction(j,4) for j in range(-4,5)], repeat=4):
        if sum(abs(z) == 1 for z in t) < 2:
            continue
        c, p = split_maps(t)
        d, q = split_maps(negate(t))
        assert d == negate(c)
        assert sum(p.values()) == 1 and 1 <= len(p) <= 3
        assert q == {negate(s): v for s,v in p.items()}
        assert sum(map(abs, c)) >= 2
        for s in p:
            assert sum(a*b for a,b in zip(s, c)) == sum(map(abs, c))
        size += 1
    print("ramp and threshold pairs on the sampled two-skeleton", size)


def discrete_prices():
    # A finite decoder table for the rectangle probes only. One maximum per
    # fixed label. Nothing here searches over labels to choose an optimum.
    for x in product((0, 1), repeat=4):
        for y in product((0, 1), repeat=4):
            scores = [-sum(yi*(xi if si < 0 else 1-xi)
                           for xi, yi, si in zip(x, y, s)) for s in signs]
            bank = [(j, score-5*j*j) for j, score in enumerate(scores)]
            for i, target in enumerate(scores):
                values = [10*i*u+v for u, v in bank]
                assert values[i] == target + 5*i*i
                assert all(values[i] > v for j, v in enumerate(values) if j != i)
    print("two discontinuously priced coordinates with 16 alternatives per label")


if __name__ == "__main__":
    d = {(i, j-q) for i, j in ports for q in (0, 1, 2)}
    collision(balance(Face(22, I, d), ports, False))
    full_face = Face(22, I)
    balance(full_face, ports, True)
    balance(full_face, [(1, j) for j in (5, 6, 7, 8)], True)
    product_width()
    matching_control()
    hybrid()
    discrete_prices()
