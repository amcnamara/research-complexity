"""Finite checks of helper elimination, ordered tail, prefix repair and scales."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from random import Random


def cube(*pieces):
    return frozenset().union(*pieces)


def star(j, m):
    return frozenset((j, k) for k in range(m) if j != k)


def record(j):
    return star(j, j)


def boards(n):
    pairs = list(combinations(range(n), 2))
    for bits in range(1 << len(pairs)):
        yield frozenset((v, u) if (bits >> i) & 1 else (u, v)
                        for i, (u, v) in enumerate(pairs))


def extend(n, m, j):
    """Partition a prefix star using additional comparison literals."""
    assert j < m
    yield star(j, n)
    for h in range(m, n):
        for k in range(h):
            if k == j:
                continue
            w = cube(star(j, h), [(h, j), (k, h)], record_from(h, k))
            assert {(h, j), (j, k), (k, h)} <= w
            assert not any((v, u) in w for u, v in w)
            yield w


def record_from(h, k):
    return {(h, a) for a in range(k)}


def check_record(n):
    slices = [list(extend(n, j+1, j)) for j in range(n)]
    assert len({w for s in slices for w in s}) == sum(map(len, slices))
    assert sum(map(len, slices)) == n + 2*comb(n, 3)
    early = {(m, j): list(extend(n, m, j))
             for m in range(2, n+1) for j in range(m)}
    off = 0
    count = 0
    repairs = 0
    for x in boards(n):
        count += 1
        j = max(i for i in range(n) if record(i) <= x)
        totals = [sum(w <= x for w in s) for s in slices]
        assert totals[j] == 1 and 0 in totals
        off += sum(v == 0 for v in totals)
        # No later record is the only branch in which prefix columns are used.
        for m in range(max(2, j+1), n+1):
            for v in range(m):
                assert sum(w <= x for w in early[m, v]) == int(star(v, m) <= x)
                repairs += 1
    return count, repairs, off


def test_product():
    # Raw 4-vertex columns. Use stars only on winning inputs, triangle
    # terms with an arbitrary signed correction on the complementary slice.
    n = 4
    a = [(star(i, n), 1) for i in range(n)]
    b = []
    for x in boards(n):
        if any(w <= x for w, _ in a):
            continue
        assert any({(i, j), (j, k), (k, i)} <= x
                   for i, j, k in product(range(n), repeat=3))
        b.append((x, 1))
    b.extend((w, -7) for w, _ in a)
    merged = {}
    for w, c in a+b+[(cube(v, w), -d*c) for v, d in a for w, c in b]:
        if not any((i, j) in w for j, i in w):
            merged[w] = merged.get(w, 0) + c
    assert len(merged) <= (1+len(a))*(1+len(b))-1
    assert sum(map(abs, merged.values())) <= (1+len(a))*(1+sum(abs(c) for _, c in b))-1
    for x in boards(n):
        assert sum(c for w, c in merged.items() if w <= x) == 1
        if any(w <= x for w, _ in a):
            assert abs((1-F(2, 3))*(1+7)) > 1
    return len(merged)


def tail_tests():
    rng = Random(1072)
    n = 7
    pairs = list(combinations(range(n), 2))
    tested = 0
    for g in range(1, 5):
        for _ in range(30):
            tests = [frozenset(rng.choice((e, e[::-1])) for e in
                               rng.sample(pairs, rng.randrange(0, 14))) for _ in range(g)]
            free, tail = set(range(n)), []
            for c in tests:
                edge = next(((u, v) for u, v in c if {u, v} <= free), None)
                if edge:
                    free.remove(edge[0])
                    tail.insert(0, edge[0])
            while len(tail) < g:
                tail.insert(0, free.pop())
            block = sorted(free)
            fixed = cube(product(free, tail), combinations(tail, 2))
            for x in boards(n-g):
                inside = {(block[i], block[j]) for i, j in x}
                y = cube(inside, fixed)
                assert all((c <= y) == (c <= fixed) for c in tests)
                assert all((star(i, n) <= y) == (i in free and
                            all((i, j) in inside for j in free-{i})) for i in range(n))
                tested += 1
    return tested


def scales():
    endpoints = 0
    H = F()
    for n in range(1, 513):
        H += F(1, n)
        if n < 3:
            continue
        D = 1728*(n*n+1)
        lo, hi = D//432, int(2*D*(1+2*H/3))
        J = (hi//lo).bit_length()-1
        assert D//216//8 >= n*n+1
        total = F(0)
        for j in range(J+1):
            left = lo << j
            c = F(2, 3*left)
            total += c
            for Z in [left, min(2*left-1, hi)]:
                assert (Z//lo).bit_length()-1 == j
                assert F(2, 3) <= c*Z < F(4, 3)
                endpoints += 1
        assert total*D < 576
    return endpoints


if __name__ == "__main__":
    print("boards, star repairs, zero off-graph counts by n",
          [check_record(n) for n in range(3, 7)])
    print("product, ordered tail completions, scale endpoints",
          test_product(), tail_tests(), scales())
