"""Exact small controls for the intermediate sum. Run with Python 3."""
from fractions import Fraction
from itertools import product
from math import prod


def words(m):
    return list(product(range(2), repeat=m))


def point(s, x, y):
    a, b = s
    return (a, b, x, y, a*b, a*x, b*x, a*y, b*y, x*y)


def cost(v):
    a, b, _, _, ab, ax, _, _, by, _ = v
    return 1-a-b+2*ab+ax+b-by


def small_face():
    vertices = [point(s, x, y) for s in words(2) for x, y in words(2)]
    wins = [v for v in vertices if cost(v) == 0]
    ordered = [point((1, 0), 0, y) for y in (0, 1)]
    ordered += [point((0, 1), x, 1) for x in (0, 1)]
    assert set(wins) == set(ordered) and min(map(cost, vertices)) == 0
    seen = 0
    for wt in product(range(9), repeat=4):
        if sum(wt) != 8:
            continue
        v = tuple(sum(w*a for w, a in zip(wt, col)) for col in zip(*ordered))
        a, b, _, _, _, _, bx, ay, _, xy = v
        assert (a-ay, ay, b-bx, bx) == wt and xy == bx
        assert cost([Fraction(k, 8) for k in v]) == 0
        seen += 1
    fake = ordered[1][:-1] + (1,)
    assert cost(fake) == 0 and fake[-1] != fake[6]
    print("vertices, winners, mixtures", len(vertices), len(wins), seen)


def avoidance():
    atoms = list(product(range(2), range(2), range(2)))
    tests = list(product(words(2), repeat=2))
    count = 0
    for bits in words(len(atoms)):
        support = [c for c, bit in zip(atoms, bits) if bit]
        survive = sum(all(xy[t[j][0]] != t[j][1] for j, *xy in support)
                      for t in tests)
        projections = [sum(len({xy[k] for j, *xy in support if j == h})
                           for k in range(2)) for h in range(2)]
        assert survive == prod(4-r for r in projections)
        for h in range(2):
            pairs = sum(j == h for j, *_ in support)
            assert 4*pairs <= projections[h]**2
        count += 1
    print("masks, avoidance comparisons", count, count*len(tests))


def shifted():
    p = m = 2
    labels = list(product(range(2), words(m)))
    tests = list(product(labels, repeat=p))
    sums = set()
    checks = 0
    den = 2*m*m*(p+1)
    for t in tests:
        for j, x, y in product(range(p), words(m), words(m)):
            # For a binary atom, singles and selector products identify the sum.
            key = (j, x, y, tuple((h == j)*bank[a] + (o == side)*(2*q[a]-1)
                                  for h, (side, q) in enumerate(t)
                                  for o, bank in enumerate((x, y)) for a in range(m)))
            assert key not in sums
            sums.add(key)
            side, q = t[j]
            loss = sum(u != v for u, v in zip((x, y)[side], q))
            A = [x[a]*y[b]-(q[a]*y[b] if side == 0 else x[a]*q[b])
                 for a, b in product(range(m), repeat=2)]
            remainder = m*loss-sum(map(abs, A))
            assert remainder >= 0
            for signs in product((-1, 1), repeat=m*m):
                paid = (den//m)*remainder
                paid += sum((den//m+s)*max(z, 0) + (den//m-s)*max(-z, 0)
                            for s, z in zip(signs, A))
                assert paid == den*loss + sum(s*z for s, z in zip(signs, A))
                checks += 1
    print("distinct sums, simultaneous corner payments", len(sums), checks)


if __name__ == "__main__":
    small_face()
    avoidance()
    shifted()
