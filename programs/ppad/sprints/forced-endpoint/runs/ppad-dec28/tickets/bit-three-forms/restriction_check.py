"""Finite identities for the common restriction. Only standard Python is needed."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def subsets(n, d):
    return [sum(1 << i for i in t) for t in combinations(range(n), d)]


def parity(x):
    return (-1) ** x.bit_count()


def transform(a):
    b = list(map(Q, a))
    step = 1
    while step < len(a):
        for j in range(len(a)):
            if j & step:
                b[j-step], b[j] = (b[j-step]+b[j])/2, (b[j-step]-b[j])/2
        step *= 2
    return b


def moments(n, u):
    h = transform(u)
    energy = sum(x*x for x in h)
    assert energy*len(u) == sum(x*x for x in u)
    d = max(i.bit_count() for i, c in enumerate(h) if c)
    projections = 0
    for s in range(1, n+1):
        total = sum(x*x*comb(i.bit_count(), s) for i, x in enumerate(h))
        assert total <= comb(d, s)*energy
        for mask in subsets(n, s):
            exact = sum(x*x for i, x in enumerate(h) if mask & i == mask)
            samples = [k for k in range(1 << n) if k & mask == k]
            assert exact == sum(sum(parity(i)*u[j | i] for i in samples)**2
                                for j in range(1 << n) if not j & mask) / Q(1 << (n+s))
            projections += 1
    return projections


def transfer(n, f, g):
    """Use z=(4,8), z'=(4,6) and 2z-z'=(4,10) in the identities."""
    raw = [[abs(a)**4*abs(b)**v for a, b in zip(f, g)] for v in [6, 8, 10]]
    laws = [[Q(w, sum(h)) for w in h] for h in raw]
    ratio = Q(sum(raw[0])*sum(raw[2]), sum(raw[1])**2)
    assert sum(y*y/x for x, y in zip(*laws[:2])) == ratio
    cases = 0
    for r in range(1, n//2+1):
        for mask in subsets(n, r):
            masses = []
            for b in range(1 << n):
                if b & mask:
                    continue
                indices = [b | s for s in range(1 << n) if s & mask == s]
                x, y, z = [sum(v[i] for i in indices) for v in laws]
                assert y*y <= x*z*ratio
                assert y/x == Q(sum(raw[1][i] for i in indices)*sum(raw[0]),
                                 sum(raw[0][i] for i in indices)*sum(raw[1]))
                local = [f[i]**2*g[i]**3 for i in indices]
                a = transform(local)
                loss = sum(w*w for j, w in enumerate(a) if j.bit_count() > r//4)
                bound = sum(w*w*comb(j.bit_count(), r//4+1) for j, w in enumerate(a))
                assert loss <= bound
                masses.append((x, y, loss > sum(w*w for w in a)/5))
                cases += 1
            assert sum(y for x, y, bad in masses) == 1
            assert sum(y for x, y, bad in masses if bad)**2 <= (
                ratio*sum(x for x, y, bad in masses if bad))
    return cases


def main():
    checks = 0
    for p, a, b in product(range(2, 9), range(-16, 17), range(-16, 17)):
        assert (a*abs(a)**(p-2)-b*abs(b)**(p-2))*(a-b)*2**(p-2) >= abs(a-b)**p
        checks += 1
    print("two-point comparisons", checks)
    proj = laws = 0
    for n in range(2, 9):
        f = [1+2*sum((i+1)*parity(j & (3 << i)) for i in range(n))
             for j in range(1 << n)]
        g = [(1+2*(i % 5))*(-1 if i & 1 else 1) for i in range(1 << n)]
        g[0] = -(10**9+1)
        for u in [f, g, [a*b for a, b in zip(f, g)]]:
            proj += moments(n, u)
        laws += transfer(n, f, g)
    print("Walsh mixed derivatives", proj)
    print("exterior changes of measure", laws)


if __name__ == "__main__":
    main()
