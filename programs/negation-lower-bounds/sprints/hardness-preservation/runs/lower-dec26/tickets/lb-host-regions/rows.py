"""Finite checks for forced positions, arbitrary labels, and local conditioning."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb
from random import Random


def bits(word):
    return [1 << i for i in range(word.bit_length()) if word >> i & 1]


@lru_cache(None)
def layer(word, k):
    return tuple(map(sum, combinations(bits(word), k)))


def subsets(word):
    for j in range(word.bit_count() + 1):
        yield from layer(word, j)


def blocked_map(labels, domain):
    @lru_cache(None)
    def blocked(x, free):
        return sum(i for i in bits(domain ^ free)
                   if all(labels[(x ^ i) ^ z] != labels[x] for z in subsets(free)))
    return blocked


def moments():
    rng = Random(901)
    counts = Counter()
    for h in (3, 4, 5):
        full = (1 << h) - 1
        r = (h+1)//2
        orders = list(permutations(bits(full), r))
        for t in range(256 if h == 3 else 12):
            labels = [(t >> x) & 1 if h == 3 else rng.randrange(3)
                      for x in range(1 << h)]
            blocked = blocked_map(labels, full)
            forward = Counter()
            for order in orders:
                reverse = Counter()
                for x, color in enumerate(labels):
                    free = forced = 0
                    for i in order:
                        before = blocked(x, free)
                        forced += bool(i & before)
                        free |= i
                        assert not blocked(x, free) & ~before
                    # Compute the same count by looking at other strings
                    # of the same color at each node of the reverse tree.
                    possible = [y for y, lab in enumerate(labels)
                                if lab == color and not (x ^ y) & ~free]
                    unary = 0
                    for i in reversed(order):
                        branch = [y for y in possible if not (x ^ y) & i]
                        unary += len(branch) == len(possible)
                        possible = branch
                    assert possible == [x] and unary == forced
                    counts["paths"] += 1
                    f = blocked(x, free).bit_count()
                    for a in range(1, f+1):
                        forward[x, a] += 7**forced * 8**(r-forced)
                    for p in (1, 3, 4, 7):
                        mass = p**x.bit_count() * (8-p)**(h-x.bit_count())
                        reverse[p, color] += mass * 8**forced * 7**(r-forced)
                for v in reverse.values():
                    assert v <= 8**h * 7**r
                    counts["reverse"] += 1
            for x in range(full+1):
                for a in range(1, h+1):
                    assert forward[x, a] * h**r <= len(orders) * (8*h-a)**r
                    counts["forward"] += 1
    return dict(counts)


def local():
    # The choice of T depends on both P and S. S is a uniform 2-set,
    # with inclusion bound (2/n)^t. Try all possible extra witness bits.
    n = 6
    full = (1 << n)-1
    images = layer(full, 2)
    counts = Counter()
    mass = Counter()
    for pool in subsets(full):
        for image in images:
            eligible = image & ~pool
            if not eligible:
                continue
            t = eligible if (image ^ pool).bit_count() % 2 else eligible & -eligible
            d = pool | t
            assert pool == d ^ t
            mass[d, t] += 9**(n-pool.bit_count())
    for (d, t), v in mass.items():
        j = t.bit_count()
        assert v * n**j <= 9**(n-d.bit_count()) * len(images) * (9*2)**j
        counts["reweighted"] += 1
    rng = Random(881)
    for d, t in mass:
        h = d.bit_count()
        if h < 4:
            continue
        s = h//2
        words = layer(d, s)
        for label in (lambda x: (x & 7).bit_count(), lambda x: rng.randrange(3)):
            labels = {x: label(x) if x.bit_count() == s else None for x in subsets(d)}
            for fixed in (0, d & -d, d & 0b010101):
                live = d ^ fixed
                if not t & live or live.bit_count() < 2:
                    continue
                blocked = blocked_map(labels, live)
                width = live.bit_count()
                r = width//2
                for extra in subsets(d ^ t):
                    w = t | extra
                    z = w.bit_count()
                    q = (w & live).bit_count()
                    if z > s or q > width-r:
                        continue
                    placed = [x for x in words if w & x == w]
                    clear = [a for a in layer(live, r) if not a & w]
                    assert len(placed) == comb(h-z, s-z)
                    assert len(clear) == comb(width-q, r)
                    assert len(placed)*len(clear)*64**z >= len(words)*comb(width, r)
                    for x in placed:
                        moves = [y for y in words if labels[x] == labels[y]
                                 and not (x ^ y) & fixed and (w & ~y) in bits(t & live)]
                        for a in clear:
                            b = blocked(x, a)
                            assert not b & (a | fixed)
                            if (t & live) & ~b:
                                assert any(not (x ^ y) & ~(a | (w & ~y)) for y in moves)
                                counts["moves"] += 1
                            if not moves:
                                assert t & b == t & live
                                counts["forced"] += 1
                            if fixed:
                                counts["public"] += 1
                            counts["triples"] += 1
    return dict(counts)


if __name__ == "__main__":
    print(moments(), local())
