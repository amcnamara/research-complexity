"""Check ORD controls directly from pair bits, with no LP dependency."""

from itertools import combinations
from math import comb


def inspect(n):
    pairs = list(combinations(range(n), 2))
    events = {("min", a) for a in range(n)}
    triples = list(combinations(range(n), 3))
    events.update((a, b, c, bit) for a, b, c in triples for bit in (0, 1))
    private = {}
    for mask in range(1 << len(pairs)):
        wins = [set() for _ in range(n)]
        for i, (a, b) in enumerate(pairs):
            if mask >> i & 1:
                wins[a].add(b)
            else:
                wins[b].add(a)
        hits = {("min", a) for a in range(n) if len(wins[a]) == n - 1}
        cycles = 0
        for a, b, c in triples:
            if (b in wins[a]) == (c in wins[b]) == (a in wins[c]):
                hits.add((a, b, c, int(b in wins[a])))
                cycles += 1
        assert cycles == comb(n, 3) - sum(comb(len(w), 2) for w in wins)
        assert hits and hits <= events
        if len(hits) == 1:
            private.setdefault(next(iter(hits)), mask)
    assert private.keys() == events
    assert len(set(private.values())) == n + 2 * comb(n, 3)
    return len(private)


if __name__ == "__main__":
    values = [inspect(n) for n in range(1, 7)]
    assert values == [1, 2, 5, 12, 25, 46]
    print("Private violations by size:", values)
