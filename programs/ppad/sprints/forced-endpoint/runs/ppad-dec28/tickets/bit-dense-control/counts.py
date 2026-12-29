"""Count distinct padded prints, including permutations of the actual names."""
from collections import Counter
from fractions import Fraction
from itertools import product, permutations
from math import comb, perm


def rows(m):
    return sum(perm(m, j) * (1 << (1 << j)) for j in range(4))


def literal(m):
    """Return the multiplicity of each Boolean row function."""
    result = Counter()
    for j in range(4):
        for names in permutations(range(m), j):
            address = [sum((u >> i & 1) << (j-1-k) for k, i in enumerate(names))
                       for u in range(1 << m)]
            for table in range(1 << (1 << j)):
                result[tuple(table >> a & 1 for a in address)] += 1
    assert sum(result.values()) == rows(m)
    return result


def entry_counts(m, i, j, d):
    w, a, b, c = map(rows, (m, m-i, m-j, m-d))
    # S(0), S(t) equal or different. P(0)=P(t)=0, P(v) zero or one.
    return (w+a)//4, (w-a)//4, (w+a+b+c)//8, (w+a-b-c)//8


def local(m):
    stats = literal(m)
    tested = 0
    for t, v in permutations(range(1, 1 << m), 2):
        observed = Counter()  # keyed by the three values
        for f, count in stats.items():
            observed[f[0], f[t], f[v]] += count
        eq, diff, p0, p1 = entry_counts(m, t.bit_count(), v.bit_count(), (t ^ v).bit_count())
        for a, b in product(range(2), repeat=2):
            assert sum(observed[a, b, c] for c in range(2)) == (eq if a == b else diff)
        assert [observed[0, 0, c] for c in range(2)] == [p0, p1]
        tested += 1
    return tested


def exact(m):
    """All source-valid prints and those having a mutual second step."""
    w = rows(m)
    one = sum(comb(m, i) * (w//2)**m * ((w+rows(m-i))//4)**m
              for i in range(1, m+1))
    two = 0
    for i in range(1, m+1):
        for k in range(i+1):             # ones common to t and v
            for l in range(m-i+1):       # new ones in v
                j, d = k+l, i-k+l
                if j == 0 or d == 0:
                    continue
                eq, diff, p0, p1 = entry_counts(m, i, j, d)
                size = comb(m, i)*comb(i, k)*comb(m-i, l)
                mass = size * eq**(m-d) * diff**d * p0**(m-i) * p1**i
                assert 4**m * mass <= w**(2*m)
                two += mass
    return one, two


def omissions(m):
    """Keep P(0)=0 on omitted coordinates. Test all sets for small m."""
    words = range(1, 1 << m)
    stats = literal(m) if m <= 3 else None
    w = rows(m)
    tested = 0
    for omitted in range(1 << m):
        r = omitted.bit_count()
        mass = Counter()
        for t, v in permutations(words, 2):
            key = t.bit_count(), v.bit_count(), (t ^ v).bit_count()
            eq, diff, p0, p1 = entry_counts(m, *key)
            s = p = 1
            for k in range(m):
                x, y = (t >> k) & 1, (v >> k) & 1
                if omitted >> k & 1:
                    a, b = w, w//2
                else:
                    a, b = (eq if x == y else diff), (p1 if x else p0)
                    if stats is not None:
                        assert a == sum(n for f, n in stats.items() if (f[0], f[t]) == (x, y))
                        assert b == sum(n for f, n in stats.items() if (f[0], f[t], f[v]) == (0, 0, x))
                s *= a
                p *= b
            mass[key] += s*p
        assert len(mass) <= (m+1)**3
        assert all(4**m * num <= 8**r * w**(2*m) for num in mass.values())
        tested += len(mass)
    return tested


def direct(m):
    # Coordinate 0 (the low bit in these integers) is the colour.
    stats = literal(m)
    maps = Counter()
    for selected in product(stats, repeat=m):
        weight = 1
        for f in selected:
            weight *= stats[f]
        outputs = tuple(sum(f[u] << i for i, f in enumerate(selected)) for u in range(1 << m))
        maps[outputs] += weight
    assert sum(maps.values()) == rows(m)**m
    one = two = hit = 0
    colours = [0, 0]
    for s, ns in maps.items():
        t = s[0]
        if not t:
            continue
        for p, np in maps.items():
            if p[0] or p[t]:
                continue
            weight = ns*np
            one += weight
            second = p[s[t]] == t
            two += weight * second
            tails = {u for u in range(1 << m) if p[s[u]] == u}
            ends = (tails ^ {s[u] for u in tails}) - {0}
            bits = {v & 1 for v in ends}
            assert bits
            if len(bits) == 1:
                b = bits.pop()
                colours[b] += weight
                if b != t & 1:
                    assert second
                    hit += weight
    assert (one, two) == exact(m)
    print(f'm={m}: valid {one}, second {two}, promised {colours}, disagreements {hit}')


if __name__ == '__main__':
    print('Row triples by address:', sum(local(m) for m in range(2, 5)))
    print('Omitted sets by joint type:', sum(omissions(m) for m in range(2, 7)))
    for m in [1, 2]:
        direct(m)
    for m in [4, 8, 16, 32, 64]:
        one, two = exact(m)
        print(f'm={m}: second given valid {float(Fraction(two, one)):.6g}')
