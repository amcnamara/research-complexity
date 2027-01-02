"""All cuts at the fixed coupling mass. Verify the actual law before the deficit."""
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cc-marginal-coupling"))
from faces import Grid, edge, pairs, total, trade  # noqa: E402
from coupling import swap, corner  # noqa: E402


def profile(r, Y):
    h = tuple(sum(Y[edge(i, j)] for j in range(3*r) if i != j) // (r-1)
              for i in range(3*r))
    m, rem = divmod(sum(Y.values()), comb(r, 2))
    assert not rem and sum(h) == r*m
    return m, h


def all_losses(r, Y):
    m, h = profile(r, Y)
    vals = [m]
    for i in range(3*r):
        vals += [v-h[i]+sum(Y[j, i] for j in range(i) if mask >> j & 1)
                 for mask, v in enumerate(vals)]
    return vals


def check():
    r = 5
    grid = Grid(r, [(1, 2), (2, 1)])
    diff = trade(*grid.markers, *grid.fill[:2])
    D = frozenset(grid.fill[:r])
    step = swap(D, *grid.markers, *grid.fill[:2])
    expected = profile(r, grid.H)
    count = 0
    for x, S in grid.cuts.items():
        law = grid.padded(x)
        assert min(law.values()) > 0
        tie = total((1, grid.H), *((grid.B**11, grid.unit(i, 1-u))
                                   for i, u in enumerate(x)))
        assert pairs(law) == tie
        names = corner(tie, 42)
        chosen = sum(1 << i for i in S)
        for sign in (-1, 0, 1):
            weights = total((1, law), (sign, step))
            assert {mask for mask, w in weights.items() if w < 0} == (
                {D} if sign < 0 else set())
            if sign < 0:
                assert weights[D] == -1
            Y = total((1, tie), (sign, diff))
            assert pairs(weights) == Y and min(Y.values()) > 0
            assert profile(r, Y) == expected
            after = corner(Y, 42)
            assert sum((a ^ b).bit_count() for e in Y for a, b in zip(names[e], after[e])) == 4*abs(sign)
            vals = all_losses(r, Y)
            assert vals[chosen] == sign
            assert all(v > 0 for i, v in enumerate(vals) if i != chosen)
            count += len(vals)
    return count


if __name__ == "__main__":
    print("fixed-mass losses from explicit witnesses", check())
