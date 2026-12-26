"""Finite controls for the threshold and window accounting."""
from itertools import product
from random import Random


def threshold():
    # Use the three coordinate predicates as a small charged library.
    # Each positive cut, even when a counter is not Boolean, must come
    # from the library plus constants.
    rng = Random(1122)
    trials = equal = strict = 0
    for _ in range(500):
        ys = [rng.choice((3, 5, 6, 7)) for _ in range(5)]
        ns = [rng.choice((0, 1, 2, 4)) for _ in range(5)]
        pred = [[(x >> j) & 1 for x in ys+ns] for j in range(3)]
        pred += [[0]*10, [1]*10]
        advantage = max(sum(q[:5])-sum(q[5:]) for q in pred)
        # Independent yes and no marginals. All cross combinations pay.
        lo = [rng.randrange(4) for _ in ys]
        hi = [rng.randrange(10, 14) for _ in ns]
        u = [rng.randrange(5) for _ in ys]
        v = [rng.randrange(5) for _ in ns]
        M, W = 14, 4
        best = 10
        for q, amp, offset in product(pred, (0, 3, 8, 12, W+M), range(-16, 7)):
            good = [p <= a+amp*y+offset+1/8 for p, a, y in zip(u, lo, q)]
            bad = [p < a+amp*x+offset-1/8 for p, a, x in zip(v, hi, q[5:])]
            loss = 5-sum(good)+sum(bad)
            level = min(u)-max(lo)-offset-1/8
            vote = [amp*y >= level for y in q]
            assert all(not ok or take for ok, take in zip(good, vote))
            assert all(err or not take for err, take in zip(bad, vote[5:]))
            assert loss >= 5-advantage
            best = min(best, loss)
            equal += loss == 5-advantage
            trials += 1
        assert best == 5-advantage
        strict += advantage < 5
    return trials, equal, strict


def windows():
    cases = retained = 0
    for C in range(1, 9):
        for D in range(2*C+3, 2*C+19):
            G = 3*D
            for h in range(1, D-2*C):
                hits = [0]*G
                for z in range(h+C, G):
                    for j in range(z-C-h, z-C):
                        assert z+C < D+j and D+j+C < D+z and j+C < G
                        hits[j] += 1
                        cases += 1
                assert max(hits) == h
                for lost, osc in product(range(h+1), repeat=2):
                    if 2*osc+2*lost+3 <= 2*h:
                        assert h-1-lost > osc+1/4
                        retained += 1
    return cases, retained


def sweep():
    # Uniform p-position replacements. Check every possible monotone
    # mean profile by its individual unit steps.
    comparisons = sharp = 0
    for p in range(2, 10):
        for b in range(p+1, 80):
            for j in range(1, b):
                value = sum(t < j <= t+p for t in range(b-p))
                assert value <= p
                comparisons += 1
                sharp += value == p
    return comparisons, sharp


if __name__ == "__main__":
    print("threshold cases, equality, nontrivial optima", threshold())
    print("window incidences, residual gaps", windows())
    print("sweeps and sharp sweeps", sweep())
