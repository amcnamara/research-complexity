"""Controls for genuine shifts, repeated frames and residue selection."""
from hashlib import sha256
from itertools import combinations_with_replacement, product
from math import gcd, isqrt
from pathlib import Path
import sys

from cover import polynomial, Profile

clock = Path(__file__).resolve().parents[1]/"l2-clock"
assert sha256((clock/"controls.py").read_bytes()).hexdigest() == (
    "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c")
sys.path.insert(0, str(clock))
from controls import fields, pack


def accepted_interval(m):
    e = fields(1, 1, 3, 0)  # known one-state initial halt, zero table rows
    assert e == "101011100"
    h = 1 << m
    v = int("1"+pack(e, "0"*m, 0), 2)+2
    assert 2**20*h*h <= v <= 2**21*h*h+2
    assert int("1"+pack(e, "1"*m, 0), 2)+2 == v+h-1
    return range(v, v+h)


def offsets():
    pairs = 0
    for d, m in product([2, 3, 5, 9], [1, 4, 6, 8]):
        row = [polynomial(v, d, 131) for v in accepted_interval(m)]
        inc = [v-u for u, v in zip(row, row[1:])]
        assert all(u < v for u, v in zip(inc, inc[1:]))
        sums = [u+v for u, v in combinations_with_replacement(row, 2)]
        assert len(sums) == len(set(sums))
        pairs += len(sums)
    d, L = 2, 131
    first = [polynomial(v, d, L) for v in accepted_interval(7)]
    second = [polynomial(v, d, L) for v in accepted_interval(4)]
    tail = [x+y for x, y in combinations_with_replacement(second, 2)]
    assert max(tail)-min(tail) < min(y-x for x, y in zip(first, first[1:]))
    triples = {top+low for top in first for low in tail}
    assert len(triples) == len(first)*len(tail)
    print("distinct pair checks", pairs, "staggered triples", len(triples))


def images():
    count = 0
    for q in range(1, 100):
        tau = sum(q % i == 0 for i in range(1, q+1))
        for g, w0, a in product([1, 3, 5, 9, 27], [0, 1, 2], range(3)):
            hist = [0]*q
            for t in range(q):
                w = w0+g*t
                hist[w*(w+a) % q] += 1
            assert sum(n*n for n in hist) <= 2*g*g*q*tau
            assert 2*g*g*tau*sum(bool(j) for j in hist) >= q
            count += 1
    print("image estimates including noncoprime steps", count)


def intersections():
    # Deliberately small translated squares with controlled nontrivial collisions.
    count = 0
    for a, z in product(range(3), range(10)):
        sigma = 4*z-a*a
        for d in range(-10, 61):
            if d == sigma:
                continue
            seen = set()
            for w in range(1, 51):
                m = z+w*(w+a)
                if 4*m-d < 0:
                    continue
                v = isqrt(4*m-d)
                if v*v != 4*m-d:
                    continue
                u = 2*w+a
                key = abs(u-v)
                assert key*(u+v) == abs(d-sigma)
                assert key not in seen
                seen.add(key)
                count += 1
    print("nonmatching intersections with distinct divisor labels", count)


def costs():
    for s in [1, 2, 3]:
        p = Profile(31, 2, 131, s+1, 1, s+1)
        hits = list(p.compatible())
        assert (0, s, 0) in hits and max(k for i, k, a in hits) == s
        for a in range(3):
            i = 0
            h = 1
            r = s+h
            x = r+(a == 2)
            q, loss = s+1, p.c-1+(a == 2)
            # Use the old input with zero inner transitions. The actual compiled
            # graph is not constructed at these illustrative parameters.
            z = s*polynomial(2095802, p.d, p.L)-i
            for w in [10**16+1, 10**18+2]:
                m = z+w*(w+a)
                n = p.c*m+h
                T = 2*n-2*p.c*(m+i)+q
                b = p.c*(m+i)-q-loss+(T != 2)
                assert T >= 1 and n-b == p.c-1+x
                assert (4*m-(4*z-a*a)) == (2*w+a)**2
    print("costed shapes", 18)


if __name__ == "__main__":
    offsets()
    images()
    intersections()
    costs()
