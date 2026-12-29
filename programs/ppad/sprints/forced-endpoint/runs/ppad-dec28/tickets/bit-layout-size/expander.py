"""Length-only compiler for the expander version of the grid.

Implements the graph of Guruswami, Umans and Vadhan, CCC 2007, Eq. (1)
and Theorem 3.2. Very large constants. The small examples exercise the
graph and the packing calls separately.
"""
from functools import lru_cache
from math import isqrt

from grid import Grid
from routers import Sparse


def ceil_log(n, base):
    power, count = 1, 0
    while power < n:
        power *= base
        count += 1
    return count


def next_prime(lower):
    x = lower
    while any(x % i == 0 for i in range(2, isqrt(x)+1)):
        x += 1
    return x


def digits(v, length, p):
    out = []
    for _ in range(length):
        v, x = divmod(v, p)
        out.append(x)
    assert v == 0
    return out


def remainder(a, monic, p):
    a = list(a)
    while len(a) >= len(monic):
        lead = a.pop()
        shift = len(a)+1-len(monic)
        for j, b in enumerate(monic[:-1]):
            a[shift+j] = (a[shift+j]-lead*b) % p
    return a


@lru_cache(None)
def polynomial(p, degree):
    factors = [digits(v, r, p)+[1] for r in range(1, degree//2+1) for v in range(p**r)]
    for idx in range(p**degree):
        candidate = digits(idx, degree, p)+[1]
        if all(any(remainder(candidate, f, p)) for f in factors):
            return candidate
    raise AssertionError('Expected a monic irreducible polynomial')


def times(a, b, monic, p):
    step = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            step[i+j] += x*y
    return remainder([value % p for value in step], monic, p)


def buckets(length, cap, p, base):
    """Return the inverse adjacency lists. p is prime and base is at least 2."""
    assert 2 <= cap <= length and base >= 2
    a, b = max(2, ceil_log(length, p)), ceil_log(cap, base)
    monic = polynomial(p, a)
    neighbours = [[] for _ in range(p**(b+1))]
    for i in range(length):
        f = digits(i, a, p)
        values = list(range(p))
        for t in range(b):
            for y in range(p):
                val = 0
                for coeff in reversed(f):
                    val = (val*y+coeff) % p
                values[y] = values[y]*p+val
            if t+1 < b:
                old = f
                for _ in range(base-1):
                    f = times(f, old, monic, p)
        for v in values:
            neighbours[v].append(i)
    return neighbours


def schedule(d, radix, *, upper_only=False):
    """The returned size parameters are explicit, including all padding."""
    assert d >= 8 and radix >= 2 and radix & (radix-1) == 0
    u = 16*d*d
    log_n = (radix.bit_length()-1)*d
    h = 1 << ((log_n+u-1)//u)
    scale = 1 << ((log_n+u*u-1)//(u*u))
    lower = 8*u*u*h*scale
    p = 2*lower if upper_only else next_prime(lower)
    rounds = 3*u*u
    # p > h, so p^(b+1)/h^(b-1) is largest at b = 2u.
    ratio = p**(2*u+1)
    denom = h**(2*u-1)
    slack = rounds*((ratio+denom-1)//denom)
    return p, h, slack, rounds


def compile_grid(m, d):
    """One exact grid circuit for length m, with fixed exponent choice d."""
    assert m > 0 and d >= 8
    width = max(1, (m-1).bit_length())
    digit = (width+d-1)//d
    radix = 1 << digit
    if digit*d >= 16*d*d:
        p, h, slack, rounds = schedule(d, radix)
        if slack*radix**2 <= radix**(2*d):
            policy = Sparse(slack, rounds, lambda l, k: buckets(l, k, p, h))
            return Grid(m, digit, policy)
    # A finite initial segment for each fixed d. Use one direct read layer.
    return Grid(m, width, Sparse(1, 0, None))
