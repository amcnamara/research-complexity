"""One rank, a randomly selected level, and a bounded telescoping correction.

The full main schedule is asymptotic. See sampling.md for the resource proof.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import islice
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "logic-path-random"))
from scales import advance, base, path_rank, vertices, width
from encoding import adjacent, relabel


FIRST = 8


def repetition(ell):
    return (1 << 18)*ell


def gap(ell):
    return 64*ell


def level(ell, digit):
    """Probabilities 2^(FIRST-j) above FIRST. One residual code for FIRST."""
    assert 0 <= digit < 1 << (ell-FIRST)
    return ell+1-digit.bit_length() if digit else FIRST


def layout(j):
    for i in range(j+1):
        yield 4**i, 4**(j-i)


def counts(ell, j):
    r, h = repetition(ell), gap(ell)
    clusters = calls = 0
    for a, k in layout(j):
        clusters += k
        calls += k*r*((10*a-1)//3)
    local = 2*h + calls-clusters + 2*clusters*(h-1)
    global_steps = (clusters+1)*h
    return 4+calls, local, global_steps


def mean_cost(ell):
    total = counts(ell, FIRST)[0]
    for j in range(FIRST+1, ell+1):
        total += (1 << (ell-j))*counts(ell, j)[0]
    return Q(total, 1 << (ell-FIRST))


def bits(ell, inner, outer):
    _, a, b = counts(ell, ell)
    return (ell-FIRST)+4*ell+inner*a+outer*b


def choose(space, cap, inner, outer):
    ell, last = FIRST, None
    while True:
        need = bits(ell, inner, outer)
        if need+2*ell > space or (cap is not None and mean_cost(ell) > cap):
            return last
        last = ell, need
        ell += 1


@lru_cache(maxsize=128)
def design(u, cap=None):
    """The optional cap is on expectation. The worst case remains polynomial."""
    assert u >= 2 and (cap is None or cap >= 2)
    total = factorial(vertices(u, 3))
    space = total.bit_length()-1-u*u
    return total, choose(space, cap, width(u), width(1 << (u*u)))


def strides(ell, j):
    """Gap before each sign. Negative denotes a global gap, zero the start."""
    h, r = gap(ell), repetition(ell)
    yield from (0, h, -h, h)
    for a, k in layout(j):
        for _ in range(k):
            yield -h
            yield from (1 for _ in range(r*((4*a-1)//3)-1))
            for _ in range(2):
                yield h
                yield from (1 for _ in range(r*a-1))


def addresses(u, ell, j, seed):
    """A stream independent of all replies. High bits unused on shorter levels."""
    N = 1 << (u*u)
    seed, x = divmod(seed, N)
    inner, outer = base(u), base(N)
    for stride in strides(ell, j):
        if stride:
            x, seed = advance(u, x, seed, stride > 0, abs(stride),
                              inner if stride > 0 else outer)
        yield x


def cluster(signs, a, r):
    """The score in units of 1/(r^2*a). No early exits after a pilot hits."""
    s = 1
    selected = 0
    while s*s <= a:
        n = r*s*s
        vote = s*abs(sum(next(signs) for _ in range(n))) >= n
        if vote and not selected:
            selected = s*s
        s *= 2
    left = sum(next(signs) for _ in range(r*a))
    right = sum(next(signs) for _ in range(r*a))
    return min(9*r*r*a, max(0, left*right)) if selected == a else 0


def scores(ell, j, signs):
    """Every score uses common denominator R^2 M."""
    R, M = repetition(ell), 4**ell
    signs = iter(signs)
    rows = [[cluster(signs, a, R)*(M//a) for _ in range(k)] for a, k in layout(j)]
    assert next(signs, None) is None
    return rows


def units(num, den, K):
    """Floor of 2 K / ((1+sqrt(z))(3+z)), where z=min(num/den,2)."""
    assert num >= 0 and den > 0 and K >= 1
    num = min(num, 2*den)
    lo, hi = 0, K+1
    while hi-lo > 1:
        j = (lo+hi)//2
        b = j*(3*den+num)
        a = 2*K*den-b
        if a >= 0 and a*a*den >= b*b*num:
            lo = j
        else:
            hi = j
    return lo


def subsums(row):
    """Count retained sums for one quarter of the indexed entries."""
    n = len(row)//4
    assert n > 0 and 4*n == len(row)
    if min(row) == max(row):
        return Counter({row[0]*n: comb(len(row), n)})
    counts = [Counter() for _ in range(n+1)]
    counts[0][0] = 1
    for i, value in enumerate(row):
        for k in range(min(i+1, n), 0, -1):
            for s, c in counts[k-1].items():
                counts[k][s+value] += c
    return counts[n]


def single_units(num, den, K):
    """Single-pair variant. Floor of K/(1+sqrt(min(num/den,2)))."""
    assert num >= 0 and den > 0 and K >= 1
    num = min(num, 2*den)
    lo, hi = 0, K+1
    while hi-lo > 1:
        i = (lo+hi)//2
        if (K-i)**2 * den >= i*i*num:
            lo = i
        else:
            hi = i
    return lo


def average_smaller(rows, den, K, payoff=units):
    """Drop the last row and average the coarse payoff over all quarter subsets."""
    sums = Counter({0: 1})
    for row in rows[:-1]:
        local = subsums(row)
        combined = Counter()
        for x, c in sums.items():
            for y, d in local.items():
                combined[x+y] += c*d
        sums = combined
    return Q(sum(n*payoff(4*x, den, K) for x, n in sums.items()), sum(sums.values()))


def threshold(ell, j, rows, single=False):
    payoff = single_units if single else units
    R, M = repetition(ell), 4**ell
    K, denominator = M*M, R*R*M
    start = sum(sum(row[:k]) for row, (_, k) in zip(rows, layout(FIRST)))
    y = payoff(start, denominator*4**FIRST, K)
    if j > FIRST:
        den = denominator*4**j
        fine = payoff(sum(map(sum, rows)), den, K)
        correction = fine - average_smaller(rows, den, K, payoff)
        if single:
            assert correction <= 1
            correction = min(0, correction)
        y += (1 << (j-FIRST))*correction
    if single:
        assert K <= 3*y and y <= K
    else:
        assert K//16 <= y <= 3*K//4
    return y//1


def evaluate_rank(u, z, source, cap=None, adaptive=False, single=False):
    """With adaptive=True skip the remaining calls if the trigger rejects."""
    total, choice = design(u, cap)
    assert 0 <= z < total
    if choice is None:
        g, i = divmod(z, u-1)
        if g >= 1 << (u*u):
            return 0
        h = relabel(u, g, adjacent(u)[i])
        return int(source(u, g) != source(u, h))
    ell, need = choice
    block = 1 << (u*u+need)
    if z >= total-total % block:
        return 0
    seed, digit = divmod(z % block, 1 << (ell-FIRST))
    seed, coin = divmod(seed, 1 << (4*ell))
    j = level(ell, digit)
    stream = addresses(u, ell, j, seed)
    if single:
        # Skip both calls of the first pair, preserving the remaining walk law.
        stream = islice(stream, 2, None)
    if not adaptive:
        stream = iter(list(stream))
    signs = (1-2*int(source(u, x)) for x in stream)
    trigger = tuple(islice(signs, 2 if single else 4))
    if trigger[::2] == trigger[1::2]:
        if not adaptive:
            for _ in signs:
                pass
        return 0
    return int(coin < threshold(ell, j, scores(ell, j, signs), single))


def evaluate(v, arcs, source, budget=None, adaptive=False, single=False):
    """Source is the charged Boolean callback on a row-major digraph matrix."""
    rank = path_rank(v, arcs)
    if rank is not None:
        for u in range(2, v):
            size = vertices(u, 3)
            if v < size:
                break
            if v == size:
                return evaluate_rank(u, rank, source, None if budget is None else budget(u),
                                     adaptive, single)
    return 0
