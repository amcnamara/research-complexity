"""Finite checks on labels, without modeling the lower-bound premises."""
from itertools import product, permutations
from collections import Counter
from random import Random

rng = Random(8904)
stat = Counter()


def test_scalar(weights, nonlinear, spread):
    m = len(weights)
    n = m//3
    M = 2**16
    A = 2 if nonlinear else 1
    # 0 is top. The two proper successes have different possible effects.
    small = [rng.randrange(1, t+1) for t in weights]
    data = {0: [0]*m, 1: small, 2: weights}

    def score(w):
        z = sum(data[x][i] for i, x in enumerate(w))
        return z + (min(z, sum(weights)//2) if nonlinear else 0)

    # Use loss throughout the code. The bounded second count breaks ties.
    def label(w):
        return (score(w)//spread)*2 + sum(x == 1 for x in w) + sum(x == 2 for x in w)

    B = m
    def step(w, i):
        assert not w[i]
        opts = [w[:i]+(x,)+w[i+1:] for x in (1, 2)]
        loss = max(map(label, opts))
        assert loss > label(w)
        assert loss < M
        return [v for v in opts if label(v) == loss]

    def walk(w, order, seen):
        if not order:
            yield seen
        else:
            for v in step(w, order[0]):
                yield from walk(v, order[1:], seen+(label(v),))

    zero = (0,)*m
    q = min(n, weights[m-n]//(A*weights[n-1]))
    assert q <= B+M//n
    w = zero
    for i in range(m-n, m):
        v = w
        for t in range(q):
            v = step(v, t)[0]
        full = w[:i]+(2,)+w[i+1:]
        assert score(full) >= score(v)
        s = step(w, i)[0]
        assert label(s) >= label(w)+q-B
        w = s
        stat['heavy moves'] += 1
    # With a monotone transform the largest loss at each task works.
    for order in permutations(range(n, 2*n)):
        for chain in walk(zero, order, (0,)):
            assert all(a < b for a, b in zip(chain, chain[1:]))
            stat['middle executions'] += 1


def packed_schedules():
    # Nonvacuous shared bins. Two score tracks may use different step sizes,
    # different end labels and very large common jumps.
    for _ in range(120):
        m = 1024
        B = rng.randrange(3)
        q = 2
        D = (B+2)*q+2*B+1
        runs = []
        for t in range(10):
            score = 0
            seen = []
            for j in range(m+1):
                # Loss to date, monotone step floor, and bounded tie noise.
                x = 4*score + (4000 if score >= 212 else 0) + rng.randrange(B+1)
                seen.append(x)
                score += 1 + rng.randrange(2)
            runs.append(seen)
        ref = min(runs, key=lambda p: p[-1])
        for b in range(5, 11):
            freq = Counter(a >> b for a in ref)
            heavy = {v for v, f in freq.items() if f >= D}
            for row in runs:
                assert heavy <= {x >> b for x in row}
                stat['forced bin hits'] += len(heavy)


def margins():
    # Check all monotone label ties with bounded reversal on short score lists.
    for p in product(range(6), repeat=4):
        u, v, w, z = p
        for B in range(3):
            if u <= v+B or w <= z+B:
                continue
            for a, b, c, d in product(range(4), repeat=4):
                if a <= b and u > v+B or c <= d and w > z+B:
                    continue
                if b >= c+1:
                    assert a > d+1
                stat['margin comparisons'] += 1


if __name__ == "__main__":
    for _ in range(20):
        weights = sorted(rng.randint(1, 80) for _ in range(15))
        for nonlinear in (False, True):
            test_scalar(weights, nonlinear, rng.randrange(1, 63))
    packed_schedules()
    margins()
    print(dict(stat))
