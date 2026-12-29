"""Complete face vectors and adaptive label transcripts on the actual square."""
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import sys

parent = Path(__file__).resolve().parent.parent / "bit-seam-samples"
assert sha256((parent / "grid.py").read_bytes()).hexdigest() == (
    "b5e45ce211315cab63b7aec10723afd9bb8d1b5285205c11778fa797d22cc000")
sys.path.insert(0, str(parent))
from grid import inspect
sys.path.pop(0)


def labels(H, t, marks):
    W = H//2
    all_heights = (1 << (H+1)) - 1
    blank = [0, 0, all_heights]
    cols = [blank]*(H+1)
    cols[0] = [all_heights ^ 15, 15, 0]
    low = sum(1 << (7 + 3*i) for i in range(t//2))
    cols[3] = [low, 2*low, all_heights ^ (3*low)]
    zero = sum(6 << y for y in range(0, H, 4))
    cols[W-1] = cols[W+1] = [zero, 0, all_heights ^ zero]
    one = sum(1 << y for y in marks)
    cols[W] = [zero & ~one, one, all_heights & ~(one | zero)]
    return cols


def fixed(t):
    return ([(0, 3, 0, 1)] +
            [(x, 7+3*i, k, s) for i in range(t//2)
             for x, k, s in ((2, 1, 1), (3, 0, -1))])


def positive(y):
    return (y//2) % 2 == 0


def new(W, y):
    s = 1 if positive(y) else -1
    return {(W-1, 2*(y//2), y % 2, -s), (W, 2*(y//2), y % 2, s)}


def colour(cols, x, y):
    return next(i for i in range(3) if (cols[x][i] >> y) & 1)


def sample(H, t, count, mode):
    W = H//2
    base = labels(H, t, ())
    witness = fixed(t)[:t]
    count_pos = H//2 - 1
    free = set(range(1, H))
    sites = sorted(free, key=lambda y: not positive(y)) if mode == "biased" else sorted(free)
    seed = sum(x + y + k + s for x, y, k, s in witness) + 5
    result, forced = [], set()
    for i in range(count):
        if mode == "arbitrary" and i < len(witness):
            x, y = witness[i][:2]
        elif mode == "arbitrary" and i % 5 == 0:
            x, y = (W-1, W+1, 2, H-1, W)[seed % 5], 1+seed % (H-1)
        elif mode == "arbitrary":
            x, y = W, sites[seed % (H-1)]
        else:
            x, y = W, sites[i]
        if x == W and y in free:
            free.remove(y)
            if positive(y):
                count_pos -= 1
                if count_pos == 0:
                    forced.add(y)
        c = 1 if x == W and y in forced else colour(base, x, y)
        result.append((x, y, c))
        seed = (seed*53 + c + x + y) % (H+1)
    assert bool(forced) == (not any(positive(y) for y in free))
    return free, forced, result


def check(n, t, U, mode):
    H, W = 1152*n, 576*n
    f = 2*n-1-t
    b = min(f//2-1, (U+1)//2)
    assert b >= 1 and min(f, (2*U+2)//3) <= 5*b
    free, forced, reads = sample(H, t, H-1-U, mode)
    assert len(free) >= U
    # Keep the top site of the first block and bottom of the next to
    # include consecutive switches across flat edges.
    grouped = {y//2: y for y in sorted(free, key=lambda z: z % 4 == 1 or z % 4 == 2)}
    choices = sorted(grouped.values())
    if not forced:
        pos = next(y for y in choices if positive(y))
        choices.remove(pos)
        choices.insert(0, pos)
    chosen = choices[:b]
    j = sum(not positive(y) for y in chosen) + 1 - len(forced)
    assert 1 <= j <= b == len(chosen)
    coeff = 0
    for bits in product((0, 1), repeat=b):
        marks = forced | {y for y, v in zip(chosen, bits) if v == positive(y)}
        cols = labels(H, t, marks)
        assert all(colour(cols, x, y) == c for x, y, c in reads)
        faces = inspect(cols)
        expected = set(fixed(t)).union(*(new(W, y) for y in marks))
        assert faces == expected and set(fixed(t)[:t]) <= faces
        assert sum(s > 0 for *_, s in faces) <= n
        D = sum(s for x, y, k, s in faces if x >= W)
        assert D == sum(bits) + 1 - j
        coeff += (-1)**(b-sum(bits))*(D > 0)
    assert coeff == (-1)**(b-j)*comb(b-1, j-1)
    return 2**b, 2*H*H*2**b, int(bool(forced))


if __name__ == "__main__":
    runs = [check(n, t, u, mode) for (n, t) in ((3, 0), (4, 3), (5, 2), (6, 1))
            for u in (1, 2, 5, 1152*n-1) for mode in ("biased", "up", "arbitrary")]
    print("transcripts, grids, triangles, forced", len(runs), *map(sum, zip(*runs)))
