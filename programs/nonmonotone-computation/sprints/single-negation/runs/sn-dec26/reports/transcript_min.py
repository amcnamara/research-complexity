"""Finite checks for the common transcript construction. Run with Python 3."""
from itertools import product


def merge(q, word, width, total, answer, stray):
    """The two providers are unconstrained after losing a prefix."""
    prefix = 0
    lost = False
    overflow = width >= (1 << q)
    for shift in reversed(range(q)):
        split = (2 * prefix + 1) << shift
        old = stray if lost else (word >> shift) & 1
        count = width >= split
        bit = (lost or old) and (overflow or count)
        inv = not bit
        lost = lost or (old and inv)
        overflow = overflow or (count and inv)
        prefix = 2 * prefix + int(bit)
        assert prefix == min(word, width) >> shift
        assert lost == (word >> shift > prefix)
        assert overflow == (width >> shift > prefix)
    old_out = stray if lost else answer
    count_out = total > prefix
    return prefix, (lost or old_out) and (overflow or count_out)


def transcripts():
    trials = 0
    for q in range(1, 7):
        for w, d, z, stray in product(range(1 << q), range(2 ** (q + 1) + 1),
                                      range(2), range(2)):
            assert merge(q, w, d, d + z, z, stray) == (min(w, d), z)
            trials += 1
    return trials


# Words have coordinates x, u, y. Guard y, lower y(x OR u), upper x OR y.
def lower(x):
    return bool(x & 4 and x & 3)


def seed(x):
    return bool(x & 1 or x & 2 and x & 4)


def ballot(edges, blocks):
    return any(lower(blocks[i] | blocks[j]) or seed(blocks[i] & blocks[j])
               for i, j in edges)


def apply(edges, blocks, exact):
    flags = []
    override = any(lower(blocks[i] | blocks[j]) for i, j in edges)
    masked = [0] * 4
    for k, (i, j) in enumerate(edges):
        v = blocks[i] & blocks[j]
        cover = seed(v) if k in exact else bool(v & 5)
        if cover:
            masked[i], masked[j] = blocks[i], blocks[j]
            flags.append(bool(v & 4))
    answer = ballot(edges, blocks)
    assert (override or ballot(edges, masked)) == answer
    assert (override or len(flags) > sum(flags)) == answer
    # A deliberately jumping transcript supplied with a positive decision.
    w = 3 if any(masked) else 0
    prefix, bit = merge(2, w, sum(flags), len(flags), answer, not answer)
    assert (override or bit) == answer
    return prefix


def masks():
    tests = holds = 0
    for take in product(range(2), repeat=4):
        edges = [e for e, keep in zip(product((0, 1), (2, 3)), take) if keep]
        if not edges:
            continue
        exact = set(range(0, len(edges), 2))
        for x in product(range(8), repeat=4):
            prefix = apply(edges, x, exact)
            tests += 1
            for k in exact:
                i, j = edges[k]
                if x[i] or x[j] or any(x[b] for a, b in edges if a == i):
                    continue
                if any(x[a] for a, b in edges if b == j) or ballot(edges, x):
                    continue
                y = list(x)
                y[i] = y[j] = 4  # rejected by the prescribed cover
                assert not ballot(edges, y)
                assert apply(edges, y, exact) == prefix
                holds += 1
    return tests, holds


if __name__ == "__main__":
    print("prefix cases", transcripts())
    print("raw words and inactive insertions", *masks())
