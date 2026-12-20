"""Exact selective tilts, two observation-support failures and private-tape leakage."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import fsum, log2

bits = (0, 1)


def marginal(rows, keys):
    out = defaultdict(F)
    for row, w in rows:
        out[tuple(row[i] for i in keys)] += w
    return out


def entropy(rows, keys):
    return -fsum(float(p)*log2(p) for p in marginal(rows, keys).values() if p)


def info(rows, a, b, c):
    return (entropy(rows, a+c)+entropy(rows, b+c)
            -entropy(rows, c)-entropy(rows, a+b+c))


def tilt(e, f):
    # Two disconnected BSC classes. Bob sends a privately flipped observation
    # bit, Alice echoes, then Bob privately flips it again for his report.
    rows = []
    for tag, x, noise, first, second in product(bits, repeat=5):
        y = x ^ noise
        m = y ^ first
        z = m ^ second
        q = e if tag else f
        p = (F(1, 4) if noise else F(3, 4))/4
        p *= (q if first else 1-q)*(q if second else 1-q)
        item = dict(x=(tag, x), y=(tag, y), z=(tag, z), m=m, r=(first, second))
        rows.append((item, p))
    actual = marginal(rows, "xz")
    ideal = marginal(rows, "xy")
    both = {k: min(v, ideal[k]) for k, v in actual.items()}
    mass = {x: sum(v for (y, _), v in both.items() if y == x)*4 for x in set(x for x, _ in both)}
    b = min(mass.values())
    selected = []
    for row, p in rows:
        pair = row["x"], row["z"]
        accept = b/mass[row["x"]]*both[pair]/actual[pair]
        assert 0 <= accept <= 1
        selected.append((row, p*accept/b))
    assert marginal(selected, "x") == marginal(rows, "x")
    assert all(b*v <= ideal[k] for k, v in marginal(selected, "xz").items())
    leak = info(selected, "x", "m", "y")
    defect = info(selected, "x", "z", "ym")
    assert min(leak, defect) > 0
    assert abs(leak+defect-info(selected, "x", "r", "y")) < 1e-12
    assert leak+defect <= -log2(b)+1e-12
    assert abs(info(rows, "x", "r", "y")) < 1e-12
    return b, leak, defect


def repair(t):
    tau = t/2
    for x in bits:
        low = high = bad = incompatible = F(0)
        for flag, tag in product(bits, repeat=2):
            p1 = t if x else F(1)
            a = p1 if flag else 1-p1
            row = [F(1), t if flag else t/4]
            b = row if tag else [1-v for v in row]
            w = sum(b)
            obs = [1-F(x, 4), F(x, 4)]
            hazard = bool(flag and tag and b[1] >= tau*w)
            for y in bits:
                mass = a*obs[y]*b[y]
                bad += mass*flag*tag*y
                if b[y] < tau*w:
                    low += mass
                elif hazard:
                    if obs[1]:
                        high += mass
                    else:
                        incompatible += mass
        assert bad == x*t*t/4
        assert low == x*(1-t)*t/16
        assert high == x*t*(3+t)/4
        assert incompatible == 1-x
        assert low+high <= 2*tau+bad/(F(1, 4)*tau)


if __name__ == "__main__":
    runs = [tilt(F(i, 16), F(j, 16)) for i, j in product(range(1, 8), repeat=2)]
    print(len(runs), "selected tables. Example mass and leakage terms", runs[1])
    for k in range(2, 81):
        repair(F(1, 2**k))
    print("158 exact repair rows through t=2^(-80)")
