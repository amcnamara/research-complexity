"""Combinatorial tests of the compressed image guards and one-mark check.
These count sign patterns and transitions of ranks, not input systems.
"""
from itertools import combinations, product


def joins():
    # Mark (0,...,0,1), vectors (x, parity(x)).
    totals = collapsed = ready = 0
    for e in range(1, 11):
        for delta in range(1, 1 << e):
            a = 0 if delta.bit_count() % 2 else (delta & -delta)
            b = a ^ delta
            assert (a & b) == 0
            assert (a.bit_count() | b.bit_count()) & 1
            totals += 1
    for e in (1, 2, 3, 4):
        for rows in product(range(1 << e), repeat=e-1):
            occupied = {}
            for x in range(1 << e):
                key = tuple((x & r).bit_count() & 1 for r in rows)
                v = x | ((x.bit_count() & 1) << e)
                first, second = occupied.get(key, ((1 << (e+1)) - 1, 0))
                occupied[key] = (first & v, second | v)
            assert any(not (common & ((1 << e)-1)) and union >> e
                       for common, union in occupied.values())
            collapsed += 1
    # If the missing parity direction itself is charged as an additional
    # linear test, every member of the merged row has the wrong bit.
    for e in range(1, 9):
        for x in range(1 << e):
            v = x | ((x.bit_count() & 1) << e)
            assert v.bit_count() % 2 == 0
            ready += 1
    return totals, collapsed, ready


def slots():
    cases = admitted = rejected = 0
    for g, d, p in product(range(1, 8), range(5), range(10)):
        for rho in range(p+1):
            for exists, rises in ((0, 0), (1, 0), (1, 1)):
                buckets = {}
                for w in range(max(0, p-g+1), p+1):
                    for r in range(max(0, rho-p+w), min(w, rho+d)+1):
                        for inc, step in ((0, 0), (1, 0), (1, 1)):
                            if inc > exists or (inc and not step and rises):
                                continue
                            p1, rho1, w1, r1 = p+exists, rho+rises, w+inc, r+step
                            if p1-w1 >= g:
                                continue
                            cases += 1
                            key = w1 % (g+1), r1 % (g+d+2)
                            assert buckets.setdefault(key, (w1, r1)) == (w1, r1)
                            assert rho1 <= r1+p1-w1 and r1 <= rho1+d+1
                            if r1 > rho1+d:
                                rejected += 1
                            else:
                                admitted += 1
                assert (p+exists, rho+rises) in buckets.values()
    return cases, admitted, rejected


def repair():
    legal = spurious = 0
    for b in (3, 5, 7, 9):
        half = b//2
        small = [set(X) for s in range(half+1) for X in combinations(range(b), s)]
        for k, j in product(small, repeat=2):
            assert max(len(k), len(j)) <= half
            spurious += len(k | j) > half
            legal += 1
        for bad in range(b+1):
            for trials in range(1, 16, 2):
                for corrupt in range(trials+1):
                    positives = corrupt if bad > half else 0
                    assert (positives > trials//2) == (bad > half and corrupt > trials//2)
    return legal, spurious


def replace_key():
    # Pairs of nonzero endpoint differences of independent transformed keys.
    count = 0
    for q in range(1, 8):
        for j in range(q+1):
            mixed = 0
            for left, right in product(range(1, 1 << q), repeat=2):
                mixed += left >> j == 0 and right % (1 << j) == 0
                count += 1
            assert mixed == ((1 << j)-1)*((1 << (q-j))-1)
            assert mixed * (1 << q) <= ((1 << q)-1)**2
    return count


def padding():
    ncases = max_null = 0
    for n in range(16, 71):
        for g in range(2, min(18, n)+1):
            for x in range(n+1):
                zeros = n-g*(x//g)
                for rho in {0, x, x//2}:
                    ncases += 1
                    assert n <= x+zeros < n+g
                    assert x+zeros-rho == zeros+(x-rho)
                    assert (rho == 0) or (x >= rho and zeros <= n)
                    max_null += x+zeros-rho > 7*g
    assert max_null
    return ncases, max_null


if __name__ == "__main__":
    print("hidden differences, all shorter linear maps, parity records", joins())
    print("before guard, admissible, forced out", slots())
    print("per-list votes and swapped vote failures", repair())
    print("mixed keys", replace_key())
    print("padding cases, beyond nullity ceiling", padding())
