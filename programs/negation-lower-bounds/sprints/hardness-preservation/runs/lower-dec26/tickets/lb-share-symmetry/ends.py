"""Endpoint checks by weight enumeration. A small product uses two 3-bit majorities."""

from collections import Counter
from itertools import combinations
from math import comb, factorial


def turan(w):
    k = (w + 1) // 2
    triples = w - 2 * (k - 1)
    pairs = k - 1 - triples
    assert pairs >= 0
    d = pairs + 3 * triples
    count = factorial(w) // (2**pairs * 6**triples * factorial(pairs) * factorial(triples))
    return d, count


def check(w):
    k = (w + 1) // 2
    e, n = comb(k, 2), comb(w, k)
    u, r = turan(w)
    index = {pair: 1 << i for i, pair in enumerate(combinations(range(w), 2))}
    q = len(index)
    cliques = [sum(index[pair] for pair in combinations(v, 2))
               for v in combinations(range(w), k)]

    def hc(z):
        return any((z & c) == c for c in cliques)

    def first(reverse, end, count):
        # In reverse use the mask of missing edges and count losing graphs.
        def win(mask):
            return not hc(((1 << q) - 1) ^ mask) if reverse else hc(mask)

        seen = crossings = 0
        for j in range(end + 1):
            for word in combinations(index.values(), j):
                mask = sum(word)
                if win(mask):
                    assert j == end
                    seen += 1
                    crossings += sum(not win(mask ^ bit) for bit in word)
        assert seen == count and crossings == end * count

    first(False, e, n)
    first(True, u, r)
    print(f"w={w} positive ({e}, {n}) negative ({u}, {r})")
    if w != 6:
        return

    # Independent calculation on the product by counting directed graph edges.
    profile = Counter()
    for x in range(64):
        a, b = (x & 7).bit_count() >= 2, (x >> 3).bit_count() >= 2
        if a == b:
            continue
        for z in range(1 << q):
            if not hc(z):
                continue
            weight = x.bit_count() + z.bit_count()
            profile[weight] += sum(bool(z & bit) and not hc(z ^ bit) for bit in index.values())
    # Six minimum selectors in each direction, with 2 fixed ones or zeros.
    assert min(j for j in profile if profile[j]) == e + 2
    assert max(j for j in profile if profile[j]) == q + 6 - u - 2 + 1
    assert profile[e + 2] == 6 * e * n
    assert profile[q + 6 - u - 2 + 1] == 6 * u * r
    print(f"product crossings {6 * e * n}, {6 * u * r}")


if __name__ == "__main__":
    for width in range(5, 9):
        check(width)
