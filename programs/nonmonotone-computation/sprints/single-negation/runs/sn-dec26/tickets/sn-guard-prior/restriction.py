"""Finite checks for the threshold obstruction. Python 3.10+, standard library."""

from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache


def parity_pair(bits):
    """Positive formula on twice as many ports. Port order is odd, even."""
    if len(bits) == 1:
        return bits[0]
    mid = len(bits) // 2
    a, b = parity_pair(bits[:mid])
    c, d = parity_pair(bits[mid:])
    return ((a & d) | (b & c), (a & c) | (b & d))


def lift():
    count = 0
    for n in range(1, 11):
        for x in product(range(2), repeat=n):
            parity = sum(x) % 2
            assert parity_pair([(v, 1-v) for v in x]) == (parity, 1-parity)
            count += 1
    # The parity restriction is used only in the adverse test. The independent
    # inputs must define a positive, total outer function before restriction.
    edges = 0
    for x in product(range(2), repeat=8):
        f = parity_pair(list(zip(x[::2], x[1::2])))[0]
        for i in range(len(x)):
            if not x[i]:
                y = x[:i] + (1,) + x[i+1:]
                assert f <= parity_pair(list(zip(y[::2], y[1::2])))[0]
                edges += 1
    return count, edges


def dnfs(n, w):
    """Truth tables packed into integers, including both constants."""
    words = range(1 << n)
    fs = {0}
    for size in range(w + 1):
        for support in combinations(range(n), size):
            mask = sum(1 << i for i in support)
            for v in words:
                if (v & mask) == v:
                    term = sum(1 << x for x in words if (x & mask) == v)
                    fs |= {table | term for table in fs}
    return fs


def restrict(table, pattern):
    free = [i for i, b in enumerate(pattern) if b == 2]
    start = sum(1 << i for i, b in enumerate(pattern) if b == 1)
    out = 0
    for j in range(1 << len(free)):
        i = start + sum(1 << i for k, i in enumerate(free) if j >> k & 1)
        out |= ((table >> i) & 1) << j
    return out


@lru_cache(None)
def depth(table, n):
    if table in (0, (1 << (1 << n)) - 1):
        return 0
    return 1 + min(max(depth(restrict(table, (2,)*i + (b,) + (2,)*(n-i-1)), n-1)
                       for b in (0, 1)) for i in range(n))


def alt(table, n):
    return sum((-1)**x.bit_count() * ((table >> x) & 1) for x in range(1 << n))


def switching():
    n, w, rho = 3, 2, F(1, 64)
    tries = cancels = 0
    fs = dnfs(n, w)
    for f in fs:
        dist = [F(0)] * (n+1)
        for pat in product(range(3), repeat=n):
            k = pat.count(2)
            g = restrict(f, pat)
            h = depth(g, k)
            dist[h] += rho**k * ((1-rho)/2)**(n-k)
            if h < k:
                assert alt(g, k) == 0
                cancels += 1
            tries += 1
        assert sum(dist) == 1
        for t in range(1, n+1):
            assert sum(dist[t:]) <= (5*rho*w)**t
    # The strict depth inequality matters, including for the parity sign.
    for k in range(1, 6):
        f = sum((x.bit_count() % 2) << x for x in range(1 << k))
        assert depth(f, k) == k and alt(f, k) == -(1 << (k-1))
    return len(fs), tries, cancels


def constants():
    # Exact inequalities on a sparse grid of even outer dimensions. Use the
    # largest relay parameter in the new range and one well inside it.
    from math import isqrt
    cases = 0
    for e in range(32, 201):
        d = 1 << e
        cap = isqrt((d*e)//4096)
        for k in (cap, cap // 2):
            if k < 128*(e+1) or 4000*k > d:
                continue
            w = (10*k + e-1)//e
            assert 5*F(4*k, d)*w <= F(1, 16)
            assert (4*e+1)*w <= 55*k and (6*e+2)*w <= 88*k
            assert k - (2*e+1)*w <= -19*k
            assert 2*k < d//2 and k >= 8
            cases += 1
    return cases


if __name__ == "__main__":
    print("Parity restrictions and full-cube edges", *lift())
    print("DNFs, restrictions, strict-depth cancellations", *switching())
    print("Full-depth parity controls", 5)
    print("Parameter checks", constants())
