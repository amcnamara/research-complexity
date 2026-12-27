"""Optional finite improvement. Verify a concrete list by the trace of an even power."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial, isqrt
from operator import itemgetter

from exact import inverse, unrank

STEPS = 12
DEN = 1 << 20


def perm_at(u, i):
    scaled = (i+1)*factorial(u)
    return unrank(u, isqrt(2*scaled*scaled) % factorial(u))


def root_bound(num, den, degree):
    """Upward-rounded degree-th root of num/den, capped at one."""
    assert num >= 0
    if num >= den:
        return Q(1)
    lo, hi = -1, DEN
    target = num * DEN**degree
    while hi-lo > 1:
        mid = (lo+hi)//2
        if den * mid**degree >= target:
            hi = mid
        else:
            lo = mid
    return Q(hi, DEN)


def moment(u, R):
    """Return one outside the allowed range, so no improvement can be selected."""
    t = factorial(u)
    if t > 2*R*R:
        return Q(1)
    elems = list(permutations(range(u)))
    ix = {g: i for i, g in enumerate(elems)}
    moves = [perm_at(u, i) for i in range(R)]
    getters = [itemgetter(*p) for p in moves + [inverse(p) for p in moves]]
    neighbors = [[ix[get(g)] for get in getters] for g in elems]
    counts = [1]+[0]*(t-1)
    for _ in range(STEPS):
        counts = [sum(counts[y] for y in row) for row in neighbors]
    assert sum(counts) == (2*R)**STEPS
    den = (2*R)**(2*STEPS)
    num = t*sum(x*x for x in counts)-den
    return root_bound(num, den, 2*STEPS)
