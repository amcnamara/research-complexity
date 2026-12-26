"""Exact small checks of integrated pivotal mass and thinning in pool.md."""
from itertools import combinations
from math import comb, factorial
from random import Random


def antichains(items):
    if not items:
        yield ()
        return
    u, *tail = items
    yield from antichains(tail)
    for rest in antichains([v for v in tail if v & u != u]):
        yield (u,) + rest


def submasks(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x - 1) & mask


def pivotal():
    # On the six edges of K4, allow any monotone bit on the first five.
    edges = list(combinations(range(4), 2))
    L = len(edges)
    scale = factorial(L)
    def integral(ones, trials):
        # beta(ones+1, trials-ones+1) times the common denominator L!
        return factorial(ones)*factorial(trials-ones)*(scale//factorial(trials+1))
    masks = [sum(1 << i for i, e in enumerate(edges) if set(e) <= set(live))
             for live in combinations(range(4), 3)]
    n = comb(3, 2)
    tests = singles = helper_checks = 0
    for terms in antichains(list(range(32))):
        f = [int(any(x & t == t for t in terms)) for x in range(1 << L)]
        mass = [0]*L
        for i in range(L):
            for x, fx in enumerate(f):
                if x & (1 << i):
                    continue
                mass[i] += (f[x | (1 << i)]-fx)*integral(x.bit_count(), L-1)
                assert x.bit_count()+1-fx <= x.bit_count()+2-f[x | (1 << i)]
                helper_checks += 1
        assert sum(mass) == scale*(f[-1]-f[0])
        single = available = 0
        for live in masks:
            available += sum(weight for i, weight in enumerate(mass) if live >> i & 1)
            for x in submasks(((1 << L)-1) ^ live):
                support = [i for i in range(L) if live >> i & 1 and any(
                    f[x | y] != f[x | y | (1 << i)] for y in submasks(live ^ (1 << i)))]
                if len(support) == 1:
                    single += integral(x.bit_count(), L-n)
                    singles += 1
        assert single <= available
        assert L*available == n*len(masks)*sum(mass)
        tests += 1
    return tests, singles, helper_checks


def thinning():
    U, v = 9, 6
    rng = Random(940)
    pool = list(combinations(range(U), 2))
    trials = list(map(set, combinations(range(U), v)))
    tests = 0
    for k in range(len(pool)+1):
        for _ in range(6):
            support = rng.sample(pool, k)
            counts = [sum(i in s and j in s for i, j in support) for s in trials]
            pairs = sum(x*(x-1) for x in counts)
            assert sum(x for x in counts if x >= 2) <= pairs
            assert pairs*comb(U, 3) <= len(trials)*k*(k-1)*comb(v, 3)
            large = sum(x >= 11 for x in counts)
            assert large*comb(U, 6) <= len(trials)*comb(k, 11)*comb(v, 6)
            tests += 1
    return tests


def sizes():
    tests = 0
    for power in (2, 6):
        for v in range(24, 10024):
            V = v**power
            H = (V+1)//2 - (v+1)//2
            B = V//4
            N = comb(V, 2)
            assert B >= v and H+B <= V
            assert 3*(comb(H, 2)+H*B) >= N
            assert 3*comb(H+B, 2) <= 2*N
            assert H + (v+1)//2 == (V+1)//2
            assert v//3 + v//8 < (v+1)//2
            tests += 1
    return tests


if __name__ == "__main__":
    print("guards, single-support cases, increasing helper comparisons", *pivotal())
    print("support thinning tests", thinning())
    print("embedding sizes", sizes())
