"""Run python3.13 -B metrics/information-dec20b/j20-mix-minor.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd


def dense(r):
    p = factorial(r)
    h = p*p+1
    return p, h


def transform(y):
    p, h = dense(len(y))
    return tuple(p*a+h*sum(y) for a in y)


def hard_cases():
    for r in (4, 8, 12, 16, 32, 64, 128):
        p, h = dense(r)
        assert gcd(h, p+h) == 1
        for j in range(2, r+1):
            assert h % j == (p+h) % j == 1
        total = comb(r, r//2)*comb(r//2, r//4)**2
        assert total*(r+1)**3 >= 4**r
        # Invert P I + H 11^T by a scaled integer identity.
        for j in range(r):
            x = tuple(int(a == j) for a in range(r))
            v = transform(x)
            assert tuple((p+r*h)*y-h*sum(v) for y in v) == tuple(p*(p+r*h)*a for a in x)
        # Largest singular value and r-1 copies of p.
        assert (r-1)*p**2*1000 < (p+r*h)**2
    # No alignment between different small primes is assumed.
    print("coefficient bits", dense(128)[1].bit_length())


def rank_steps():
    r = 4
    cube = list(product((-1, 1), repeat=r))
    images = [transform(x)[:2] for x in cube]
    tested = 0
    for base in images:
        diff = [(a-base[0], b-base[1]) for a, b in images]
        assert diff.count((0, 0))*4 <= len(cube)
        for a, b in diff:
            if a or b:
                assert sum(a*d == b*c for c, d in diff)*2 <= len(cube)
                tested += 1
    return tested


def common():
    r = 4
    cube = list(product((-1, 1), repeat=r))
    # Nonlinear shifts on both sides and nonuniform independent cube laws.
    p = [F(2+x[0]*x[1], 32) for x in cube]
    q = [F(1+y[2]*y[3], 16) for y in cube]
    assert sum(p) == sum(q) == 1
    shift = [prod3(x) for x in cube]
    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))
    total = event = F(0)
    tests = 0
    for i, x in enumerate(cube):
        wins = [j for j, y in enumerate(cube)
                if dot(x, transform(y))+shift[i]+shift[j] == 0]
        hit = sum((q[j] for j in wins), F(0))
        total += p[i]*hit
        event += p[i]*hit**3
        for j, k in product(wins, repeat=2):
            a, b = transform(cube[j]), transform(cube[k])
            assert dot(x, [u-v for u, v in zip(a, b)]) == shift[k]-shift[j]
            tests += 1
    assert 0 < total**3 <= event
    return tests


def prod3(x):
    return x[0]*x[1]*x[2]


def bases():
    # Each consecutive pair of rows must have nonzero determinant.
    # Also obtain exact equality when all k bases coincide.
    count = equality = 0
    for k in (2, 4, 6):
        for r in (2*k, 2*k+2):
            e = [1]+[-1]*(r-1)
            for i in range(0, 2*k, 2):
                e[i], e[i+1] = 1, -1
            ys = [tuple([-1]*r), tuple(e), tuple(-a for a in e)]
            u, v, w = map(transform, ys)
            rows = [(b-a, c-a) for a, b, c in zip(u, v, w)]
            for i in range(0, 2*k, 2):
                a, b = rows[i]
                c, d = rows[i+1]
                assert a*d != b*c
            hist = Counter({(0, 0): 1})
            for a, b in rows:
                nxt = Counter()
                for (x, y), n in hist.items():
                    for sign in (1, -1):
                        nxt[x+sign*a, y+sign*b] += n
                hist = nxt
            upper = F(comb(k, k//2), 2**k)**2
            assert max(hist.values()) <= upper*2**r
            equality += max(hist.values()) == upper*2**r
            count += len(hist)
    assert equality == 3
    return count, equality


if __name__ == "__main__":
    hard_cases()
    print("rank steps", rank_steps(), "anchor identities", common(),
          "atoms and sharp cases", bases())
