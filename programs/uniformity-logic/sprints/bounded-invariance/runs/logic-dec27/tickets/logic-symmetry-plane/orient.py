"""Exhaust full-face senses and reject opposing hub splits at interior sites."""
from itertools import product

from drawing import clipped


def test(n):
    # Encode by the actual directed permutation edges, including both
    # transposition strands. Only full faces offer an orientation choice.
    grid = [(x, y) for x in range(n) for y in range(n)]
    full = [(x, y) for x, y in grid if x+1 < n and y+1 < n and x % 2 == y % 2]
    _, pair, _ = clipped(n, n)
    ok = count = 0
    for reversals in product((False, True), repeat=len(full)):
        count += 1
        moves = [row.copy() for row in pair]
        for (x, y), rev in zip(full, reversals):
            if rev:
                j = x+y*n
                for u in (j, j+1, j+n, j+n+1):
                    moves[x % 2][pair[x % 2][u]] = u
        # An interior point has four distinct neighbors. Its two outgoing
        # directions are opposite exactly when they sum to zero.
        obstructed = any(moves[0][u]+moves[1][u] == 2*u
                         for x, y in grid if 0 < x < n-1 and 0 < y < n-1
                         for u in [x+y*n])
        assert obstructed == (len(set(reversals)) == 2)
        ok += not obstructed
    assert ok == (1 if n == 1 else 2)
    print(n, "full", len(full), "assignments", count, "surviving", ok)


if __name__ == "__main__":
    for n in range(1, 7):
        test(n)
