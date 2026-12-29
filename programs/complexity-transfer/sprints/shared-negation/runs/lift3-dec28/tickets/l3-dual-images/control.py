"""Four-column set version of the fixed-count control. Labels are lossless."""
from collections import Counter
from itertools import product

EX = (0, 1, 2, 4, 8)
stats = Counter()


def test(cols, T):
    def add(a, b):
        return {i ^ j for i in a for j in b}

    names = EX + cols + tuple(range(8))
    n = len(cols)
    val = [0]
    for A in cols:
        val += [x ^ A for x in val]
    total = T.bit_count()
    N = 1 << n
    full = set(range(N))
    real = {val[x] for x in full if x & T == x}
    accepted = set()
    for a in (2, 3, 4):
        if total < a:
            continue
        old = {0: {(j, R): {0, N} for j in EX for R in names}}
        for i, A in enumerate(cols):
            live = T & ((2 << i)-1)
            count = live.bit_count()
            new = {}
            for w in range(1+min(a, count)):
                if total-count < a-w:
                    continue
                actual = {(j, R): {x+z*N for x in full if x & live == x
                                    for z in (0, 1) if (val[x] ^ (z*j) ^ R) % (1 << w) == 0}
                          for j in EX for R in names}
                if not any(all(actual[k, R] for R in EX) for k in EX):
                    stats["outside one-bit auxiliary premise"] += 1
                    return
                tab = {idx: set(old.get(w, {}).get(idx, ())) for idx in actual}
                if T & (1 << i) and w-1 in old:
                    prev = old[w-1]
                    for (j, R), k, t, c in product(tab, EX, (0, 1), (0, 1)):
                        row = prev[k, R]
                        if t:
                            row = add(row, prev[k, A])
                        if c:
                            row = add(row, prev[k, j])
                        for x in row:
                            if x < N:
                                y = x | (t << i)
                                if not ((val[y] ^ (j*c) ^ R) & (1 << (w-1))):
                                    tab[j, R].add(y+c*N)
                for idx in actual:
                    assert tab[idx] <= actual[idx]
                    stats["checked fibers"] += 1
                    stats["partial fibers"] += tab[idx] != actual[idx]
                    if total == a:
                        assert tab[idx] == actual[idx]
                new[w] = tab
            old = new
        hits = {R for R in range(8) if any(x < N and val[x] == R for x in old[a][0, R])}
        assert hits <= real
        if total == a:
            assert hits == real
        accepted |= hits
    assert accepted == real
    stats["hits"] += len(accepted)
    stats["misses"] += 8-len(accepted)


if __name__ == "__main__":
    for cols in ((1, 1, 2, 4), (0, 1, 2, 4), (1, 2, 4, 3), (0, 0, 0, 0)):
        for mask in range(16):
            if mask.bit_count() >= 2:
                test(cols, mask)
    for name, count in sorted(stats.items()):
        assert count
        print(name, count)
    # Compare the displayed label exponents without using floating-point logs.
    from math import isqrt
    cases = 0
    for u in range(22, 201):
        for g in range(16, u-5):
            r = 1+isqrt(20*u-1)
            b = 7*g+r
            d, q = b+6, g+2*b+12
            assert d+2*q == 37*g+5*r+30
            f = 1+isqrt(40*u-1)
            q0 = g+2*f+12
            q1 = q0+(4*q0-1).bit_length()
            assert f+6+2*q0 == 2*g+5*f+30
            assert q1 <= 2*q0 and 64*q1 < 2**(q1-(g-1+2*f+6))
            assert f+6+q1 < d+2*q
            cases += 1
    print("exponent comparisons", cases)
