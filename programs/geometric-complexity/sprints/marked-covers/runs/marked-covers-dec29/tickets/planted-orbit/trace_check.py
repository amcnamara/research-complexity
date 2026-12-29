"""Finite inputs to ShortTraces.align and a lower example. Python 3, no packages."""

from collections import Counter
from itertools import permutations, product, combinations
from functools import reduce

SHEETS = (1, 2, 3, 4, 5)
GROUP = tuple(permutations(SHEETS))


def mul(a, b):
    """Apply b before a."""
    return tuple(a[j - 1] for j in b)


def inv(a):
    return tuple(a.index(j) + 1 for j in SHEETS)


def conj(g, a):
    return mul(mul(g, a), inv(g))


def trace(*args):
    p = reduce(mul, args, SHEETS)
    return sum(i == j for i, j in zip(p, SHEETS))


def order_of_image(xs):
    seen = {SHEETS}
    queue = [SHEETS]
    for a in queue:
        for b in xs:
            t = mul(a, b)
            if t not in seen:
                seen.add(t)
                queue.append(t)
    return len(seen)


INV = tuple(x for x in GROUP if trace(x) == 1 and mul(x, x) == SHEETS)


def readings(t):
    return tuple(trace(*w) for size in (2, 3) for w in combinations(t, size))


def relabel(g, t):
    return tuple(conj(g, a) for a in t)


def check():
    assert len(INV) == 15
    # Partition ALL 15^3 triples, including repeated entries and proper images.
    unseen = set(product(INV, repeat=3))
    orders, profiles, extensions = Counter(), {}, []
    while unseen:
        t = min(unseen)
        orbit = {relabel(g, t) for g in GROUP}
        assert orbit <= unseen
        unseen -= orbit
        size = order_of_image(t)
        orders[size] += 1
        profiles.setdefault(readings(t), []).append(size)
        if size == 60:
            assert len(orbit) == 120
            # The other four readings are constant as d varies.
            extensions.append(len({readings(t + (d,)) for d in INV}))
    assert orders == {2: 1, 4: 4, 6: 4, 10: 6, 60: 19}
    collisions = {t: v for t, v in profiles.items() if len(v) > 1}
    assert collisions == {(0, 0, 0, 1): [10, 10, 10]}
    assert extensions == [15] * 19
    print("triple orbits by image order", dict(sorted(orders.items())))
    print("ambiguous profiles", collisions)
    print("distinct extensions per generating orbit", Counter(extensions))

    a = (1, 3, 2, 5, 4)
    b = (1, 4, 5, 2, 3)
    c = (2, 1, 3, 5, 4)
    d = (4, 3, 2, 1, 5)
    e = (5, 3, 2, 4, 1)
    assert {a, b, c, d, e} <= set(INV)
    x, y = (a, b, c, d), (a, b, c, e)
    assert order_of_image(x[:3]) == 60
    assert (trace(b, c, d), trace(b, c, e)) == (1, 0)
    assert readings(x)[:-1] == readings(y)[:-1]
    for skip in (1, 2, 3):
        g, = [g for g in GROUP if all(conj(g, x[i]) == y[i]
                                      for i in range(4) if i != skip)]
        print("omit", "abcd"[skip], "conjugate by", g)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the assertions")
    check()
