"""Finite controls for the directed-path encoding. Run with python3 -B."""
from collections import Counter
from itertools import permutations, product
from math import factorial


def decode(v, arcs, r):
    """Return flag and two binary strings, or None on an invalid input."""
    if v < 6 or len(arcs) != v - 1:
        return None
    labels = set(range(1, v + 1))
    successor = dict(arcs)
    sources = labels - set(successor.values())
    if len(successor) != v - 1 or len(sources) != 1:
        return None
    order = [sources.pop()]
    seen = set(order)
    while order[-1] in successor:
        t = successor[order[-1]]
        if t not in labels or t in seen:
            return None
        order.append(t)
        seen.add(t)
    if seen != labels:
        return None
    m = next((m for m in range(1, v) if v == 2 * (1 + m + m**r)), None)
    if m is None:
        return None
    bits = ''.join('1' if u < w else '0' for u, w in zip(order[::2], order[1::2]))
    return int(bits[0]), bits[1:m+1], bits[m+1:]


def path(p):
    return list(zip(p, p[1:]))


def encode(bits):
    return tuple(t for i, b in enumerate(bits, 1)
                 for t in ((2*i-1, 2*i) if b else (2*i, 2*i-1)))


def main():
    counts = Counter(decode(6, path(p), 1) for p in permutations(range(1, 7)))
    assert len(counts) == 8 and set(counts.values()) == {90}
    for mask in range(16):
        total = sum(n for (a, x, y), n in counts.items()
                    if a and mask & (1 << int(x+y, 2)))
        assert total * 8 == factorial(6) * bin(mask).count('1')
        assert (0 < total < factorial(6)) == bool(mask)
    pairs = 0
    for r, largest in [(1, 6), (2, 3), (3, 2)]:
        for m in range(1, largest + 1):
            for bits in product([0, 1], repeat=m+m**r):
                code = ''.join(map(str, bits))
                p = encode((1,) + bits)
                q = (2, 1) + p[2:]
                for a, order in enumerate([q, p]):
                    assert decode(len(order), path(order), r) == (a, code[:m], code[m:])
                pairs += 1
    bad = [(6, [(1, 2), (2, 3), (3, 1), (4, 5), (5, 6)]),
           (6, [(1, 2), (1, 3), (3, 4), (4, 5), (5, 6)]),
           (6, path([1, 2, 3, 4, 5, 7])), (7, path(range(1, 8)))]
    for v, arcs in bad:
        assert decode(v, arcs, 1) is None
    print(f"{sum(counts.values())} labellings, 16 predicates, {pairs} swap pairs, {len(bad)} malformed controls")


if __name__ == '__main__':
    main()
