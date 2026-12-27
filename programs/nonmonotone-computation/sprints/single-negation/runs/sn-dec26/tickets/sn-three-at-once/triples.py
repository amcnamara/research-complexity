"""Exact triple test, with bit-parallel guard tables for four inputs."""

from itertools import combinations, permutations
from math import comb


def positions(n):
    return [1 << i for i in range(n)]


def masks(bits, k):
    return [sum(t) for t in combinations(bits, k)]


def image(A, D, x, E, a, b, low):
    # Bits encode the *output* of the simultaneous replacement test.
    y = x & ~E
    todo = E
    while todo:
        j = todo & -todo
        todo ^= j
        if low:
            s = A(x | a) if j == a else A(x | a | b) if j == b else D(x & ~j)
        else:
            s = D(x & ~a) if j == a else D(x & ~(a | b)) if j == b else A(x | j)
        if not s:
            y |= j
    return y


def increasing_tables(n):
    words = range(1 << n)
    edges = [(x, x | j) for x in words for j in positions(n) if not x & j]
    return {f for f in range(1 << len(words))
            if all(((f >> x) & 1) <= ((f >> y) & 1) for x, y in edges)}


def exhaustive():
    n = 4
    pos = positions(n)
    words = range(1 << n)
    fs = increasing_tables(n)
    assert len(fs) == 168
    guard = [sum(1 << j for j, g in enumerate(fs) if (g >> x) & 1)
             for x in words]
    cases = checks = 0
    order = list(permutations(pos, 2))
    for u in fs:
        for v in fs:
            if u & ~v:
                continue
            good = sum(1 << j for j, g in enumerate(fs) if (u | (v & ~g)) in fs)
            cases += good.bit_count()
            for x in words:
                if not ((v & ~u) >> x) & 1:
                    continue
                for E in masks(pos, 3):
                    for low in (True, False):
                        guaranteed = good & (~guard[x] if low else guard[x])
                        extra = good ^ guaranteed
                        hit = 0
                        tested = E & (x if low else ~x)
                        for a, b in order:
                            y = image(lambda z: (u >> z) & 1, lambda z: (v >> z) & 1,
                                      x, E, a, b, low)
                            wrong = (guard[x] ^ guard[y]) & good
                            assert not (wrong & guaranteed)
                            r = tested.bit_count()
                            event = (r == 0 or (r == 1 and not (b & tested))
                                     or (r == 2 and a & tested)
                                     or (r == 3 and a & tested and b & tested))
                            if event:
                                assert not (wrong & extra)
                                hit += 1
                            checks += good.bit_count()
                        assert hit >= 6
    print(cases, "compatible sources,", checks, "four-bit tests")


def tight(m):
    tags = positions(m)
    mask, h, l = (1 << m)-1, 1 << m, 1 << (m+1)
    all_bits = tags + [h, l]

    def A(x):
        z = (x & mask).bit_count()
        return (x & h and x & l) or (x & h and z >= 4) or (x & l and z >= m-1)

    def D(x):
        z = (x & mask).bit_count()
        return (x & h and x & l) or (x & h and z >= 2) or (x & l and z >= m-3)

    def G(x):
        z = (x & mask).bit_count()
        return bool((x & h and z >= 2) or (x & l and z >= m-1))

    tests = 0
    for E in masks(tags, 3):
        for x in (h | E, l | (mask ^ E)):
            assert not A(x) and D(x)
            for low in (True, False):
                hits = 0
                for a, b in permutations(all_bits, 2):
                    y = image(A, D, x, E, a, b, low)
                    ok = G(x) == G(y)
                    assert ok == (low != G(x) or bool((a & E) and (b & E)))
                    hits += ok
                    tests += 1
                assert hits == (6 if low == G(x) else (m+2)*(m+1))
    return tests


def event_counts(n):
    # The four sufficient counts among ordered pairs for (2).
    assert min(6, 2*(n-1), (n-1)**2, n*(n-1)) == 6
    for k in range(2, min(13, n//2+1)+1):
        for r in range(1, k+1):
            assert r*comb(n, k-1) >= k*comb(n, r-1)


if __name__ == "__main__":
    exhaustive()
    print(sum(tight(m) for m in range(4, 15)), "tests on the two-control family")
    for n in range(4, 2049):
        event_counts(n)
    print("event counts through 2048")
