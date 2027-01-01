"""Finite identities only. The coefficient envelope is symbolic, never expanded."""
from itertools import product
from fractions import Fraction as F


def reflected(word):
    moments = [0]
    square = 0
    for i, bit in enumerate(reversed(word)):
        ell = 2**i
        a = ell + moments[-1]
        square += ell**2 + 2*ell*moments[-1]
        moments.append(a if bit else -a)
        assert a >= 1 and moments[-1]**2 == square
    return moments[-1], moments


def pairs():
    tested = scaled = neighbor = 0
    for n in range(1, 9):
        q = 2**n
        data = {w: reflected(w) for w in product((0, 1), repeat=n)}
        assert sorted(v for v, _ in data.values()) == list(range(1-q, q, 2))
        for x, (u, a) in data.items():
            for y, (v, b) in data.items():
                d = (u-v)**2
                fwd = rev = h = total = 0
                for i, (l, r) in enumerate(zip(reversed(x), reversed(y))):
                    if l == r:
                        continue
                    h += 1
                    f, g = 2*(2**i+a[i]), 2*(2**i+b[i])
                    assert 1 <= min(f, g) <= max(f, g) <= 2*q
                    total += f*g
                    fwd += (f-1)*g+g-1
                    rev += (2*q-f)*g+2*q*(2*q-g)
                assert total == d and fwd == d-h and rev == (2*q)**2*h-d
                tested += 1
                if d == 4:
                    assert h == 1
                    neighbor += 1
                if h and n <= 6:
                    # Toy margins exercise both equality and strict excess.
                    for bound, denom in [(1, 1), (4, 2), (10**8, 7)]:
                        eps = F(1, denom**2)
                        m = bound**2*d-1
                        extra = bound**2*eps-1
                        assert extra >= 0 and 0 < m
                        assert m == bound**2*(h-eps)+bound**2*fwd+extra
                        assert m+bound**2*rev == (bound*2*q)**2*h-1
                        scaled += 1
    print("reflections", tested, "directed neighbors", neighbor,
          "fixed-scale comparisons", scaled)


def three_addresses():
    # Tiny direct control for the three-address comparison at K=2.
    k = 2
    triples = list(product(range(k), repeat=3))
    p = 2**(k+1)
    cnt = 0
    for table in product((0, 1), repeat=len(triples)):
        f = dict(zip(triples, table))
        def fold(a, b):
            z = [1]
            for j in reversed(range(k)):
                z.append(2**(k-j) + (2*f[a, b, j]-1)*z[-1])
            return list(reversed(z))
        for x, y in product(triples, repeat=2):
            if not f[x] or f[y]:
                continue
            a, b, c = x
            i, j, l = y
            z, w = fold(a, b), fold(i, j)
            h = fold(a, j)[0]
            def at(t):
                return p*p*(b != j)-(z[0]-t)**2+(h-t)**2
            left = p*p*(a != i)-(h-w[0])**2
            assert min(left, at(0), at(p)) >= 0
            cost = left + F(p-w[0], p)*at(0)+F(w[0], p)*at(p)
            cost += (p*p-4)*(c != l)
            for r in range(k):
                u, v = z[r]-2**(k-r), w[r]-2**(k-r)
                assert max(u, 0) >= (c == r) and max(-v, 0) >= (l == r)
                cost += 4*((max(u, 0)-(c == r))*max(-v, 0)
                           + (c == r)*(max(-v, 0)-(l == r))
                           + max(-u, 0)*max(v, 0))
            assert cost == p*p*sum(t != s for t, s in zip(x, y))-4
            cnt += 1
    print("oppositely labeled triples", cnt)


if __name__ == "__main__":
    pairs()
    three_addresses()
