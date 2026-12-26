"""Finite checks of the restriction barriers and the variable-threshold code."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, comb, log, perm, sqrt
from random import Random
from switching import bad_path, decode, vertices


def tail_code():
    rng = Random(997)
    edges = list(combinations(range(10), 2))
    replays = 0
    for s in range(2, 9):
        for t in range(2, s+1):
            for _ in range(100):
                live = set(rng.sample(range(10), rng.randint(s, 10)))
                env = {e: rng.randrange(2) for e in edges if not set(e) <= live}
                terms = []
                for _ in range(20):
                    group = sorted(rng.sample(range(10), s))
                    slots = list(combinations(group, 2))
                    terms.append([(e, rng.randrange(2))
                                  for e in rng.sample(slots, rng.randint(1, len(slots)))])
                path = bad_path(terms, env, t, set())
                if not path:
                    continue
                code = [(pos, values) for pos, values, _ in path]
                sat = dict(item for _, _, block in path for item in block)
                W = vertices(sat)
                r = len(W)
                assert t <= r <= s+t
                bit_cost = 2*len(path)+1+((s-1).bit_length()+1)*r+len(sat)
                assert bit_cost <= 4*r*s+1
                assert len(sat) <= r*s
                smaller = live-W
                output = {e: rng.randrange(2) for e in edges if not set(e) <= smaller}
                output.update(env | sat)
                assert decode(terms, edges, output, code)[0] == W
                replays += 1
    return replays


def pool_moments():
    cases = 0
    for b, r in [(6, 2), (9, 3), (12, 3), (12, 4)]:
        m = b//r
        blocks = [set(range(i*r, (i+1)*r)) for i in range(m)]
        for v in range(1, b+1):
            total = pairs = 0
            for chosen in combinations(range(b), v):
                k = sum(block <= set(chosen) for block in blocks)
                total += k
                pairs += k*(k-1)
                cases += 1
            ex = m*Q(perm(v, r), perm(b, r))
            assert total == ex*comb(b, v)
            assert Q(pairs, comb(b, v)) <= ex**2
    return cases


def projections():
    # Codes 0,1 are constants. 2 and 3 are live variables.
    # Check each support bound by flipping all live bits.
    tests = 0
    for pattern in product(range(4), repeat=6):
        for dual in (False, True):
            form = tuple((1-x if dual and x < 2 else x) for x in pattern)
            blocks = [form[:2], form[2:4], form[4:]]
            def outcome(a, b):
                image = [False, True, a, b]
                return any(all(image[i] for i in block) for block in blocks)
            support = (int(any(outcome(0, j) != outcome(1, j) for j in [0, 1]))
                       + int(any(outcome(j, 0) != outcome(j, 1) for j in [0, 1])))
            possible = sum(i >= 2 for block in blocks if 0 not in block for i in block)
            forced = any(block == (1, 1) for block in blocks)
            repeated = any(form.count(j) > 1 for j in (2, 3))
            assert support >= possible*(not forced)-len(form)*repeated
            tests += 1
    return tests


def parameters():
    # Diagnostics in logarithmic coordinates. No giant graph materialized.
    trials = 0
    for log_V in (100, 1000, 10000, 100000):
        mlog = log_V/2
        max_width = ceil((log(4)+mlog)/log(2))
        for i in range(1, 101):
            f = i/100
            for j in range(101):
                a = (1-f)*j/200
                q = a+f/2
                r = ceil((mlog+log(4))/log(1/q))
                assert r <= max_width
                assert mlog+(r-1)*log(q) >= -log(4)-1e-8
                assert mlog+r*log(q) <= -log(4)+1e-8
                assert log((a+f)/q) >= f/(4*q)-1e-12
                trials += 1
        s = ceil(sqrt(log_V))
        for A in (1, 2, 10, 50):
            c = 64*(A+16)
            assert log(4)+8*s*log(2)-c*s <= -c*s/2
    return trials


if __name__ == "__main__":
    print("variable thresholds", tail_code())
    print("pool subsets", pool_moments())
    print("projected formulas", projections())
    print("logarithmic diagnostics", parameters())
