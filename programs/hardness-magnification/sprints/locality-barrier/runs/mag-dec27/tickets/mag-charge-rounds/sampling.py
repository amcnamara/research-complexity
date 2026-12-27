"""Finite checks of lower.md, stages.md and depth.md on small examples."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import exp, prod
from random import Random


def kernel(side, steps):
    """Integer transition counts with multiplicity, denominator 16^steps."""
    size = side**2
    move = []
    for a in range(size):
        x, y = divmod(a, side)
        row = Counter({a: 8})
        for sign, shift in product((-1, 1), range(2)):
            row[((x + sign*(2*y + shift)) % side)*side + y] += 1
            row[x*side + (y + sign*(2*x + shift)) % side] += 1
        assert sum(row.values()) == 16
        move.append(row)
    rows = []
    for a in range(size):
        w = [int(j == a) for j in range(size)]
        for _ in range(steps):
            v = [0]*size
            for j in range(size):
                for i, count in move[j].items():
                    v[i] += w[j]*count
            w = v
        assert sum(w) == 16**steps
        rows.append(w)
    assert all(rows[i][j] == rows[j][i] for i, j in product(range(size), repeat=2))
    return rows


def walk():
    # 19/20 is a strict upper bound on the lazy walk's stated spectral estimate.
    rng = Random(1227)
    side, k = 4, 180
    size = side**2
    short = kernel(side, 1)
    assert short[0][-1] == 0  # A nonempty second set can have zero success.
    rows = kernel(side, k)
    eps = F(19, 20)**k
    trials = 0
    for r, count in product([1, 2, 5, 8], [2, 4, 8, 13, 16]):
        a = F(count, size)
        assert eps <= a/1000
        for _ in range(15):
            ordinary = weighted = [1]*size
            upper = F(1)
            for j in range(r):
                eligible = rng.sample(range(size), count)
                marks = set(rng.sample(eligible, rng.randrange(count+1)))
                v = F(len(marks), count)
                if j:
                    ordinary = [sum(x*y for x, y in zip(row, ordinary)) for row in rows]
                    weighted = [sum(x*y for x, y in zip(row, weighted)) for row in rows]
                ordinary = [x * int(i in eligible) for i, x in enumerate(ordinary)]
                weighted = [x * (2 - (i in marks)) * int(i in eligible)
                            for i, x in enumerate(weighted)]
                upper *= (1 - v/2 + eps/a) / (1 - 2*eps/a)
            assert F(sum(ordinary), size * 16**(k*(r-1))) >= (a-2*eps)**r
            assert F(sum(weighted), 2**r * sum(ordinary)) <= upper
            trials += 1
    # Full-density endpoint in the multiplicative estimate before smoothing.
    e = .001
    ratio = (1 + 2*e)/(1 - 2*e)
    assert exp(4*e) < ratio < exp(5*e)
    print('weighted paths', trials, 'unpowered failure and coefficient check passed')


def smooth():
    trials = 0
    for g in range(2, 7):
        for marks in product((0, 1, 2), repeat=g):
            factors = [1-F(m, 4) for m in marks]
            for k in range(1, g+1):
                all_products = [prod(a) for a in combinations(factors, k)]
                assert sum(all_products) / len(all_products) <= (sum(factors)/g)**k
                trials += 1
    print('without replacement', trials)


# Two blocks of three cells each. Both stages occur in every cell.
# The matching crosses blocks. The second-stage flags may depend on
# earlier hidden bits wherever the second output itself is constant.
G = 3
cells = range(G)
blocks = range(2)


def flags(t, z, x):
    out = set()
    for j in cells:
        side = (z + j) % 2
        if t == 1:
            if j == 0:
                side ^= x.get((0, z, 0), 0)
            else:
                side ^= x.get((0, 1 - (z + j) % 2, j), 0)
        out.add((t, side, j))
    return out


def observe(z, x):
    result = []
    for t in range(2):
        marked = flags(t, z, x)
        for j in cells:
            if t == 1 and j == 0:
                result.append(x.get((1, 0, j), 0) & x.get((1, 1, j), 0))
            else:
                side = int((t, 0, j) in marked)
                result.append(x.get((t, side, j), 0))
    return tuple(result)


def subsets(s):
    return (u for k in range(len(s)+1) for u in combinations(s, k))


def stages():
    stat = Counter()
    for z in blocks:
        moment = F(0)
        for alloc in product(permutations(cells, 2), repeat=2):
            visits = [{(t, b, alloc[b][t]) for b in blocks} for t in range(2)]
            double = {t for t in range(2) if alloc[0][t] == alloc[1][t]}
            support = sorted(site for t in range(2) if t not in double for site in visits[t])
            stat['allocations'] += 1
            stat['deleted_pairs'] += len(double)
            fibers = defaultdict(list)
            for bits in product(blocks, repeat=len(support)):
                x = dict(zip(support, bits))
                hits = set()
                charge = F(1)
                for t in range(2):
                    available = [{j for j in cells if j not in alloc[b][:t]} for b in blocks]
                    marked = flags(t, z, x)
                    hits |= marked & visits[t]
                    average = prod(1 - F(sum((t, b, j) in marked for j in available[b]),
                                         2*len(available[b])) for b in blocks)
                    charge *= F(1, 2**len(marked & visits[t])) / average
                moment += charge / 2**len(support)
                kept = hits & set(support)
                assert len(kept) >= len(hits) - 2*len(double)
                o = observe(z, x)
                for toggle in subsets(kept):
                    y = {site: v ^ int(site in toggle) for site, v in x.items()}
                    assert observe(z, y) == o
                    stat['toggle_checks'] += 1
                fibers[o].append(len(kept))
            total = F(0)
            for counts in fibers.values():
                assert len(counts) >= 2**max(counts)
                total += sum(F(1, 2**w) for w in counts)
                stat['varying'] += min(counts) != max(counts)
            assert total >= len(fibers)
            stat['fibers'] += len(fibers)
        assert moment == 36  # Unit compensated expectation over all allocations.
    assert stat['varying'] > 0
    print('stages', dict(sorted(stat.items())))


def bypass():
    # Singles at the common background are insufficient if the second
    # merger sees the first raw directly, bypassing its own merger.
    def bad(a, b):
        return 0, a & b
    assert bad(1, 0) == bad(0, 1) == bad(0, 0) != bad(1, 1)
    print('bypass counterexample passed')


if __name__ == '__main__':
    walk()
    smooth()
    stages()
    bypass()
