"""Exact arithmetic stress tests for construction.md. Python 3, no packages."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb

# L, R, C as row-major coefficient arrays for a 2 by 2 block.
BASE = [
    ((1, 0, 0, 1), (1, 0, 0, 1), (1, 0, 0, 1)),
    ((0, 0, 1, 1), (1, 0, 0, 0), (0, 0, 1, -1)),
    ((1, 0, 0, 0), (0, 1, 0, -1), (0, 1, 0, 1)),
    ((0, 0, 0, 1), (-1, 0, 1, 0), (1, 0, 1, 0)),
    ((1, 1, 0, 0), (0, 0, 0, 1), (-1, 1, 0, 0)),
    ((-1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 0, 1)),
    ((0, 1, 0, -1), (0, 0, 1, 1), (1, 0, 0, 0)),
]


def kron(a, x, n):
    return tuple((i*n+r, j*n+s, c*w)
                 for k, c in enumerate(a) if c
                 for i, j in [divmod(k, 2)] for r, s, w in x)


@cache
def leaves(t):
    if t == 1:
        return [(((0, 0, 1),),)*3]
    assert t % 2 == 0
    return [tuple(kron(a, x, t//2) for a, x in zip(block, child))
            for block in BASE for child in leaves(t//2)]


def check_tensor(t):
    """Compare every coefficient of every output against the naïve product."""
    actual = Counter()
    for left, right, pattern in leaves(t):
        assert sum(abs(w) for _, _, w in left) <= t
        for (a, b, x), (c, d, y), (e, f, z) in product(left, right, pattern):
            actual[a, b, c, d, e, f] += x*y*z
    assert {key: n for key, n in actual.items() if n} == {
        (i, k, k, j, i, j): 1 for i, k, j in product(range(t), repeat=3)}
    assert len(leaves(t)) == 7**(t.bit_length()-1)


def ceil_div(u, v):
    return -(-u//v)


def check_cap(u):
    t = 2
    while t**t < u**4:
        t *= 2
    base = 2*t*t+1
    lo, hi = 0, u.bit_length()
    while lo+1 < hi:
        mid = (lo+hi)//2
        if base**mid <= u:
            lo = mid
        else:
            hi = mid
    g = lo
    assert (t//2)**(t//2) < u**4 <= t**t
    assert base**g <= u < base**(g+1)
    s = (ceil_div(u, t*g)*ceil_div(u, t)*7**(t.bit_length()-1)
         if g else u*u)
    fast = s < u*u
    readings = s if fast else u*u
    stored = s*base**g if fast else u*u
    assert readings <= u**2 and stored+1 <= u**3
    if fast:
        assert readings+1 <= u**2
    return t, g, fast, 10000*readings//(u*u)


def selected(a, t, g):
    """List indices and coefficient vectors. No W or output coordinate input."""
    u = len(a)
    assert all(0 <= value < t**t for value in a)
    for p in range(ceil_div(u, t*g)):
        for q in range(ceil_div(u, t)):
            for lam, (left, right, _) in enumerate(leaves(t)):
                v = tuple(sum(c*(a[h]//(t**k) % t)
                              for i, k, c in left
                              if (h := (p*t+i)*g+r) < u) for r in range(g))
                assert all(-t*t <= x <= t*t for x in v)
                coef = [0]*u
                for k, j, c in right:
                    if q*t+j < u:
                        coef[q*t+j] += c*t**k
                yield (p, q, lam, v), coef


def dictionary_entry(u, t, key):
    """Return the support with integer weights, using only the fixed table index."""
    p, q, lam, v = key
    g = len(v)
    return {((p*t+i)*g+r, q*t+j): c*x
            for i, j, c in leaves(t)[lam][2] for r, x in enumerate(v)
            if c*x and (p*t+i)*g+r < u and q*t+j < u}


def check_query(a, t, g, mix=False):
    u = len(a)
    # With mixing, H = den I - 1 w^T and den H^-1 = I + 1 w^T.
    w = [(4*t**t)**(i+1) for i in range(u)] if mix else [0]*u
    den = 1 + sum(w)
    offset = (u+1)*den*t*t+1
    indices = set()
    recovered = Counter()
    offset_coef = [0]*u
    for key, coef in selected(a, t, g):
        assert key not in indices
        indices.add(key)
        matrix = dictionary_entry(u, t, key)
        if mix:
            dot = sum(x*y for x, y in zip(w, coef))
            coef = [x+dot for x in coef]
            assert not any(coef) or all(coef)
            rows = [sum(matrix.get((i, j), 0) for j in range(u)) for i in range(u)]
            matrix = {(i, j): den*matrix.get((i, j), 0)-rows[i]*w[j]+offset
                      for i, j in product(range(u), repeat=2)}
            assert all(matrix.values())
            for l, x in enumerate(coef):
                offset_coef[l] -= x
        for (i, j), value in matrix.items():
            for l, x in enumerate(coef):
                if x:
                    recovered[i, j, l] += x*value
    assert len(indices) == ceil_div(u, t*g)*ceil_div(u, t)*len(leaves(t))
    for i, j, l in product(range(u), repeat=3):
        # This checks every W coordinate and every standard basis z.
        assert recovered[i, j, l]+offset_coef[l]*offset == (den*a[i] if j == l else 0)


def check_small_family(u):
    """Tabulate u^2 arbitrary queries. Check every matrix-unit test."""
    family = [(x, y) + (0,)*(u-2) for x, y in product(range(u), repeat=2)]
    bank = {(a, j): {(i, j): w for i, w in enumerate(a) if w}
            for a in family for j in range(u)}
    assert len(bank) == u**3
    for a, j in bank:
        direct = [(i, j) for i in range(u)]
        assert len(set(direct)) == u
        for r, c in product(range(u), repeat=2):
            assert bank[a, j].get((r, c), 0) == (a[r] if (r, c) in direct else 0)


def main():
    assert __debug__, "run with assertions enabled"
    for t in (1, 2, 4, 8, 16):
        check_tensor(t)
    print("full coefficient tensors through t=16")
    # Small instances of the identity use toy alphabets and forced tiles.
    for a in product(range(4), repeat=5):
        check_query(a, 2, 2)
    for a in product(range(4), repeat=3):
        check_query(a, 2, 2, mix=True)
    for x in range(256):
        check_query(tuple((x+71*i) % 256 for i in range(9)), 4, 2)
    for t, g, u in ((2, 3, 7), (4, 2, 9), (8, 2, 5)):
        maximum = t**t-1
        for a in ([0]*u, [maximum]*u, [maximum*(i % 2) for i in range(u)],
                  [1]+[0]*(u-2)+[maximum]):
            check_query(a, t, g, mix=True)
    print("1024 exhaustive and 256 structured queries, 64 exhaustive and 12 boundary dense tests")
    # Real alphabet, forced tiles before fallback, all layers incl. high zeros.
    for u in (2, 3, 4, 5, 7, 9):
        t = check_cap(u)[0]
        for x in sorted({0, u**4-1} | {t**k for k in range(t) if t**k < u**4}):
            check_query([x if i % 2 else u**4-1-x for i in range(u)], t, 2)
    for u in range(2, 10001):
        check_cap(u)
    for m in (14, 15, 16, 17):
        n = m*(1 << m)//4
        for change in (-1, 0, 1):
            t, g, fast, ratio = check_cap((1 << n)+change)
            print(f"u=2^{n}{change:+d}, t={t}, g={g}, fast={fast}, floor(10000 reads/u^2)={ratio}")
            if m >= 16 and change <= 0:
                assert fast
    for u in (2, 3, 7, 8):
        check_small_family(u)
    for u in (8, 9, 16, 31, 32, 64):
        assert comb(u**3, 3*u) > u**(4*u)
        h = u//2
        assert u*(u**3)**h*(u**4)**h < (u**4)**u
    print("all checks passed")


if __name__ == "__main__":
    main()
