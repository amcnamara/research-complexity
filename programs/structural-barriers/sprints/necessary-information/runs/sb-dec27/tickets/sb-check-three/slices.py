"""Finite control for redraws on a nonproduct color class. Python 3.10+."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product


def inspect_space(words):
    # Three active rows, four labels (0 is a repeated pair), binary outputs.
    # With a singleton S, every diagonal must belong to the zero fiber.
    # This only checks the embedding and is not an instance at the large N.
    def columns(x):
        for v in range(3):
            for j in range(4):
                yield x[v] | ((words[0][v] << j) if j else 0)

    def restrict(cols, u):
        # All 8 units outside row u, then 3 differences inside the row.
        i = 4*u
        return cols[:i]+cols[i+4:] + tuple(cols[i] ^ cols[i+j] for j in (1, 2, 3))

    images = {}
    for x in words:
        cols = tuple(columns(x))
        for j in range(4):
            assert tuple((cols[4*v+j] >> j) & 1 for v in range(3)) in words
        for u in range(3):
            images[x, u] = restrict(cols, u)
    for x, z, u in product(words, words, range(3)):
        assert (images[x, u] == images[z, u]) == all(
            x[v] == z[v] or v == u for v in range(3))
    return images


def check(words):
    images = inspect_space(words)
    groups = defaultdict(list)
    for (x, u), w in images.items():
        groups[u, w].append(x)
    keys = {x: [(u, images[x, u]) for u in range(3)] for x in words}
    edges = [(x, y) for x in words for y in keys[x]]
    # Each pair (word, original view) has the same mass. The fresh view is
    # selected independently given x. Redraw from that view's completions.
    same = hit = Q()
    for x, y in edges:
        for v in keys[x]:
            options = groups[v]
            prob = Q(1, len(edges)*3*len(options))
            for z in options:
                same += prob * (z == x)
                hit += prob * (y in keys[z])
    assert same == Q(len(groups), len(edges))
    assert hit == Q(1, 3) + Q(2, 3)*same

    # Check every possible single label cell. Maximize its weighted score
    # separately at each view, then test that rule and its complement.
    best = {}
    for mask in range(16):
        f = {x: (mask >> i) & 1 for i, x in enumerate(words)}
        r = {y: Q(sum(f[x] for x in group), len(group)) for y, group in groups.items()}
        g = {x: sum(r[y] for y in keys[x])/3 for x in words}
        gain = {y: sum(24*f[x] - 32*g[x] for x in group)
                for y, group in groups.items()}
        for flip in (0, 1):
            d = {y: int(gain[y] > 0) ^ flip for y in groups}
            a = Q(sum(d[y]*f[x] for x, y in edges), len(edges))
            b = sum(d[y]*g[x] for x, y in edges)/len(edges)
            loss = sum((2*f[x]+4*r[y]-8*g[x]+1-2*d[y])**2
                       for x, y in edges)/len(edges)
            assert 24*a-32*b+loss == 1
            if not flip:
                best[mask] = 24*a-32*b
                assert best[mask] <= 1
    # No linearity restriction on the sender or the decoder.
    peak = 0
    for mapping in product(range(4), repeat=4):
        cells = [0]*4
        for i, m in enumerate(mapping):
            cells[m] |= 1 << i
        peak = max(peak, sum(best[mask] for mask in cells))
    assert peak <= 4
    return same, peak


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    controls = [check(a) for a in combinations(product(range(2), repeat=3), 4)]
    assert len(controls) == 70
    assert max(x for x, _ in controls) == 1
    print("Balanced colorings, restriction comparisons, sender maps:",
          len(controls), len(controls)*4*4*3, len(controls)*4**4)
    print("Different redraw stay probabilities:", sorted({x for x, _ in controls}))
    print("Largest scaled score:", max(s for _, s in controls))
    coincidence = Q(1, 128) + Q(127, 128)*Q(1, 128)
    threshold = 24*Q(2, 3) - 32*(Q(1, 3) + Q(2, 3)*coincidence)
    assert threshold == 5 + Q(1, 768)
    print("Required scaled score when both probabilities are at most 1/128:", threshold)
