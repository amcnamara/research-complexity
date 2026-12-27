"""Small structural tests. No search for inner circuits or decision algorithms."""

from collections import Counter
from itertools import combinations, product
from math import comb, prod


def parts(mask):
    """All submasks, including zero."""
    sub = mask
    while True:
        yield sub
        if sub == 0:
            return
        sub = (sub - 1) & mask


def low(count):
    return (1 << count) - 1


def first(mask, count):
    chosen = 0
    for _ in range(count):
        assert mask
        bit = mask & -mask
        chosen |= bit
        mask ^= bit
    return chosen


def layer(B, mask):
    # Choose the matched positions and their common values before varying U.
    b, a = low(B // 2), mask.bit_count()
    k, j = (mask & b).bit_count(), a // 2
    outside = low(B) ^ mask
    match = first(outside & b, a - k) | first(outside & ~b, k)
    assert match.bit_count() == a
    fixed = (b & outside & ~match) | first(match, a - j)
    assert fixed & mask == 0
    words = set()
    for sub in parts(mask):
        if sub.bit_count() == j:
            w = fixed | sub
            assert w.bit_count() == B // 2
            assert (w ^ b).bit_count() <= 2 * a
            assert w & outside == fixed
            words.add(w)
    assert len(words) == comb(a, j)
    assert len(words) * (a + 1) >= 1 << a
    return words


def common_fill():
    counts = Counter()
    for B in range(2, 13, 2):
        for mask in range(1 << B):
            if mask.bit_count() <= B // 2:
                counts["faces"] += 1
                counts["points"] += len(layer(B, mask))
    # Product test on four blocks with four rows per block.
    families = [layer(4, mask) for mask in range(16) if mask.bit_count() <= 2]
    for f in product(families, repeat=4):
        counts["products"] += 1
        seen = set()
        for x in product(*f):
            assert sum(w.bit_count() for w in x) == 8
            assert all(8 - w.bit_count() == 6 for w in x)
            seen.add(x)
        assert len(seen) == prod(map(len, f))
        counts["tables"] += len(seen)
    print("balanced", dict(counts))


def below(x, cutoff, n):
    value = False
    for i in range(n):
        zero = not (x >> i) & 1
        value = (zero or value) if (cutoff >> i) & 1 else (zero and value)
    return value


def guard_and_copies():
    counts = Counter()
    for n in range(5, 8):
        N = 1 << n
        copies = N // 16  # B=4, guard fixes two prefix bits
        for guard in range(4):
            addresses = [x ^ ((guard ^ 3) << (n - 2)) for x in range(N)]
            tail = [x for x in addresses if x < 3 * N // 4]
            filled = [sum(below(x, c, n) for x in tail) for c in range(len(tail) + 1)]
            assert filled == list(range(len(tail) + 1))
            for a in range(16):
                for W in range(N // 4, 3 * N // 4 + 1):
                    r = a.bit_count()
                    f = W - copies * r
                    assert 0 <= f <= len(tail) and filled[f] + copies * r == W
                    counts["fills"] += 1
            for a, b in product(range(16), repeat=2):
                if a == b or a.bit_count() != b.bit_count():
                    continue
                for weight in range(n - 3):
                    orbit = [i for i in range(copies) if i.bit_count() == weight]
                    records = set()
                    for chosen in range(1 << len(orbit)):
                        data = [a] * copies
                        W = N // 2
                        f = W - copies * a.bit_count()
                        for j, i in enumerate(orbit):
                            if chosen >> j & 1:
                                exterior = filled[f] + sum(v.bit_count() for k, v
                                                           in enumerate(data) if k != i)
                                assert exterior == W - a.bit_count()
                                data[i] = b
                        records.add(tuple(data))
                        counts["subsets"] += 1
                    assert len(records) == 1 << len(orbit)
    print("guard and fill", dict(counts))


def rank_control():
    # The local non-free word is fixed here. Ranks are assigned per weight.
    counts = Counter()
    for a in range(1, 6):
        ranks = {}
        for j in range(a + 1):
            candidates = [x for x in range(1 << a) if x.bit_count() == j]
            assert candidates[0] == low(j)
            ranks.update({x: i for i, x in enumerate(candidates)})
        for y in range(3 * a + 1):
            assert len({(x.bit_count() + y, ranks[x]) for x in ranks}) == 1 << a
            counts["fixed exterior weights"] += 1
        images = Counter()
        for x in product(ranks, repeat=4):
            code = (sum(w.bit_count() for w in x), *(ranks[w] for w in x))
            images[code] += 1
            counts["points"] += 1
        bound = comb(a, a // 2) ** 4
        assert len(images) <= (4 * a + 1) * bound
        assert sum(k[0] == 4 * (a // 2) for k in images) == bound
        assert images[(2 * a, 0, 0, 0, 0)] >= (a + 1) ** 2
    print("ranks", dict(counts))


def flag_control():
    # A toy catalog, all units plus zero, the blockwise literal, and all ones.
    B, L = 4, 8
    b = low(B // 2)
    catalog = {(0,) * L, (b,) * L, (low(B),) * L}
    catalog.update(tuple((1 << i) if p == j else 0 for p in range(L))
                   for i in range(B) for j in range(L))
    outside = [{v[:i] + v[i + 1:] for v in catalog} for i in range(L)]
    patterns = [{v[i] for v in catalog} for i in range(L)]
    for i in range(L):
        assert (b,) * (L - 1) in outside[i]
        assert (low(B) ^ b,) * (L - 1) not in outside[i]
    # Two free positions per block, including one of each literal type.
    images = set()
    for x in product((2, 3, 6, 7), repeat=L):
        values = tuple((x[i] if x[i] in patterns[i] else -2)
                       if x[:i] + x[i + 1:] in outside[i] else -1 for i in range(L))
        images.add(values)
        assert (x in catalog) == (values in catalog)
    assert len(images) <= 1 + L * len(catalog) * 4
    print("toy flag", 4 ** L, "images", len(images), "bound", 1 + L * len(catalog) * 4)


def tree(bits, op, nodes):
    if len(bits) == 1:
        return bits[0]
    m = len(bits) // 2
    v = op(tree(bits[:m], op, nodes), tree(bits[m:], op, nodes))
    nodes.append(v)
    return v


def activity(bits, nodes):
    m = len(bits) // 2
    zero = tree(bits[:m], int.__or__, nodes)
    one = tree(bits[m:], int.__and__, nodes)
    nodes.extend([1 - one, zero | (1 - one)])
    return nodes[-1]


def redesign(data, g, r):
    nodes, active = [], []
    for j in range(r):
        active.append(activity(data[j*g:(j+1)*g], nodes))
    outside = activity(data[r*g:], nodes)
    collisions = []
    flag = active[0]
    for i in range(1, r):
        collisions.append(flag & active[i])
        nodes.append(collisions[-1])
        if i < r - 1:
            flag |= active[i]
            nodes.append(flag)
    guard = tree(collisions + [outside], int.__or__, nodes)
    nodes.append(1 - guard)
    masked = tuple(x & guard if j % g < g // 2 else x | (1 - guard)
                   for j, x in enumerate(data[:r*g]))
    nodes.extend(masked)
    assert len(nodes) == len(data) + r*g + 3*r - 3
    return guard, masked + data[r*g:], nodes


def reference(g, r):
    return ((0,) * (g // 2) + (1,) * (g // 2)) * r + (0, 1)


def raw_control():
    counts = Counter()
    for r in (2, 3):
        g = 4
        ref = reference(g, r)
        for x in product((0, 1), repeat=len(ref)):
            guard, seen, _ = redesign(x, g, r)
            changes = {i // g for i in range(len(x)) if ref[i] != x[i]}
            assert guard == (r in changes or len(changes) >= 2)
            assert seen == (x if guard else ref)
            counts["inputs"] += 1
    for g in range(4, 15, 2):
        ref = reference(g, 2)
        m = g // 2
        masks = [()] + list(product(range(m), range(m, g)))
        trace = None
        words = []
        for unchanged in masks:
            x = tuple(v ^ int(i < g and i not in unchanged) for i, v in enumerate(ref))
            assert sum(x) == sum(ref)
            guard, seen, nodes = redesign(x, g, 2)
            assert guard == 0 and seen == ref
            if trace is None:
                trace = nodes
            assert nodes == trace
            words.append(x)
        for i, j in combinations(range(g), 2):
            taps = [k for k in range(g) if k not in (i, j)]
            assert len({tuple(x[k] for k in taps) for x in words}) < len(words)
            counts["missing pairs"] += 1
        for i in range(g):
            assert len({x[:i] + x[i+1:] for x in words}) == len(words)
            counts["one missing"] += 1
    print("mask", dict(counts))


if __name__ == "__main__":
    common_fill()
    guard_and_copies()
    rank_control()
    flag_control()
    raw_control()
