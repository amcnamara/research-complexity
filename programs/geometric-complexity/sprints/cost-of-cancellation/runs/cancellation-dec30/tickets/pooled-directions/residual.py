"""Exact finite checks for cutting and restricting trees in residual.md.

Include heavy buckets, parity chains, cancellations, and zero substitutions.
No distance property of a sample is used by the component argument.
"""

from itertools import product
from random import Random


def odd(e, mask):
    return (mask & e).bit_count() % 2


def check(n, depth, fanout, limit, chain, skew, rng):
    components, fixed = [], set()
    reached = [set() for _ in range(n)]
    vertices = 0
    heavy = 0

    def record(size, cells, gates):
        assert 1 <= size < 2*limit and len(cells) <= 2*limit**(depth+1)
        for i in cells:
            reached[i].add(len(components))
        components.append(gates)

    def tree(leaves):
        nonlocal vertices, heavy
        if not leaves:
            return 0, set()
        vertices += 2*len(leaves)-1

        def visit(words):
            if len(words) == 1:
                val, cells = words[0]
                return val, 1, cells, []
            cut = 1 if chain else len(words)//2
            a, x, u, g = visit(words[:cut])
            b, y, v, h = visit(words[cut:])
            val, size, cells, gates = a ^ b, x+y+1, u | v, g+h+[(a, b)]
            if size >= limit:
                record(size, cells, gates)
                fixed.add(val)
                return val, 0, set(), []
            return val, size, cells, gates

        val, size, cells, gates = visit(leaves)
        if size:
            record(size, cells, gates)
        if len(leaves) > limit:
            fixed.add(val)
            heavy += 1
        if not size or len(leaves) > limit:
            return val, set()
        return val, set().union(*(w for _, w in leaves))

    words = [(1 << i, {i}) for i in range(n)]
    fixed.add(tree(words)[0])
    for _ in range(depth):
        bins = [[] for _ in range(len(words)//2)]
        for word in words:
            for copy in range(fanout):
                j = 0 if skew and copy == 0 else rng.randrange(len(bins))
                bins[j].append(word)
        words = [tree(bucket) for bucket in bins]

    assert len(fixed) <= vertices//limit + heavy + 1
    assert max(map(len, reached)) <= sum(fanout**j for j in range(depth+1))
    free = [v for v in range(1, 1 << n) if not any(odd(v, mask) for mask in fixed)]
    active = simplified = 0
    for e in free:
        indices = [i for i in range(n) if e & (1 << i)]
        hit = set().union(*(reached[i] for i in indices))
        assert len(hit) <= len(indices)*sum(fanout**j for j in range(depth+1))
        for j, gates in enumerate(components):
            for a, b in gates:
                if odd(e, a) or odd(e, b):
                    assert j in hit
                    active += 1
                    simplified += bool(a and b and a != b)
    return len(free), active, simplified


def check_marking():
    # Independent component selection on a small chain with a large shared bucket.
    touched = [{0, 2}, {0, 1, 2}, {2}, {3, 4}, {2, 4}, {5}, {4, 6, 7}, {5, 7}]
    states = [{i for i in range(8) if (m >> i) & 1} for m in range(256)]
    hit = [[a <= marked for a in touched] for marked in states]
    for i, a in enumerate(touched):
        assert sum(x[i] for x in hit) == 1 << (8-len(a))
        for j, b in enumerate(touched):
            joint = sum(x[i] and x[j] for x in hit)
            assert joint == 1 << (8-len(a | b))
            if a.isdisjoint(b):
                assert joint == 1 << (8-len(a)-len(b))
    print("component selections", len(states))


if __name__ == "__main__":
    generator = Random(721)
    sizes = [(8, 3), (12, 2), (16, 3)]
    cases = [check(n, d, f, k, chain, skew, generator)
             for (n, d), f, k, chain, skew in
             product(sizes, [1, 2, 8], [3, 6, 10, 15], [True, False], [True, False])]
    changes, gates, surviving = map(sum, zip(*cases))
    assert changes > 0 and 0 < surviving < gates
    print("forests", len(cases), "nonzero changes", changes, "gates hit", gates,
          "including gates with distinct nonzero inputs", surviving)
    check_marking()
