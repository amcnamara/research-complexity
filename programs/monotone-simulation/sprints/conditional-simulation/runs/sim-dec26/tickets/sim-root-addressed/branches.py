"""Weighted cores and common residuals on small exact families."""
from collections import Counter
from itertools import combinations, product


def subsets(s, k):
    return map(frozenset, combinations(sorted(s), k))


def check_cores():
    total = interior = heavy = checks = 0
    for m, k, c in ((7, 3, 2), (11, 4, 3), (17, 4, 3), (11, 5, 4)):
        images = Counter()
        for a in product(range(m), repeat=c):
            y = frozenset(sum(b*i**j for j, b in enumerate(a)) % m
                          for i in range(1, k+1))
            if 2*len(y) >= k:
                images[y] += 1
        # A concrete law for minimal witnesses inside the sampled image.
        minimal = {x for x in images if not any(
            s in images for n in range((k+1)//2, len(x)) for s in subsets(x, n))}
        witnesses = Counter()
        for x, wt in images.items():
            for n in range((k+1)//2, len(x)+1):
                s = next((t for t in subsets(x, n) if t in minimal), None)
                if s is not None:
                    witnesses[s] += wt
                    break
        assert sum(images.values()) == sum(witnesses.values())
        for required in (frozenset(), *subsets(range(m), 1), *subsets(range(m), 2)):
            for parity in (None, 0, 1):
                freq = Counter()
                for s, wt in witnesses.items():
                    if required <= s and (parity is None or sum(s) % 2 == parity):
                        for j in range(min(c, len(s))+1):
                            for part in subsets(s, j):
                                freq[part] += wt
                if not freq:
                    continue
                # R = m/(2k). Compare unnormalized masses in integers.
                def score(t):
                    return freq[t] * m**len(t) * (2*k)**(c-len(t))
                d = max(freq, key=score)
                total += 1
                interior += 0 < len(d) < c
                if freq[frozenset()]**4 * 2**c >= m**(4*c):
                    heavy += 1
                    assert 4*len(d) <= c
                for t, n in freq.items():
                    assert n*m**len(t) <= m**c * k**len(t)
                    if d <= t:
                        size = len(t)-len(d)
                        assert n*m**size <= freq[d]*(2*k)**size
                        checks += 1
    return total, interior, heavy, checks


def all_controls():
    families = tests = distinct = identities = 0
    for m in range(1, 5):
        data = list(range(1 << m))
        full = data[-1]
        for table in range(1 << len(data)):
            f = [bool((table >> x) & 1) for x in data]
            if any(f[x] and not f[x | (1 << i)] for x in data for i in range(m)):
                continue
            families += 1
            def head(x, mask):
                # All absences required on truthful signs. Each
                # contradiction on a no word forces a false positive.
                return (f[x] and (x | mask) == full) or bool(x & mask)
            for d in range(1, m+1):
                for x in data:
                    u = m - x.bit_count() + (0 if f[x] else d)
                    addr = min(m+d-1, u)
                    mask = 0
                    for i in range(m):
                        z = x & ~(1 << i)
                        s = z.bit_count()+addr
                        bit = s > m+d-1 or (s >= m and f[z])
                        mask |= int(bit) << i
                    assert head(x, mask) == f[x]
                    tests += 1
                    if f[x] and all(not f[x ^ (1 << i)] for i in range(m)
                                    if x & (1 << i)):
                        j = full ^ x
                        assert j & mask == j and head(x, j)
                        distinct += 1
                        for y in data:
                            fixed = y & ~j
                            assert all(fixed & ~(1 << i) == fixed
                                       for i in range(m) if j >> i & 1)
                            assert not head(fixed, j) or f[fixed]
                            identities += 1
    return families, tests, distinct, identities


if __name__ == "__main__":
    print("events, interior cores, heavy events, conditional checks", check_cores())
    print("functions, diagonals, minimal rows, common fixed points", all_controls())
