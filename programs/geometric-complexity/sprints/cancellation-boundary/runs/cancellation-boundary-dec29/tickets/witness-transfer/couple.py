"""Exact integer-mass replay of synchronized paths and the reset control."""
from collections import Counter
from itertools import product
from random import Random

from squares import BITS, LABELS, dot, path, recode, report, switch


def source(side, paths):
    masses = [Counter() for _ in paths[0]]
    for word in paths:
        for layer, (q, physical, _) in zip(masses, path(side, word), strict=True):
            layer[q, recode(side, physical)] += 1
    return masses


def check_flow(side, layers, total):
    states = Counter({0: total})
    for layer in layers:
        ends = Counter()
        for (q, letter), mass in layer.items():
            assert mass >= 0
            states[q] -= mass
            ends[q ^ switch(side, letter)] += mass
        assert not any(states.values())
        states = ends


def observation(layers):
    for layer in layers:
        yield tuple(sum(report(l)[i] * a for (_, l), a in layer.items()) for i in range(7))


def section(side, src, total):
    """Greedy transportation from the two incoming rows for each source state."""
    joint = Counter({(0, 0): total})
    dst = []
    for layer in src:
        out, new, restored = Counter(), Counter(), Counter()
        for q in BITS:
            remaining = joint[q, 0]
            for l in LABELS:
                a = layer[q, l]
                flow = min(remaining, a)
                remaining -= flow
                for r, mass in enumerate((flow, a-flow)):
                    if mass:
                        assert mass > 0
                        joint[q, r] -= mass
                        restored[q, l] += mass
                        out[r, l] += mass
                        new[q ^ switch(side, l), r ^ switch(1-side, l)] += mass
            assert remaining == 0
        assert not any(joint.values()) and restored == layer
        joint = new
        dst.append(out)
    return dst


def reset(side, src):
    # Work at twice the input mass.
    dst = []
    for i, layer in enumerate(src):
        out = Counter()
        for (_, l), a in layer.items():
            if i == 0:
                out[0, l] += a
                out[0, (*l[:-1], 1-l[-1])] += a
            else:
                for r in BITS:
                    out[r, l] += a
        dst.append(out)
    return dst


def check(side, paths):
    total = len(paths)
    src = source(side, paths)
    check_flow(side, src, total)
    dst = section(side, src, total)
    check_flow(1-side, dst, total)
    assert list(observation(src)) == list(observation(dst))
    for a, b in zip(src, dst, strict=True):
        for l in LABELS:
            assert a[0, l] + a[1, l] == b[0, l] + b[1, l]
    if total == 1:
        assert dst == source(1-side, paths)
    relaxed = reset(side, src)
    check_flow(1-side, relaxed, 2*total)
    error = sum(abs(2*x-y) for u, v in zip(observation(src), observation(relaxed), strict=True)
                for x, y in zip(u, v, strict=True))
    assert error <= total
    if total == 1:
        assert error == 1


if __name__ == "__main__":
    rng = Random(20261229)
    for side in BITS:
        for pair in product(LABELS, repeat=2):
            check(side, [pair])
        for length in (1, 4, 8, 17):
            for repeat in range(50):
                paths = [[rng.choice(LABELS) for _ in range(length)]
                         for _ in range(rng.randrange(2, 29))]
                check(side, paths)
    tied = 0
    for prices in product((-1, 0, 1), repeat=7):
        sets = []
        for side in BITS:
            cost = {recode(side, a): dot(prices, report(recode(side, a))) for a in LABELS}
            best = max(cost.values())
            sets.append({l for l, x in cost.items() if x == best})
        assert sets[0] == sets[1]
        tied += len(sets[0]) > 1
    print("ordered two-layer transfers 8192, fractional mixtures 400")
    print("signed directions", 3**7, "with ties", tied)
