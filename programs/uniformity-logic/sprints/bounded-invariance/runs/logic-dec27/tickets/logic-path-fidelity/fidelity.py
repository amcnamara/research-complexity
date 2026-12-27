"""Path compiler with dyadic allocation and explicit finite error certificate."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

from exact import Plan, exact_pair, relabel, suffix_size
from amplify import recipe, seed_perm
from moment import moment, perm_at
from generators import degree, perm
from compiler import evaluate


def dimensions(u):
    assert u >= 2
    N = 1 << (u*u)
    k = suffix_size(N)
    M = factorial(k+1)
    R, last = divmod(M, N)
    half = factorial(u)//2
    exact_count, rest = divmod(R, half)
    return k+3, N, M, exact_count*half, rest, last


def digits(n):
    """Disjoint power-of-two pieces, largest first."""
    while n:
        q = n.bit_length()-1
        yield q
        n -= 1 << q


@lru_cache(maxsize=128)
def choice(u, rest):
    loss = sum((1 << q)*recipe(u, q)[1] for q in digits(rest))
    alternate = rest*moment(u, rest)
    return alternate < loss, min(loss, alternate)


def certificate(u):
    """An exact rational upper bound on the relative error, uniform in the table."""
    _, N, M, _, rest, last = dimensions(u)
    return (Q(last)+N*choice(u, rest)[1])/M


def spread(u, q, seed):
    """Break up repeated short products with fixed permutations, keeping each norm bound."""
    plan, _ = recipe(u, q)
    if plan.h:
        return seed_perm(u, q, seed)
    p = tuple(range(u))
    for j, letter in enumerate(plan.letters(seed)):
        fixed = perm_at(u, j)
        p = tuple(fixed[x] for x in p)
        if letter < degree(u):
            move = perm(u, letter)
            p = tuple(move[x] for x in p)
    fixed = perm_at(u, plan.length + (seed >> plan.bits))
    return tuple(fixed[x] for x in p)


def fidelity(u):
    v, N, M, complete, rest, last = dimensions(u)

    def pair(rank):
        assert 0 <= rank < M
        block, g = divmod(rank, N)
        if block < complete:
            return exact_pair(u, rank % (factorial(u)*N//2))
        block -= complete
        if block < rest and choice(u, rest)[0]:
            return g, relabel(u, g, perm_at(u, block))
        for q in digits(rest):
            if block < 1 << q:
                return g, relabel(u, g, spread(u, q, block))
            block -= 1 << q
        assert block == 0 and g < last
        return g, g

    return Plan(v, M, pair)


def evaluate_path(v, arcs, E):
    """E(u, g) is the charged Boolean call on the u-by-u row-major integer g."""
    return evaluate(v, arcs, E, fidelity)
