"""Exact finite checks of the unit cube on the fixed common-winner prices."""
from itertools import combinations, product
from math import comb


def g(h):
    return (h - 1) * (h - 2) // 2


def bits(k):
    return product((0, 1), repeat=k)


def positions(k):
    return list(combinations(range(k), 2))


def moments(v):
    return v + tuple(v[i] * v[j] for i, j in positions(len(v)))


def masks(r):
    for a in combinations(range(3 * r), r):
        yield tuple(int(i in a) for i in range(3 * r))


def row(a):
    w = moments(a)
    return (1,) + w + tuple(1 - p for p in w) + moments(
        tuple(1 - p for p in a))[len(a):]


def column(s, t, v, z):
    k = len(v)
    pairs = positions(k)
    ell = tuple((s - t) * p for p in v) + moments(v)[k:]
    constant = t * (1 - s) + sum(x * y for x, y in zip(ell, z))
    plus = [(1 - y) * (1 + x) for x, y in zip(ell, z)]
    minus = [y * (1 - x) for x, y in zip(ell, z)]
    extra = [0] * len(pairs)
    if (s, t) == (0, 1):
        free = {i for i in range(k) if v[i] * z[i]}
        for h, (i, j) in enumerate(pairs):
            if i in free and j in free and not z[k + h]:
                free.difference_update((i, j))
                assert minus[i] == minus[j] == plus[k + h] == 2
                minus[i] = minus[j] = plus[k + h] = 0
                extra[h] = 2
                constant += 2
        assert all(z[k + h] for h, (i, j) in enumerate(pairs)
                   if i in free and j in free)
    f = (constant, *plus, *minus, *extra)
    assert min(f) >= 0
    return f


def fixtures(r):
    k = 3 * r
    if r == 1:
        return list(bits(k + comb(k, 2)))
    # At r = 2 include all consistent codes, zero or one pair bit,
    # and codes with one missing pair bit on all-one singles.
    base = {moments(v) for v in bits(k)}
    for h in range(comb(k, 2) + 1):
        tail = tuple(int(j == h) for j in range(comb(k, 2)))
        base.add((1,) * k + tail)
        base.add((1,) * k + tuple(1 - p for p in tail))
    return sorted(base)


def check_pure(r):
    k = 3 * r
    rows = [(a, row(a), moments(a)) for a in masks(r)]
    count = repaired = 0
    for z in fixtures(r):
        for s, t, v in product(range(2), range(2), bits(k)):
            f = column(s, t, v, z)
            repaired += any(f[-comb(k, 2):])
            for a, c, w in rows:
                j = sum(x * y for x, y in zip(a, v))
                target = t * (1 - s) + (s - t) * j + comb(j, 2)
                assert target == g(s + 1 - t + j)
                assert len(c) == len(f)
                got = sum(x * y for x, y in zip(c, f))
                assert got == target + sum(x != y for x, y in zip(w, z))
                count += 1
    print(f"r={r}, {len(fixtures(r))} codes, {count} pure entries, "
          f"{repaired} columns with repairs")


def check_rays(r):
    k = 3 * r
    a = (1,) * r + (0,) * (2 * r)
    wa = moments(a)
    count = 0
    for b in bits(r):
        full = (0,) * r + b + tuple(int(i < r - sum(b)) for i in range(r))
        wb = moments(full)
        for num in range(5):  # weight num/4 on the second mask
            price = tuple((4 - num) * (2 * p - 1) + num * (2 * q - 1)
                          for p, q in zip(wa, wb))
            for code, optimal in ((wa, num <= 2), (wb, num >= 2)):
                assert (sum(max(d, 0) for d in price)
                        == sum(x * d for x, d in zip(code, price))) == optimal
            for y in bits(r):
                v = (1,) + (0,) * (r - 1) + y + (0,) * r
                at_a = g(sum(x * z for x, z in zip(a, v)))
                at_b = g(sum(x * z for x, z in zip(full, v)))
                assert at_a == 0
                assert ((4 - num) * at_a + num * at_b
                        == num * g(sum(x * z for x, z in zip(b, y))))
                count += 1
    print(f"r={r}, {count} scaled target entries across the midpoint")


if __name__ == "__main__":
    for size in (1, 2):
        check_pure(size)
    for size in range(1, 7):
        check_rays(size)
