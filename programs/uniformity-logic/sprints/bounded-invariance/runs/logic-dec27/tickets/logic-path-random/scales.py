"""Alternative traversal program with relative error O(1/m). See scales.md."""
from dataclasses import dataclass
from functools import lru_cache
from math import factorial

from traversal import path_rank, size
from amplify import base
from encoding import adjacent, relabel
from generators import degree, image, perm


LENGTH = 4096
SHORT = 18


def levels(m):
    assert m >= 2 and m & (m-1) == 0
    ell = m.bit_length()-1
    return ell, 8*ell+1, 16*ell


def layout(m):
    """Yield the scale and its pilot sizes. Scale zero denotes a coarse pair."""
    ell, r, h = levels(m)
    for i in range(ell+1):
        a = 1 << i
        for _ in range(m//a):
            yield a, tuple(1 << j for j in range(i+1))
    for _ in range(m):
        yield 0, ()


def runs(m):
    """Lengths of runs of calls. Use a refresh before each cluster except the first."""
    _, r, h = levels(m)
    for a, pilots in layout(m):
        if a:
            first = True
            for b in pilots:
                for _ in range(r):
                    yield None if first else SHORT, LENGTH*b
                    first = False
            yield h, a
            yield h, a
        else:
            yield None, 1
            yield h, 1


@dataclass(frozen=True)
class Cost:
    calls: int
    local: int
    global_steps: int


def cost(m):
    ell, r, h = levels(m)
    fine = batches = 0
    calls = 2*m
    for i in range(ell+1):
        a = 1 << i
        fine += m//a
        batches += (m//a)*r*(i+1)
        calls += (m//a)*(LENGTH*r*(2*a-1)+2*a)
    internal = calls-(fine+m)
    internal += (SHORT-1)*(batches-fine) + (h-1)*(2*fine+m)
    return Cost(calls, internal, fine+m-1)


def seed_bits(m, local_bits, global_bits):
    ell, _, _ = levels(m)
    z = cost(m)
    return z.local*local_bits + z.global_steps*global_bits + 1+3*ell


def width(n):
    c, J = base(n)
    return c*J


def choose(space, cap, local_bits, global_bits):
    """Compare bit lengths. Never compute a power of two with an infeasible exponent."""
    m, last = 2, None
    while (cap is None or cost(m).calls <= cap):
        need = seed_bits(m, local_bits, global_bits)
        if need+m.bit_length()-1 > space:
            break
        last = m, need
        m *= 2
    return last


def vertices(u, extra):
    assert extra in (1, 3)
    return size(u) if u < 2 else size(u)-3+extra


@lru_cache(maxsize=128)
def plan(u, cap=None, extra=3):
    assert u >= 2 and (cap is None or cap >= 2)
    M = factorial(vertices(u, extra))
    N = 1 << (u*u)
    return M, choose(M.bit_length()-1-u*u, cap, width(u), width(N))


def advance(u, x, seed, local, steps, alphabet):
    """One point only, even when the global action has N points."""
    n = u if local else 1 << (u*u)
    c, J = alphabet
    d = degree(n)
    for _ in range(J*steps):
        seed, letter = divmod(seed, 1 << c)
        if letter < d:
            if local:
                x = relabel(u, x, perm(u, letter))
            else:
                x = image(n, letter, x)
    return x, seed


def addresses(u, m, seed):
    N = 1 << (u*u)
    seed, x = divmod(seed, N)
    inner, outer = base(u), base(N)
    queries = []
    for gap, length in runs(m):
        if gap is None:
            if queries:
                x, seed = advance(u, x, seed, False, 1, outer)
        else:
            x, seed = advance(u, x, seed, True, gap, inner)
        queries.append(x)
        for _ in range(length-1):
            x, seed = advance(u, x, seed, True, 1, inner)
            queries.append(x)
    assert seed == 0 and len(queries) == cost(m).calls
    return queries


def scores(m, signs):
    """Return m^2*T and m*B. Process every pilot even after a hit."""
    _, r, _ = levels(m)
    feed = iter(signs)

    def read(n):
        return sum(next(feed) for _ in range(n))

    fine = coarse = 0
    for a, pilots in layout(m):
        if a:
            selected = 0
            for b in pilots:
                count = sum(b*read(LENGTH*b)**2 >= (LENGTH*b)**2 for _ in range(r))
                if not selected and 2*count > r:
                    selected = b
            value = read(a)*read(a)
            if selected == a:
                fine += (m//a)*value
        else:
            coarse += read(1)*read(1)
    assert next(feed, None) is None
    return fine, coarse


def accept(m, fine, coarse, branch, j):
    """Exact rational switch. Round up the root threshold, guarding the first slot."""
    assert 0 <= branch < m and 0 <= j < 2*m*m and -m <= coarse <= m
    if coarse == m:
        return 0
    if j == 0:
        return 1
    y = coarse*m if branch < 4*coarse-m else fine
    y = max(0, min(m*m, y))
    return int(j < m*m and (m*m-j)**2 > m*m*y)


def evaluate_rank(u, z, source, cap=None, extra=3):
    M, selected = plan(u, cap, extra)
    assert 0 <= z < M
    if selected is None:
        # Cover all adjacent swaps once. Every remaining order rejects.
        x, i = divmod(z, u-1)
        if x >= 1 << (u*u):
            return 0
        y = relabel(u, x, adjacent(u)[i])
        return int(source(u, x) != source(u, y))
    m, bits = selected
    block = 1 << (u*u+bits)
    if z >= M-M % block:
        return 0
    seed, j = divmod(z % block, 2*m*m)
    seed, branch = divmod(seed, m)
    queries = addresses(u, m, seed)
    signs = (1-2*int(source(u, x)) for x in queries)
    fine, coarse = scores(m, signs)
    return accept(m, fine, coarse, branch, j)


def evaluate(v, arcs, source, budget=None, extra=3):
    z = path_rank(v, arcs)
    if z is None:
        return 0
    for u in range(2, v):
        w = vertices(u, extra)
        if v < w:
            break
        if v == w:
            return evaluate_rank(u, z, source, None if budget is None else budget(u), extra)
    return 0
