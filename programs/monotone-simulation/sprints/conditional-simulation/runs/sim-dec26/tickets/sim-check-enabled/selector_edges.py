"""Replay the literal convention with all same-side cross edges present."""
from itertools import combinations, product
from math import comb

import labels


class SelectorOnly(labels.Layout):
    def __init__(self, u, j):
        super().__init__(u, j)
        # Keep the selector consistency edges. Restore all cross edges
        # between two different names on the same side.
        change = 0
        for side in ("l", "r"):
            for x, y in combinations(range(u), 2):
                for a, b in product(range(self.L), repeat=2):
                    if a != b:
                        e = labels.pair(self.parts[side, x][a], self.parts[side, y][b])
                        assert self.edges[e] == 0
                        self.edges[e] = 1
                        change += 1
        assert change == 2*comb(u, 2)*self.L*(self.L-1)


if __name__ == "__main__":
    for u, j in product(range(2, 11), (1, 2, 3, 4, 5, 8, 9, 10)):
        g = SelectorOnly(u, j)
        g.inventory()
        g.words()
        g.stages()
        labels.checks["layouts"] += 1
    # Use the same two attempted mixtures on the less restrictive layout.
    labels.Layout = SelectorOnly
    labels.mixed_controls()
    print(dict(labels.checks))
