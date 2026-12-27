"""Check the local cover, the exact intersection count, and the coloring control."""
from itertools import combinations, product
from math import ceil, comb, log2


def sets(n, d):
    return {sum(1 << i for i in a) for a in combinations(range(n), d)}


def prefix(atoms, d):
    # Track both the union and the labels read more than once.
    levels = [{(0, 0)}] + [set() for _ in range(d)]
    for z in atoms:
        for j in range(d, 0, -1):
            levels[j].update((v | z, dup | (v & z)) for v, dup in levels[j-1])
    assert len(levels[d]) == comb(len(atoms), d)
    assert all(not dup for _, dup in levels[d])
    return {v for v, _ in levels[d]}


def local(n):
    # At a fixed pair we may use any subset of the intersection as our guess.
    for s, t in product(range(1 << n), repeat=2):
        a, b = s.bit_count(), t.bit_count()
        real = (s | t).bit_count()
        overlap = (s & t).bit_count()
        guesses = []
        for d in range(n + 1):
            guesses.extend(i for i in sets(n, d) if i & s & t == i)
            # Best sum minus credit attained by the rectangle at a = |s|.
            bill = min(a+b-i.bit_count() for i in guesses)
            assert bill >= real
            assert (bill == real) == (overlap <= d)
            for p in range(1, n+2):
                hit = any(b <= p-1+i.bit_count()-a for i in guesses)
                assert hit == (bill < p)
                assert not hit or real < p
                assert overlap > d or hit == (real < p)
    print("local", n, 4**n, "pairs, all thresholds and overlap allowances")


def identity(m, d):
    # Left XZ and right YZ thresholds.  Independent triples form the target.
    e = [1 << i for i in range(m)]
    left = prefix([x | (x << (2*m)) for x in e], d)
    right = prefix([(x << m) | (x << (2*m)) for x in e], d)
    triples = prefix([x | (x << m) | (x << (2*m)) for x in e], d)
    p = 3*d+1
    assert triples == {i | (i << m) | (i << (2*m)) for i in sets(m, d)}
    hits = set()
    for s, t in product(left, right):
        a, b = s >> (2*m), t >> (2*m)
        assert (s & t).bit_count() <= d
        u = s | t
        assert u.bit_count() == 3*d + (a & ~b).bit_count()
        assert (u.bit_count() < p) == (a == b)
        score = (u & (u >> m) & (u >> (2*m))).bit_count()
        assert (score >= d) == (a == b)
        if a == b:
            hits.add(u)
    assert hits == triples
    if m <= 5:
        high = prefix([1 << i for i in range(3*m)], p)
        assert all(u.bit_count() == p for u in high)
        mask = (1 << m)-1
        for v in range(1 << (3*m)):
            x, y, z = v & mask, (v >> m) & mask, v >> (2*m)
            f = (x & y & z).bit_count() >= d
            joint = (x & z).bit_count() >= d and (y & z).bit_count() >= d
            h = v.bit_count() >= p
            assert (h or f) == (h or joint)
    if d == ceil(log2(3*m)):
        print("logarithmic", 3*m, d, len(hits), "forced diagonal entries")


def colors(d):
    # Two disjoint d-subsets. Fold the second half onto the first.
    m = 2*d
    a = (1 << d)-1
    b = a << d

    def fold(v):
        return (v & a) | (v >> d)

    assert a != b and fold(a) == fold(b)
    assert fold(a).bit_count() == fold(b).bit_count() == d
    assert (a | b).bit_count() > d
    # Even injectivity on both entire sides doesn't remove the ambiguity
    # if X and Y have their own distinct private colors.
    assert 2*d + fold(a | b).bit_count() == 3*d
    assert 2*d + (a | b).bit_count() >= 3*d+1
    assert a in sets(m, d) and b in sets(m, d)


if __name__ == "__main__":
    for n in range(1, 7):
        local(n)
    for m in range(2, 11):
        for d in range(1, m):
            identity(m, d)
    for d in range(1, 8):
        colors(d)
