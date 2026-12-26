"""Finite checks for the one-layer endpoint obstruction and lift controls."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod


def all_pairings(items):
    if not items:
        yield ()
        return
    for j in range(1, len(items)):
        for tail in all_pairings(items[1:j] + items[j+1:]):
            yield ((items[0], items[j]),) + tail


def measure(r, side):
    # All splits of this size are equivalent under permutation of the pool.
    prefix_count = Counter()
    total = mass = 0
    a = r//3
    for pairing in all_pairings(tuple(range(2*r))):
        cross = sum((u < side) != (v < side) for u, v in pairing)
        mass += 1 << (r-cross)
        total += 1
        # all_pairings exposes the least remaining element. During the first
        # a steps at least one label of the initial segment remains.
        word = ()
        for u, v in pairing[:a]:
            assert u < side
            prefix_count[word] += 1
            word += (v >= side,)
        prefix_count[word] += 1
    assert total == prod(range(1, 2*r, 2))
    for word, cnt in prefix_count.items():
        if len(word) < a:
            assert cnt <= 6*prefix_count[word + (True,)]
    assert mass * 12**a <= total * 2**r * 11**a
    return total


def rectangles():
    tests = 0
    for r in range(1, 5):
        for split in product((False, True), repeat=2*r):
            if not 2*r <= 3*sum(split) <= 4*r:
                continue
            # By relabeling, use consecutive pairs. Each orientation is one per pair.
            cross = [i for i in range(r) if split[2*i] != split[2*i+1]]
            words = [tuple(j == a[i] for i in range(r) for j in (0, 1))
                     for a in product((0, 1), repeat=r)]
            selected = {x: sum(a and s for a, s in zip(x, split)) for x in words}
            for x in words:
                compatible = 0
                for y in words:
                    if selected[x] != selected[y]:
                        continue
                    mixed = tuple(a if s else b for a, b, s in zip(x, y, split))
                    assert sum(mixed) == r
                    yes = all(mixed[i] or mixed[i+1] for i in range(0, 2*r, 2))
                    assert yes == all(x[2*i] == y[2*i] for i in cross)
                    compatible += yes
                    tests += 1
                assert compatible <= 2**(r-len(cross))
    return tests


def graphs():
    total = 0
    v = 12
    k = 6
    w = comb(v, 2)//2
    subsets = [list(combinations(K, 2)) for K in combinations(range(v), k)]
    for r in (2, 3):
        core = tuple(range(k-r))
        leaves = tuple(range(k-r, k+r))
        spare = list(product(core, range(k+r, v)))
        for pairs in all_pairings(leaves):
            for pattern in range(3):
                centers = [core[(i*pattern) % len(core)] for i in range(2*r)]
                links = list(zip(centers, leaves))
                base = set(combinations(core, 2))
                base.update(set(product(core, leaves)) - set(links))
                base.update(set(combinations(leaves, 2)) - set(pairs))
                extra = w - r - len(base)
                assert 0 <= extra <= len(spare)
                base.update(spare[:extra])
                for chosen in combinations(links, r):
                    graph = base.union(chosen)
                    assert len(graph) == w
                    present = {leaf for _, leaf in chosen}
                    expected = all(u in present or vtx in present for u, vtx in pairs)
                    observed = any(all(e in graph for e in K) for K in subsets)
                    assert observed == expected
                    total += 1
    for v in range(200, 2001):
        k = (v+1)//2
        r = v//100
        n = comb(v, 2)
        assert k-r >= 2*r
        assert 3*comb(k+r, 2) < n
        assert 3*((v-k-r)*(k-r) + comb(k-r, 2)) > 2*n
    return total


def block_lift():
    # The product and block tests with an arbitrary increasing external port.
    count = 0
    for n in (1, 2, 3):
        all_high = (1 << n)-1
        words = range(1 << n)
        for truth in range(1 << (1 << n)):
            port = lambda x: (truth >> x) & 1
            if any(port(x) > port(y) for x in words for y in words if x & y == x):
                continue
            for x in words:
                for w in range(n+1):
                    block = singleton = False
                    for t in words:
                        y = x & ~t
                        if y.bit_count() >= w and port(y):
                            block |= bool(y or t == all_high)
                            singleton |= (y | t) == all_high
                    assert block == singleton == (port(x) and x.bit_count() >= w)
                    count += 1
    return count


if __name__ == "__main__":
    print("pairing/split-size cases", sum(
        measure(r, side) for r in range(1, 7)
        for side in range(2*r+1) if 2*r <= 3*side <= 4*r))
    print("crosses at equal side count", rectangles())
    print("central graphs", graphs(), "and 1801 budget checks")
    print("block-lift inputs", block_lift())
