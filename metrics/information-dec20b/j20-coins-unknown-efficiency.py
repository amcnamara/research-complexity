"""Exact controls for common arrays, signed efficiency lists and thinning."""
from fractions import Fraction as F
from math import comb, isqrt


def design(d):
    return [(F(2*d+j, 4*d), (-1)**j*comb(2*d+j-1, j)*comb(3*d, d-j))
            for j in range(d+1)]


def powers(d):
    nodes = design(d)
    assert sum(w for p, w in nodes) == 1
    assert all(F(1, 2) <= p <= F(3, 4) for p, w in nodes)
    for k in range(1, d+1):
        assert not sum(w*p**k for p, w in nodes)
    assert sum(w*p**(d+1) for p, w in nodes)
    P = sum(w for _, w in nodes if w > 0)
    Q = P-1
    M = P+Q
    for n in ((10*M)**4, (10*M)**4+37):
        N, L = isqrt(n-1)+1, n//(2*M)
        assert (N+L)*M <= n
        p, q = F(1, M*N), F(1, M*L)
        assert 0 < q < p and n*p*p <= 1
        assert N*P*p+L*Q*q == N*Q*p+L*P*q == 1
    return d


def count(ps):
    out = [F(1)]
    for p in ps:
        out = [x*(1-p)+y*p for x, y in zip(out+[0], [0]+out)]
    return out


def thin(law, s):
    return [sum(q*comb(j, k)*s**k*(1-s)**(j-k)
                for j, q in enumerate(law) if j >= k) for k in range(len(law))]


def tv(p, q):
    return sum(abs(x-y) for x, y in zip(p, q))/2


def checks(d, repeats):
    # Each side uses identical positions, with inactive probabilities zero.
    sides = [[p if sign*w > 0 else F(0) for p, w in design(d)
              for _ in range(abs(w))]*repeats for sign in (1, -1)]
    left, right = map(count, sides)
    for k in range(d+2):
        value = sum(comb(j, k)*(a-b) for j, (a, b) in enumerate(zip(left, right)))
        assert (value == 0) == (k <= d)
    grid = [F(0), F(1, 10**8), F(1, 3), F(19, 20), F(1)]
    for s in grid:
        a, b = thin(left, s), thin(right, s)
        assert a == count([p*s for p in sides[0]])
        assert b == count([p*s for p in sides[1]])
        assert tv(a, b) <= tv(left, right)
    return len(grid)


if __name__ == "__main__":
    print("positive orders", sum(powers(d) for d in range(1, 41)), "arrays", 80)
    print("count and thinning cases", sum(checks(*case) for case in [(1, 1), (1, 5), (2, 1)]))
