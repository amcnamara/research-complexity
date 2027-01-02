"""Direct rows: exact encoding prices, overlap payments and fixed-swap repairs."""
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cc-marginal-coupling"))
from coupling import Grid, swap
from faces import pairs, total


def bits(w, x, y):
    return tuple(v >> j & 1 for v in (x, y) for j in range(w))


def encoding():
    count = 0
    for w in range(2, 9):
        k = 1 << (w-1)
        for x in range(k):
            rows = [bits(w, v+x, v) for v in range(k)]
            assert list(map(sum, zip(*rows))) == ([k//2]*(w-1)+[x]+[k//2]*(w-1)+[0])
            count += k
    return count


def prices():
    # Twelve signed coefficients can be concentrated on one place.
    # Count payments on all overlapping choices, with exact means.
    rng, n, w = Random(118), 137, 4
    k = 1 << (w-1)
    cases = 0
    for kind in range(4):
        due = [0]*n
        edges = []
        for i in range(3*n):
            obs = (i % n, (i+1) % n, (i+17) % n)
            x = rng.randrange(k)
            enc = [bits(w, b+x, b) for b in range(k)]
            coeff = [rng.randrange(-12, 13) for _ in enc[0]]
            if kind == 0:
                coeff = [a*(i == 3) for a in coeff]
            if kind == 1:
                coeff = [a*(1 << (i % 270)) for a in coeff]
            if kind == 2:
                coeff = [0]*(w-1)+[2**250]+[0]*w
            fees = [sum(a*z for a, z in zip(coeff, f)) for f in enc]
            costs = [k*(v-min(fees)) for v in fees]
            mean = sum(costs)//k
            for c in obs:
                due[c] += mean
            edges.append((obs, costs, mean))
        least = min(due)
        if least == 0:
            assert all(not m for obs, _, m in edges if due.index(0) in obs)
            continue
        weights = [sum(F(m, due[c]) for c in obs) for obs, _, m in edges]
        assert sum(weights) == n and max(weights) <= 3
        for _ in range(100):
            choice = [rng.choice(costs) for _, costs, _ in edges]
            score = sum(h for h, v, (_, _, m) in zip(weights, choice, edges) if v >= m)
            assert score >= 3 and sum(choice) >= least
            cases += 1
    return cases


def repairs():
    g = Grid(5, [(1, 1)]*2, markers=3)
    a, b = g.markers[:2]
    f, h = g.fill[:2]
    cols = [frozenset([g.ends[i, 1][0] for i, bit in enumerate(z) if bit]
                     + g.fill[:g.r-sum(z)]) for z in g.cuts]
    shifts = {D: {D: 1, (D-{f}) | {a}: -1} for D in cols}
    cnt = flips = 0
    for x, cut in g.cuts.items():
        q = g.padded(x)
        for D, A in product(cols, repeat=2):
            if D & cut or len(A & cut) != 1:
                continue
            signed = total((1, q), (-1, swap(D, a, b, f, h)))
            diff = total((1, shifts[D]), (-1, shifts[A]))
            change = pairs(diff)
            assert sum(diff.values()) == 0 and max(map(abs, change.values())) == 1
            assert all(sum(v for e, v in change.items() if i in e) == 0 for i in range(15))
            # Include a nontrivial odd scale and a power-of-two state count.
            K = 3*lcm(*(v.denominator for v in signed.values()))
            states = 64**2
            scale = K*states
            start = scale.bit_length()+3
            for units in (1, 2, 3, 128):
                num = units << start
                trial = total((K, signed), (num//states, diff))
                assert min(trial.values()) > 0 and all(int(w) == w for w in trial.values())
                assert sum(trial.values()) == K*sum(signed.values())
                cnt += 1
            for level, shift, sign, tau, d in product(
                    range(start, start+8), range(3), (-1, 1), (-1, 1), change.values()):
                step = 1 << (level-shift)
                u, v = (tau+sign*d)//2, (tau-sign*d)//2
                pos = neg = int(tau < 0)*step
                assert (pos+u*step, neg+v*step) in ((step, 0), (0, step))
                assert (u-v)*step == sign*d*(1 << level)//(1 << shift)
                flips += 1
    return cnt, flips


if __name__ == "__main__":
    print("encoding pairs", encoding(), "overlap payments", prices())
    print("actual repaired measures, shifted field flips", repairs())
