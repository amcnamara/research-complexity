"""Single-site paths. Bit sets of heights handle both layers and triangle scans."""
from itertools import product
from pathlib import Path
from hashlib import sha256
import sys

parent = Path(__file__).resolve().parent.parent / "bit-seam-samples"
assert sha256((parent / "grid.py").read_bytes()).hexdigest() == (
    "b5e45ce211315cab63b7aec10723afd9bb8d1b5285205c11778fa797d22cc000")
sys.path.insert(0, str(parent))
from grid import inspect
sys.path.pop(0)


def label(W, x, y, on=False):
    H = 2*W
    if x == 0:
        return int(y <= 3)
    r = min(x, y, H-x, H-y)
    base = min(r, max(-r, y+x//2-3*W//2))
    return (2+base-(2-x%2)*on) % 3


class Fan:
    def __init__(self, W):
        self.W, self.F = W, 3*W//2
        self.blocked = [0]*(W+1)
        self.answers = []
        self.forced = 0

    def ends(self):
        mask = 1 << (self.F-2)
        for x in range(4, self.W+1):
            mask = (mask | (mask >> 1)) & ~self.blocked[x]
        return mask

    def read(self, x, y):
        W, F = self.W, self.F
        active = x in (1, 2, 3) and y == F+1-x
        if 3 < x <= W:
            self.blocked[x] |= 1 << y
            if not self.ends():
                self.blocked[x] ^= 1 << y
                assert x < W
                active = True
                self.forced += 1
        col = label(W, x, y, active)
        self.answers.append((x, y, col))
        assert self.ends().bit_count() >= W-2-len(self.answers)
        return col

    def path(self):
        W, F = self.W, self.F
        reach = [0]*(W+1)
        reach[W] = self.ends()
        for x in range(W-1, 2, -1):
            m = reach[x+1]
            reach[x] = (m | (m << 1)) & ~self.blocked[x]
        walk = [None, F, F-1, F-2]
        for x in range(4, W+1):
            y = walk[-1]
            new = y if (reach[x] >> y) & 1 else y-1
            assert (reach[x] >> new) & 1
            walk.append(new)
        for x in range(4, W):
            a, b, c = walk[x-1:x+2]
            if a > b == c:
                assert (self.blocked[x] >> a) & 1
        return walk


def background(W):
    H = 2*W
    table = []
    for x in range(H+1):
        col = [0]*3
        for y in range(H+1):
            col[label(W, x, y)] |= 1 << y
        table.append(col)
    return table


def check(grid, fan, path):
    W = fan.W
    for last in (W-1, W):
        test = [col.copy() for col in grid]
        for x in range(1, last+1):
            y = path[x]
            test[x][label(W, x, y)] ^= 1 << y
            test[x][label(W, x, y, True)] |= 1 << y
        for x, y, value in fan.answers:
            assert (test[x][value] >> y) & 1
        assert inspect(test) == {(last, path[last]-1, 1, 1)}


def orders(W, mode):
    game = Fan(W)
    F = game.F
    seed = 1
    for k in range(W-3):
        x, y = [
            (W, F-2-k),                    # remove top seam sites
            (4+k, F-2-k),                  # pin the falling path
            (4+k, F-3-k),                  # pin the level path
            (W-1, F-2-k),                  # wall one column off the seam
            (k+1, F-W//2),                 # horizontal cut in the cone
            (4+seed % (W-3), F-2-k//2),    # answer-dependent
            (W, F-W+1+k),                  # approach the apex from below
            (0, 3),                        # repeat a known exterior read
        ][mode]
        ans = game.read(x, y)
        seed = (53*seed + 11*x + 5*y + ans) % (2*W+1)
    return game


if __name__ == "__main__":
    total = visits = forced = off = 0
    for W in (576, 1152):
        grid = background(W)
        for mode in range(8):
            g = orders(W, mode)
            check(grid, g, g.path())
            total += 2
            visits += 16*W*W
            forced += g.forced
            off += sum(x != W for x, y, c in g.answers)
    print("grids, triangle positions, forced replies, probes off seam",
          total, visits, forced, off)
    # A small local control has less room than the promised size.
    # Test all paths here, including changes exactly at the terminal step.
    W = 12
    g = Fan(W)
    grid = background(W)
    count = 0
    for increments in product((0, 1), repeat=W-3):
        path = [None, g.F, g.F-1, g.F-2]
        for d in increments:
            path.append(path[-1]-d)
        check(grid, g, path)
        count += 1
    print("small paths", count)
