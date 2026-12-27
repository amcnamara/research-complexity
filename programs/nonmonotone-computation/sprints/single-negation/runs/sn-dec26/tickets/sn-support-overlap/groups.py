"""Finite checks of the grouping identity and the three-quota control."""
from collections import defaultdict
from itertools import combinations, product
from math import factorial

size = int.bit_count


def record(s, t, outside):
    return ((s | t) & outside, s & (outside | t), t & (outside | s))


def test_bills(n):
    words = range(1 << n)
    seen = set()
    for s, t, outside in product(words, repeat=3):
        e, a, b = record(s, t, outside)
        assert (a & ~e) == (b & ~e)
        assert (a & ~e) == (s & t & ~outside)
        assert (e & ~(a | b)) == 0
        assert size((s | t) & ~e) == size(s & ~a) + size(t & ~b) + size(a & ~e)
        assert 2 * size(e | a | b) <= size(e) + size(a) + size(b)
        seen.add((e, a, b))
    assert len(seen) == 5**n
    mixed = 0
    for e, a, b in product(words, repeat=3):
        if a & ~e != b & ~e:
            continue
        # May use an unrelated left and right proof. E can have unused labels.
        for s, t in product(words, repeat=2):
            assert size((s | t) & ~e) <= size(s & ~a) + size(t & ~b) + size(a & ~e)
            mixed += 1
    print(n, len(seen), "actual triples,", mixed, "mixed bills")


def quota(m):
    # Group i has the common m-bit block and its private m-bit block.
    t = 3*m//5
    private = (1 << m)-1
    common = [sum(1 << j for j in s) for s in combinations(range(m), t)]

    def part(a, i):
        return a | ((a ^ private) << (i*m))

    p = 11*m//5+1
    triples, minimal, edges = set(), set(), set()
    groups = defaultdict(lambda: (set(), set()))
    for x, y, z in product(common, repeat=3):
        s, u, o = part(x, 1), part(y, 2), part(z, 3)
        word = s | u | o
        assert size(word) < p and word not in minimal
        minimal.add(word)
        e, a, b = record(s, u, o)
        assert (a | b | e) <= private
        triples.add((e, a, b))
        edges.update([(0, e, a), (1, e, b)])
        l, r = groups[e, a & ~e]
        l.add(a)
        r.add(b)
    assert len(edges) == sum(len(l) + len(r) for l, r in groups.values())
    assert len(edges) <= 2*4**m
    combinations_seen = {(e, a, b) for (e, _), (l, r) in groups.items()
                         for a, b in product(l, r)}
    assert triples <= combinations_seen
    assert triples != combinations_seen
    assert all(a & ~e == b & ~e for e, a, b in combinations_seen)
    assert len(triples) >= factorial(m) // factorial(m//5)**5
    print(m, len(minimal), "minima,", len(triples), "triples,", len(edges),
          "edges,", len(groups), "groups,", len(combinations_seen-triples), "new joins")


def masks():
    signs = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    assert len({record(*v) for v in signs}) == len(signs)
    assert tuple(map(sum, zip(*signs))) == (3, 3, 3)
    for m in (5, 10, 50, 100, 150):
        lower = factorial(m) // factorial(m//5)**5
        assert lower * (m+1)**4 >= 5**m
        if m >= 100:
            assert lower > 2*4**m
        print(m, lower, "balanced masks vs", 2*4**m, "bound on two edge lists")


if __name__ == "__main__":
    for n in range(1, 5):
        test_bills(n)
    quota(5)
    masks()
