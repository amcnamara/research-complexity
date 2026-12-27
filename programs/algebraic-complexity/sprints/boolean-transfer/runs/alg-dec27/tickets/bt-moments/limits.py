"""Checks for (28)-(32), including arbitrary asymmetric intermediate moments."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from random import Random


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def density(rows):
    n = len(rows)
    assert all(x >> i & 1 for i, x in enumerate(rows))
    weights = list(map(int.bit_count, rows))
    r = rank(rows)
    assert n*n <= sum(weights)*r
    assert sum(Fraction(1, w) for w in weights) <= r
    return r


def matrices():
    count = 0
    for n in range(1, 5):
        options = [[x for x in range(1 << n) if x >> i & 1] for i in range(n)]
        for rows in product(*options):
            density(rows)
            count += 1
    print("all binary matrices with nonzero diagonal through side four:", count)


def upper(f):
    out = f[:]
    step = 1
    while step < len(out):
        for i in range(0, len(out), step*2):
            for j in range(i, i+step):
                out[j] ^= out[j+step]
        step *= 2
    return out


def families(seed):
    # Four seams, four labels, cap two, excess eight. All free moments
    # (including outside budget) are independent choices. Invert the
    # table to get actual correlated evaluations. Also use one sparse
    # partition rule where its small support affects the ranks directly.
    rng = Random(seed)
    m, q, k, h = 4, 4, 2, 8
    if not seed:
        # Equivalence classes on {0,1} and {2,3}, one choice per seam.
        nodes = bytearray(1 << (m*q))
        for choice in product((3, 12), repeat=m):
            nodes[sum(x << (q*i) for i, x in enumerate(choice))] = 1
        mu = upper(nodes)
    else:
        mu = bytearray(1 << (m*q))
        for S in range(len(mu)):
            counts = [((S >> (q*i)) & 15).bit_count() for i in range(m)]
            if all(counts) and sum(counts) <= m+h:
                if max(counts) > k:
                    continue
                if max(counts) == 1:
                    mu[S] = 1
                    continue
            mu[S] = rng.randrange(2)
        nodes = upper(mu)
    assert upper(nodes) == mu
    T = sum(nodes)
    active = list(range(m))
    state = {}
    for p in product(range(q), repeat=m):
        x = sum(1 << (q*i+v) for i, v in enumerate(p))
        state[x] = x
    summary = []
    for j in range(2):
        assert all(mu[w] and w.bit_count() <= m+j*m for w in state.values())
        rows, unions, mult = [], {}, Counter()
        for a, w in state.items():
            row = 0
            for col, b in enumerate(state):
                v = w | b
                assert v.bit_count() <= m+(j+1)*m
                if mu[v]:
                    row |= 1 << col
                    unions[a | b] = v
                    mult[a | b] += 1
            rows.append(row)
        r = density(rows)
        assert r <= T
        assert all(n <= 3**v.bit_count() for v, n in mult.items())
        assert len(unions)*3**(2*m)*T >= len(state)**2
        half = len(active)//2
        copies = []
        for keep in (active[:half], active[half:]):
            mask = sum(15 << (q*i) for i in keep)
            copies.append(({x & mask: w for x, w in unions.items()}, keep))
        prev = len(state)
        state, active = max(copies, key=lambda c: len(c[0]))
        assert len(state)**2 >= len(unions)
        for x, w in state.items():
            assert all(((x >> (q*i)) & 15).bit_count() <= 2**(j+1) for i in active)
            assert mu[w] and w.bit_count() <= m+h
            assert all(0 < ((w >> (q*i)) & 15).bit_count() <= k for i in range(m))
        summary.append((prev, r, sum(mult.values()), len(unions), len(state)))
    assert len(state) <= q**k
    print("support and (N,rank,pairs,unions,next):", T, summary)


def adaptation(q, m, k, h):
    basis = []
    target = 0
    for choices in product(range(1, 1 << q), repeat=m):
        sizes = list(map(int.bit_count, choices))
        if sum(sizes) > m+h or 1 < max(sizes) <= k:
            continue
        if max(sizes) == 1:
            target |= 1 << len(basis)
        basis.append(sum(x << (q*i) for i, x in enumerate(choices)))
    rows = sorted({sum(1 << i for i, s in enumerate(basis) if x & s == s)
                   for x in range(1 << (q*m))}-{0})
    short = fibers = 0
    for t in range(1+len(rows)):
        sets = list(combinations(rows, t))
        if any(rank(group) == rank((*group, target)) for group in sets):
            # A minimum spanning set uses every row with coefficient one.
            assert any(xor(group) == target for group in sets)
            print("adaptive test (q,m,k,h), optimum, shorter lists, fibers:",
                  (q, m, k, h), t, short, fibers)
            return
        for group in sets:
            outcomes = defaultdict(int)
            for f in range(1 << len(basis)):
                reply = tuple((x & f).bit_count() % 2 for x in group)
                outcomes[reply] += (-1)**((target & f).bit_count() % 2)
            assert not any(outcomes.values())
            short += 1
            fibers += len(outcomes)
    raise AssertionError("no rule")


def xor(group):
    result = 0
    for u in group:
        result ^= u
    return result


if __name__ == "__main__":
    matrices()
    for seed in (0, 271226, 271227, 271228):
        families(seed)
    for case in [(2, 2, 1, 1), (2, 2, 1, 2), (3, 1, 2, 2), (3, 1, 1, 2)]:
        adaptation(*case)
