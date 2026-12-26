"""Small checks of the retry proof, thinning and disjoint sensitive clauses."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random


def subs(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y-1) & x


def fragment(h, w, e):
    return min((f & ~w for f in h if not f & ~(w | e)), key=lambda x: (x.bit_count(), x))


def trial(h, w, j):
    large, short = set(), set()
    for e in h:
        t = fragment(h, w, e)
        assert not t & w and not t & ~e
        z = w | t
        first = min(f for f in h if not f & ~z)
        assert not t & ~first and z & ~t == w
        (large if t.bit_count()*2 > j else short).add(t)
    return large, short


def rounds():
    rng = Random(11)
    counts = Counter()
    for n in (4, 5):
        full = 2**n-1
        for _ in range(20):
            h = rng.sample(range(1, full+1), rng.randrange(2, 10))
            j = max(x.bit_count() for x in h)
            cost = F(0)
            # W uniform on all subsets. The ratio to the cover
            # parameter is 4096, as in the estimate.
            for w in range(full+1):
                large, small = trial(h, w, j)
                cost += sum(F(1,8192)**x.bit_count() for x in large)
                counts["records"] += len(large)
                counts["masks"] += 1
            assert cost/(full+1) <= F(1, 32**j)
            # Use a larger price in this replay to exercise retries.
            for _ in range(32):
                current, cap, used, cert = set(h), j, 0, set()
                for w in [rng.randrange(full+1) for _ in range(6)] + [full]*4:
                    if not cap:
                        break
                    large, small = trial(current, w, cap)
                    used |= w
                    if sum(F(1,3)**x.bit_count() for x in large) > F(1,2**(cap+1)):
                        counts["retries"] += 1
                        continue
                    counts["accepted"] += 1
                    cert |= large
                    cap //= 2
                    current = small
                    assert all(any(t & e == t for t in cert | current) for e in h)
                    assert all(any(e & ~(used | t) == 0 for e in h) for t in current)
                assert not cap and sum(F(1,3)**x.bit_count() for x in cert) <= F(1,2)
                assert (0 in current and any(not e & ~used for e in h)) or (
                    all(any(not t & ~e for t in cert) for e in h))
    return counts


def thinning():
    n = 5
    full = (1 << n) - 1
    rng = Random(330)
    tests = 0
    for _ in range(48):
        h = rng.sample(range(1, full+1), 8)
        for w in range(full+1):
            contained = [e for e in h if not e & ~w]
            r = min(x.bit_count() for x in subs(w) if all(e & x for e in contained))
            avoids = sum(not any(e & ~y == 0 for e in h) for y in subs(w))
            assert avoids >= 2**(w.bit_count()-r)
            tests += 1
    return tests


def guard():
    # Three disjoint nearly violated negative clauses, then any
    # one deletion and any one additional unavailable position.
    tested = 0
    for word in product(range(3), repeat=3):
        supports = [set(range(3*j, 3*j+3)) for j in range(3)]
        missing = {3*j+v for j, v in enumerate(word)}
        x = set(range(9))-missing
        for d, blocked in product(x, range(9)):
            y = x-{d}
            assert all(not s <= y for s in supports)
            live = [i for i in missing-{blocked} if any(s <= y | {i} for s in supports)]
            assert live
            tested += 1
    checks = 0
    for n in range(5, 10):
        for r in range(2, 5):
            for ones in range(r, n):
                x = set(range(ones))
                sizes = Counter(len(set(s)-x) for s in combinations(range(n), r))
                assert sizes[1]*(ones-r+1) == sizes[0]*r*(n-ones)
                checks += 1
    return tested, checks


if __name__ == "__main__":
    print(dict(rounds()), thinning(), guard())
