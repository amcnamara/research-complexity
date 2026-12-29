"""Finite controls for the layer, tape and list counts in inspection.md."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial
from random import Random


def tables(m, h, k, left, right):
    # For each starting row follow the unique surviving gate before
    # applying any comparisons. The left block points BACK one step.
    words = []
    for band, start in product(range(h), range(m)):
        state = start
        w = []
        for d in range(k):
            j = d*h+band
            state = left[j].index(state)
            w.append(right[j][state])
        words.append(tuple(w))
    return tuple(words)


def gates(m, h, k, left, right, row, word):
    old = [i == row for i in range(h*m)]
    for d in range(k):
        bank = [word[d] == j for j in range(m)]
        layer = []
        for a, x in product(range(h), range(m)):
            j = d*h+a
            layer.append(old[a*m+left[j][x]] and bank[right[j][x]])
        old = layer
    return any(old)


def finite(m, h, k):
    blocks = list(product(permutations(range(m)), repeat=h*k))
    u = factorial(m)**(h*k)
    assert len(blocks) == u
    seen = [set(), set()]
    images = Counter()
    checks = 0
    for left, right in product(blocks, repeat=2):
        f = tables(m, h, k, left, right)
        for a, data in enumerate((left, right)):
            assert (data, f) not in seen[a]
            seen[a].add((data, f))
        images[f] += 1
        for i in range(h*m):
            for word in product(range(m), repeat=k):
                assert gates(m, h, k, left, right, i, word) == (word == f[i])
                checks += 1
    assert len(images) == u and set(images.values()) == {u}
    print(m, h, k, ":", u**2, "prints,", u, "tables,", checks, "queries")
    return blocks


def pattern(seed, m, h, k, p, blocks):
    # The tree can change its next KIND of probe on every observed bit.
    # Some outcomes cause a repeated test of the very same location.
    def probe(t, prefix, last):
        if t % 7 == 3 and last[0] == 2:
            return last
        rng = Random((seed << (p+2)) + (1 << t) + prefix)
        owner = rng.choice([0, 1, 2, 2])
        if owner == 2:
            return 2, rng.randrange(h*m), tuple(rng.randrange(m) for _ in range(k))
        return owner, rng.randrange(h*k), rng.randrange(m), rng.randrange((m-1).bit_length())

    def read(data, address):
        _, j, x, bit = address
        return (data[j][x] >> bit) & 1

    def execute(block):
        f = tables(m, h, k, *block)
        tape, hits, cache = [[], []], [], {}
        prefix, last = 0, None
        for t in range(p):
            last = probe(t, prefix, last)
            owner = last[0]
            if owner == 2:
                value = int(f[last[1]] == last[2])
                if last not in cache and value:
                    hits.append(t)
                cache[last] = value
            else:
                value = read(block[owner], last)
                tape[owner].append(value)
            prefix = 2*prefix + value
        side = int(len(tape[1]) < len(tape[0]))
        bits = tuple(tape[side])
        assert len(hits) <= h*m and len(bits) <= p//2
        return prefix, f, (side, block[1-side], tuple(hits), bits + (0,)*(p//2-len(bits)))

    def replay(side, known, hits, bits):
        prefix, last, cache = 0, None, {}
        tape = iter(bits)
        for t in range(p):
            last = probe(t, prefix, last)
            if last[0] == 2:
                value = cache.setdefault(last, int(t in hits))
            elif last[0] == side:
                value = next(tape)
            else:
                value = read(known, last)
            prefix = 2*prefix + value
        return prefix

    leaves = defaultdict(dict)
    codes = set()
    for block in product(blocks, repeat=2):
        out, f, key = execute(block)
        assert replay(*key) == out
        rank = leaves[out].setdefault(f, len(leaves[out]))
        assert (key, rank) not in codes
        codes.add((key, rank))
    M = max(map(len, leaves.values()))
    assert len(codes) == len(blocks)**2
    assert len(blocks) <= 2 * (p+1)**(m*h) * 2**(p//2) * M
    return len(codes)


def main():
    cases = [(2, 1, 3), (2, 2, 2), (3, 1, 2)]
    count = 0
    for m, h, k in cases:
        blocks = finite(m, h, k)
        for p in (0, 1, 5, 9, 17):
            count += pattern(701+p, m, h, k, p, blocks)
    print(count, "adaptive encoding and replay checks")
    # Dense mixed replies can identify a table in log U probes.
    # In contrast, reading both blocks for full layers leaves exactly
    # one factor of m! for every uninspected layer in a single band.
    m, h, k = cases[0]
    for r in range(k+1):
        groups = defaultdict(set)
        blocks = list(product(permutations(range(m)), repeat=k))
        for a, b in product(blocks, repeat=2):
            groups[a[:r], b[:r]].add(tables(m, h, k, a, b))
        assert {len(w) for w in groups.values()} == {factorial(m)**(k-r)}
    all_tables = {tables(m, h, k, a, b) for a, b in product(blocks, repeat=2)}
    assert len({f[0] for f in all_tables}) == len(all_tables) == 2**k


if __name__ == "__main__":
    main()
