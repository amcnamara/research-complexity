"""Independent, exact finite checks. Run with Python 3 and assertions enabled."""

from functools import cache
from itertools import combinations, product


def direct(table):
    """Use a bit, two designated rows and a constant ordinary exit worth a."""
    a, b, c, d = table
    # Conditional own-label scores for x=0,1. Other labels tie the smaller.
    scores = ((b - a, d - c), (-8, 8 + c - a))
    values = []
    for mask in range(4):
        choices = [range(4) if mask & (1 << i) else [None] for i in range(2)]
        values.append(max(
            a - 8*x + sum(row[x] if label == 0 else min(row)
                          for row, label in zip(scores, labels) if label is not None)
            for x in range(2) for labels in product(*choices)
        ))
    assert tuple(values) == table
    return values


def matchings(edges, used=0):
    """Edge indices keep competing parallel edges distinct."""
    yield ()
    for i, e in enumerate(edges):
        if not used & e:
            for rest in matchings(edges[i+1:], used | e):
                yield (i,) + tuple(j + i + 1 for j in rest)


def gadget(table):
    a, b, c, d = table
    k = a + d - b - c
    q = max(0, -k)
    return (b-a-q, c-a-q), (max(0, k), q, q)


def two():
    pairs = list(combinations(range(4), 2))
    aux = [(0, 1), (0, 4), (1, 4), (2, 3), (2, 5), (3, 5)]
    masks = [(1 << u) | (1 << v) for u, v in pairs + aux]
    free = {m: 15 ^ sum(masks[i] for i in m) for m in matchings(masks[:6])}
    augmented = [(tuple(i for i in m if i < 6), m) for m in matchings(masks)]
    tables = list(product((-1, 0, 1), repeat=4))
    oracle = {t: direct(t) for t in tables}
    cases = 0
    for t, r in product(tables, repeat=2):
        u, p = gadget(t)
        v, q = gadget(r)
        unary = u + v
        base = t[0] + r[0] + sum(unary)
        # The last pattern gives parallel ties whenever the mixed term is positive.
        for weights in [(0,)*6, (-2, 4, 1, 2, -4, 3),
                        (t[3]-t[0], -9, -9, -9, -9, r[3]-r[0])]:
            expected = {
                m: sum(weights[i] for i in m) + oracle[t][s & 3] + oracle[r][s >> 2]
                for m, s in free.items()
            }
            w = tuple(w - unary[i] - unary[j]
                      for w, (i, j) in zip(weights, pairs)) + p + q
            best = {}
            for original, full in augmented:
                score = base + sum(w[i] for i in full)
                best[original] = max(score, best.get(original, score))
            assert best == expected, (t, r, weights, best, expected)
            cases += 1
    print(f"two rows per bit: {cases} cases x {len(free)} original matchings")


def three(pinned):
    """Count every configuration attaining the local caps on the full K4 rows."""
    edges = list(combinations(range(4), 2))
    ports = [(i, 12 + k) for i in range(4) for k, e in enumerate(edges) if i in e]
    counts = {}
    for x in product(range(2), repeat=4):
        def tight(j, partner=None, label=None):
            if pinned:
                if j >= 12:
                    return partner is not None and partner < 12 and ports[partner][1] == j
                i, spare = ports[j]
                return (label == i or partner == spare) and x[i] * (1 - int(label == i)) == 0
            if j >= 12:
                return True
            i, spare = ports[j]
            y = int(label == i)
            score = x[i] + 2*y - 2*x[i]*y + int(partner == spare)
            assert score <= 2
            return score == 2

        @cache
        def count(rows):
            if not rows:
                return 1
            j, rest = rows[0], rows[1:]
            ways = sum(tight(j, label=i) for i in range(4))
            total = ways * count(rest) if ways else 0
            for k, other in enumerate(rest):
                if tight(j, other) and tight(other, j):
                    total += count(rest[:k] + rest[k+1:])
            return total

        n = count(tuple(range(18)))
        if n:
            counts[x] = n
        expected = {0: 64, 1: 8} if pinned else {0: 8671, 1: 76}
        assert n == expected.get(sum(x), 0), (x, n)
    print(f"three rows per bit ({pinned=}): {len(counts)} bit vectors, {sum(counts.values())} tight configurations")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    two()
    three(False)
    three(True)
