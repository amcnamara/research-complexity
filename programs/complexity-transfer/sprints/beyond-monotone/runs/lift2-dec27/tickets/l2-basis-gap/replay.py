"""Finite combinatorial replays for l2-basis-gap. Only the standard library."""
from itertools import combinations, product
from functools import reduce
from operator import xor


def parity(w):
    return w.bit_count() % 2


def total(vectors):
    return reduce(xor, vectors, 0)


def pick(columns, mask):
    return [a for i, a in enumerate(columns) if mask >> i & 1]


def sums(columns):
    values = {0}
    for a in columns:
        values |= {v ^ a for v in values}
    return values


def dim(columns):
    return len(sums(columns)).bit_length() - 1


def kernels(n):
    """All subspaces by pivot positions and permitted free entries."""
    for size in range(n + 1):
        for pivots in combinations(range(n), size):
            cells = [(i, j) for i, p in enumerate(pivots)
                     for j in range(p + 1, n) if j not in pivots]
            for mask in range(1 << len(cells)):
                rows = [1 << p for p in pivots]
                for k, (i, j) in enumerate(cells):
                    if mask >> k & 1:
                        rows[i] |= 1 << j
                yield sums(rows)


def exchanges():
    # H = [1,1], one copy. Keep one z, dropping g duplicate copies.
    # Positions are target, anchor, P1,Q1,P2,Q2,z.
    a = [1, 2, 4, 7, 8, 11, 14]
    cases = [0b1010110, 0b1101010]
    bases = {x for x in range(128) if x.bit_count() == 4
             and dim(pick(a, x)) == 4}
    swaps = 0
    for w in cases:
        assert total(pick(a, w)) == 0 and dim(pick(a, w)) == 3
        for i in pick([1 << j for j in range(7)], w):
            for j in pick([1 << j for j in range(7)], 127 ^ w):
                assert w ^ i ^ j in bases
                swaps += 1
    count = preserving = joint = 0
    for kernel in kernels(7):
        count += 1

        def rank(word):
            length = sum(v & word == v for v in kernel)
            return word.bit_count() - (length.bit_length() - 1)

        if not all(rank(x) == 4 for x in bases):
            continue
        preserving += 1
        rejected = [w for w in cases if rank(w) < 4]
        assert all(w in kernel for w in rejected)
        if len(rejected) == 2:
            joint += 1
            assert cases[0] ^ cases[1] in kernel
            for x in range(4):
                word = 1 | 4 | 16 | (8 if x & 1 else 0) | (32 if x & 2 else 0)
                assert (rank(word) >= 4) == bool(x)
    assert count == 29212 and joint > 0
    print("exchanges: swaps, kernels, preserving, joint", swaps, count,
          preserving, joint)


def tagged():
    # A source negative Y has three occurrences of one non-target column.
    # The two private choices are P1,P2 and Q1,Q2 for H = [1,1].
    private = ((4, 8, 16), (4, 12, 20))
    z = 28
    checks = 0
    for tag in range(8):
        cols = [2 ^ (z if tag >> j & 1 else 0) for j in range(3)]
        for group in private:
            assert total(group) == z
            assert 1 not in sums(cols + list(group))
            assert dim(cols + list(group)) == 4
            for i in range(3):
                choices = [j for j in range(3) if (tag >> i ^ tag >> j) & 1]
                assert bool(choices) == (tag not in (0, 7))
                for j in choices:
                    circuit = [cols[i], cols[j], *group]
                    assert dim(circuit) == 4 and total(circuit) == 0
                    for k in range(2, 5):
                        assert dim(circuit[:k] + circuit[k + 1:]) == 4
                        checks += 1
    print("tagged: deleted private positions", checks)


