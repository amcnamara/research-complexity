"""Identity checks for midpoint comparisons, paired slots and prefix erasure."""
from itertools import combinations, product
from math import comb


def cuts(n):
    end = 1 << n
    count = 0
    rows = [list(z for z in range(end) if z & x == x) for x in range(end)]
    for x, y in product(range(end), repeat=2):
        d = y.bit_count()-x.bit_count()
        if d < 0 or (x & ~y).bit_count() != 1:
            continue
        W = y & ~x
        for u, inv_v in product(rows[x], rows[end-1-y]):
            v = end-1-inv_v
            b = (u & ~v).bit_count()
            c = max(0, v.bit_count()-u.bit_count())
            p, q = u & ~x, y & ~v
            assert p.bit_count()+q.bit_count() <= d+b
            assert W & ~(p | q) == v & ~u
            assert (W & ~(p | q)).bit_count() <= b+c
            r = max(0, (d+2-b-c)//2)
            assert max((W & p).bit_count(), (W & q).bit_count()) >= r
            count += 1
    return count


def panels(m, g):
    assert (m-g) % 2 == 0
    k = (m-g)//2
    vs = set(range(m))
    left = {frozenset(x): 0 for x in combinations(vs, k)}
    right = {frozenset(x): 0 for x in combinations(vs, k+g)}
    for x in left:
        for extra in combinations(vs-set(x), g):
            y = x.union(extra)
            assert len(y-x) == g
            # The first component changes from a cycle to a path.
            assert (3*m-1+2*m+len(y))-(3*m+2*m+len(x)) == g-1
            left[x] += 1
            right[y] += 1
    assert set(left.values()) == set(right.values()) == {comb(k+g, g)}
    return sum(left.values())


def erase(x, g, keep):
    if keep:
        return x
    for _ in range(g):
        x &= x-1
    return x


def losses(n):
    count = tight = 0
    for g in range(n):
        largest = 0
        for x in range(1 << n):
            for i in range(n):
                if x >> i & 1:
                    continue
                y = x | 1 << i
                for a, b in ((False, False), (False, True), (True, True)):
                    u, v = erase(x, g, a), erase(y, g, b)
                    assert u & ~v == 0
                    largest = max(largest, (v & ~u).bit_count())
                    assert (v & ~u).bit_count() <= g+1
                    count += 1
        tight += largest == g+1
    assert tight == n
    return count


if __name__ == "__main__":
    print("close pairs with both proposals:", sum(cuts(n) for n in range(2, 8)))
    print("slot incidences:", sum(panels(m, g) for m in range(4, 12)
                                 for g in range(2, m) if (m-g) % 2 == 0))
    print("ordered erasure cases:", sum(losses(n) for n in range(1, 11)))
