"""Finite adverse cases for the placement review. Python standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, perm


def singletons():
    # For a=1 enumerate every possible common set of singleton columns.
    n, t = 16, 2
    words = tuple(map(frozenset, combinations(range(n), t)))
    best = 0
    for k in range(1, t+1):
        for c in combinations(range(n), k):
            count = sum(set(c) <= w for w in words)
            assert count == comb(n-k, t-k)
            best = max(best, k*count)
    assert F(best, t*len(words)) == F(1, n)
    # For larger sizes use the ratio of consecutive complete rectangle masses.
    for a in range(1, 10):
        m = 2**a
        t = a*m
        n = 4*t*m
        for k in range(1, t):
            assert (k+1)*(t-k) < k*(n-k)
    print("singleton test, maximum mass", F(best, 2*len(words)))


def collisions():
    # All possible nonzero differences between names share the same formula.
    for d in range(1, 7):
        h = 1 << d
        for diff in range(1, h):
            count = sum(((r or s) & diff).bit_count() % 2 == 0
                        for r, s in product(range(h), repeat=2))
            assert F(count, h*h) == F(h-1, 2*h)
    # Count all placements including the choice of decoy set.
    for a in range(1, 5):
        m = 2**a
        size = a*m*m
        n = 4*size
        placements = perm(n, size) << (n-size)
        h = 1 << (placements-1).bit_length()
        gate = F((2*h+2)//3, h)
        assert 1-gate <= F(1, 3)
        assert gate*F(h-1, 2*h) <= F(1, 3)
        if a == 1:
            print("smallest alphabet, placement count, name bits", placements,
                  h.bit_length()-1)


def placements():
    # All questions for one observer placement at a=1. Other supplier
    # placements can change D alone, the row order, or the planted positions.
    m, t, n = 2, 2, 16
    base = (tuple(range(4)), (1 << n)-16)
    others = (base, (base[0], base[1] ^ (1 << 4)),
              ((0, 1, 3, 2), base[1]), ((4, 5, 6, 7), 15))
    same = different = changed_hit = 0
    for k, word in product(others, product(range(m), repeat=t)):
        hits = sum(1 << k[0][m*i+word[i]] for i in range(t))
        assert not hits & k[1]
        for u, j in product(range(t), range(m)):
            pick = 1 << base[0][m*u+j]
            for mask in range(1 << (n-4)):
                z = (mask << 4) | pick
                if not z & hits:
                    continue
                assert (z & ~base[1]) == pick
                if k == base:
                    assert j == word[u]
                    same += 1
                else:
                    different += 1
                    changed_hit += (j != word[u])
                for signs in product((-1, 1), repeat=m):
                    target = signs[word[u]] if k == base else -1
                    # On an equality-test pass the observer lists positives.
                    listed = sum(1 << base[0][m*u+l] for l in range(m) if signs[l] == 1)
                    decoded = 1 if z & listed else -1
                    assert decoded == signs[j]
                    if k == base:
                        assert decoded == target
                    else:
                        assert target == -1
    assert same and different and changed_hit
    print("equal, different, different with changed index", same, different, changed_hit)


def two_columns():
    # Conditional on all other rows. The observer tells the signs and the
    # bucket. The two possible selected columns have opposite signs.
    for a in (1, 2, 3, 4):
        length = 3*a*(2**a)+1
        best = total = 0
        for i in range(length+1):
            for j in range(length+1):
                sets = comb(length, i)*comb(length, j)
                first, second = i*(length-j), j*(length-i)
                best += sets*max(first, second)
                total += sets*(first+second)
        assert total == 2 * length**2 * 4**(length-1)
        value = F(best, total)
        k = length-1
        assert value == F(1, 2) + F(comb(2*k, k)+comb(2*k, k-1), 2*4**k)
        if a == 1:
            assert value == F(1453, 2048) > F(2, 3)
        elif a == 2:
            assert value == F(86170069982383, 140737488355328) < F(2, 3)
        else:
            assert value < F(2, 3)
        print("candidate sites, best success", length, float(value))


def readers():
    # Restrict to two sites per block and two blocks. Other sites are
    # fixed absent. The average over masks at the other site is exact.
    marks = tuple(product((1, 2), (4, 8)))
    blocks = ((1, 2), (4, 8))
    tables = 0
    for bits in range(1 << 16):
        h = [(bits >> z & 1)*2-1 for z in range(16)]
        for j in (0, 1):
            i, b = blocks[j]
            left, right = blocks[1-j]
            for other in (0, left, right, left | right):
                y0, y1, y2, y3 = [h[other | z] for z in (0, i, b, i | b)]
                d1, d2 = y1+y3-y0-y2, y2+y3-y0-y1
                assert d1*d1 + d2*d2 <= 16
        tables += 1
    # A naive count that treats the real noise as independent of the marks
    # can underestimate probabilities by the full density factor.
    real = free = event_real = event_free = 0
    for pair in marks:
        for noise in range(16):
            legal = not (noise & (pair[0] | pair[1]))
            event = pair == marks[0] and not noise & (1 | 4)
            free += 1
            real += legal
            event_free += event
            event_real += (event and legal)
    assert F(event_real, real) == (2**2)*F(event_free, free)
    print("all Boolean reader tables, sharp density factor", tables, free//real)


def paired():
    # Check all completions of fixed other rows at three sizes. At a=1
    # exhaust all choices of the row and of the other row's injection.
    total = 0
    for a in (1, 2, 3):
        m = 1 << a
        t = a*m
        s = t-1+m
        count = m//2
        for u in (range(t) if a == 1 else (t//2,)):
            for start in (range(s) if a == 1 else (2,)):
                occupied = [tuple((start+2*i+k) % s for k in range(t-1))
                            for i in range(count)]
                free = [sorted(set(range(s))-set(row)) for row in occupied]
                assert all(len(block) == m for block in free)
                fixed = {(i, h, r) for i in range(count)
                         for h in range(2) for r in occupied[i]}
                # This table only sees the other rows and the test indices.
                query = {(i, ell, d): frozenset(
                            (i, d ^ (w >> ell & 1), r) for w, r in enumerate(free[i]))
                         for i, ell, d in product(range(count), range(a), range(2))}
                assert all(z.isdisjoint(fixed) and len(z) == m for z in query.values())
                for ranks in product(range(m), repeat=count):
                    marks = {(i, h, free[i][w])
                             for i, w in enumerate(ranks) for h in range(2)}
                    assert len(marks | fixed) == t*m
                    seen = set()
                    for i, ell, h in product(range(count), range(a), range(2)):
                        d = h ^ (ranks[i] >> ell & 1)
                        seen.add((i, ell, d))
                        z = query[i, ell, d]
                        assert z & marks == {(i, h, free[i][ranks[i]])}
                        assert len(z - (marks | fixed)) == m-1
                        assert (-1)**d * (-1)**h == (-1)**(ranks[i] >> ell & 1)
                        total += 1
                    assert seen == set(query)
    print("paired questions with exactly one marked site", total)


if __name__ == '__main__':
    singletons()
    collisions()
    placements()
    two_columns()
    readers()
    paired()