def dense():
    # n = 8, m = 16, M = 992, h = d = 2, l = s = 4.
    # All shifts at the target already range over the first tag entry.
    m = 16
    size = 2 * m * (2 * m - 1)
    unit = [1 << i for i in range(size)]
    trees = [list(range(i, i + 31)) for i in range(0, size, 31)]
    out, inc = trees[:m], trees[m:]
    edges = [[] for _ in range(size)]  # in-neighbors
    for t in out:
        for i in range(1, 31):
            edges[t[i]] = [t[(i - 1) // 2]]
    for t in inc:
        for i in range(15):
            edges[t[i]] = [t[2 * i + 1], t[2 * i + 2]]
    for i, t in enumerate(out):
        for j, r in enumerate(inc):
            edges[r[i + 15]] = [t[j + 15]]
    u = [unit[i] | total(unit[j] for j in edges[i]) for i in range(size)]
    order = sum(out, []) + sum((t[::-1] for t in inc), [])
    roots = {t[0] for t in trees}
    outside = {out[i][15 + j] for i in range(12, 16) for j in range(12, 16)}
    active = {out[i][0] for i in (*range(6), *range(12, 16))}
    good = positives = witnesses = 0
    tags = list(product(range(4), repeat=4))
    for tag in tags:
        def tag_value(w):
            return total(pick(tag, w))

        def code(z):
            return sum(parity(z & j) << j for j in range(4))

        images = [tag_value(w) for w in (0, 6, 10, 12)]
        assert (len(set(images)) == 4) == (len(set(tag[1:])) == 3)
        good += len(set(images)) == 4
        matrix = ([1 << i for i in range(2, 6)] +
                  [1 | (1 << i) for i in range(12, 16)] +
                  [a | (code(t) << 2) for a, t in zip((1, 2, 2, 2), tag)] +
                  [0xf000] * 4)
        deleted = {out[i][15 + j] for i in range(16) for j in range(16)
                   if not matrix[j] >> i & 1}
        fixed_i = (roots - active) | deleted
        fixed_u = set(order) - roots - deleted
        assert len(fixed_i | fixed_u) == size - 10
        assert outside <= fixed_u

        def lift(w):
            z = tag_value(w)
            root_mask = code(z) | (w << 8)
            chosen = set(pick([r[0] for r in inc], root_mask))
            residual = total(u[j] for j in chosen)
            for i in reversed(order):
                if residual >> i & 1:
                    if i in fixed_i:
                        residual ^= unit[i]
                    elif i in fixed_u:
                        residual ^= u[i]
                        chosen.add(i)
            assert residual == total(pick([1, 2, 2, 2], w))
            for j in range(4):
                assert all((v in chosen) == bool(parity(j & z)) for v in inc[j])
            return chosen

        for i in (1, 2, 3):
            basis = 1 | (1 << i)
            assert dim(pick(matrix, 255 | basis << 8)) == 10
            assert sum(tag[0] ^ shift == 1 for shift in range(4)) == 1
            if tag[0] == 1:
                assert len(lift(1) & set(sum(inc[:4], []))) == 62
                positives += 1
        if len(set(images)) < 4:
            continue
        y = 255 | (14 << 8)
        assert dim(pick(matrix, y)) == 9
        assert y.bit_count() + len(fixed_i | fixed_u) == size + 1
        normal = 1 | total(unit[t[0]] for t in out[-4:])
        for i in order:
            if i in fixed_u and parity(normal & u[i]):
                normal ^= unit[i]
        assert normal & 1 and all(normal >> j & 1 for j in outside)
        assert all(not normal >> j & 1 for j in fixed_i)
        assert all(not parity(normal & u[j]) for j in
                   fixed_u | set(pick([r[0] for r in inc], y)))
        for w in (6, 10, 12):
            assert len(lift(w) & set(sum(inc[:4], []))) == 62
            witnesses += 1
    assert (good, positives, witnesses) == (96, 192, 288)
    print("dense: onto tags, positive cases, nonzero relations", good,
          positives, witnesses)


if __name__ == "__main__":
    exchanges()
    tagged()
    dense()
