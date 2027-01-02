"""Finite controls for the simultaneous column construction. Exact integers only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def law():
    n, b = 2, 3
    q = 2*n
    words = list(product(range(2), repeat=n))

    def box(values):
        return list(product(values, repeat=n))

    def draw(pads, word):
        return tuple([*pads, tuple(u-sum(vec) for u, vec in zip(word, zip(*pads)))])

    def omit(seq, j):
        return tuple(u for i, u in enumerate(seq) if i != j)

    cases = 0
    for j in range(b):
        laws = [box(range(-1 if k == j else 0, q)) for k in range(b-1)]
        univ = Counter(omit(draw(p, [0]*n), j) for p in product(*laws))
        for y in words:
            actual = Counter(omit(draw(p, y), j) for p in product(box(range(q)), repeat=b-1))
            assert set(actual) <= set(univ)
            for ext, count in actual.items():
                assert count*univ.total() <= 2*univ[ext]*actual.total()
                for x in words:
                    moving = tuple(u - sum(others) for u, others in zip(x, zip(*ext)))
                    assert all(-2*b*q < m < 2*b*q for m in moving)
                    assert tuple(t+sum(others) for t, others in zip(moving, zip(*ext))) == x
                    cases += 1
    return cases


def plane(z, a):
    t = z >> a & 1
    return t, t ^ (z & 1)


def parity():
    # All triples of shares in a small signed range summing to a bit.
    l = 4
    tuples = [u for u in product(range(-3, 4), repeat=3) if sum(u) in (0, 1)]
    checks = exact = 0
    for x, y in product(tuples, repeat=2):
        for a in range(l):
            u = [bit for z in x for bit in plane(z, a)]
            v = [bit for z in y for bit in plane(z, a)]
            h = sum(i != j for i, j in zip(u, v))
            even = sum(2 for k in range(len(u)) if u[k] != v[k] and
                       sum(u[:k]) % 2 != sum(v[:k]) % 2)
            assert h - even == int(sum(x) != sum(y))
            if sum(i != j for i, j in zip(x, y)) == 1:
                assert h == 1
                exact += 1
            checks += 1
    return checks, exact


def unsigned_planes(shares, l):
    w = len(shares[0])
    for t in shares:
        for a in range(l):
            sign = (-1 if a == l-1 else 1) << a
            v, p = (sum(col[i] << k for k, col in enumerate(plane(z, a) for z in t))
                    for i in range(2))
            yield sign, v
            yield sign, v
            yield sign, p
            yield -sign, p
    assert all(0 <= sum(col) <= 1 for col in zip(*shares)) and w > 0


def controls():
    # Test one varying source entry of either sign at every control and data
    # assignment. The center and kernel are inherited, only variations here.
    w, l, r = 3, 5, 5
    cap = (1 << w)-1
    count = 0
    for a, b in product(range(8), repeat=2):
        bits = []
        for z in (a, b):
            first = [3, 2, 5]
            second = [1, 5, 1]
            last = [(z >> i & 1)-first[i]-second[i] for i in range(w)]
            terms = list(unsigned_planes([first, second, last], l))
            assert sum(c*u for c, u in terms) == 2*z
            bits.append(terms)
        for v, u, x, y in product([0, 1], repeat=4):
            p = 2*(1-v-u+v*u)+r*(v+u-1)*(x+y)+r*(r-1)*x*y
            reading = 0
            for side, terms in enumerate(bits):
                for coeff, z in terms:
                    # Two alternating squares, with the cap on negative
                    # positions canceled by the crossed constants.
                    for pol in (-1, 1):
                        t = z if pol == 1 else cap-z
                        crossed = 0 if pol == 1 else -cap
                        assert 2*t+2*crossed == 2*pol*z
                    reading += (-1)**side*2*coeff*z*p
            assert reading == 4*(a-b)*p
            count += 1
    return count


def glue():
    # Low digits of the four-cycles, including both signs and complements.
    def marker(t):
        result = []
        for s in (1, -1, -1, 1):
            z = 64+s*t
            for v in (z, 127-z):
                result.extend((v >> i) & 1 for i in range(7))
        return tuple(result)

    base, up, down = [marker(t) for t in (2, 3, 1)]
    assert all(sum((up[j+k]+down[j+k]-2*base[j+k]) << k for k in range(7)) == 0
               for j in range(0, len(base), 7))
    for vec in (base, up, down):
        assert min(vec) >= 0 and max(vec) <= 1
    z = tuple(F(2*x+y+t, 4) for x, y, t in zip(base, up, down))
    assert max(abs(t-x) for t, x in zip(z, base)) == F(1, 2)
    assert all(2*e-F(y+t, 2) == x for e, x, y, t in zip(z, base, up, down))
    # Check the same identity on arbitrary slack coordinates.
    count = 0
    for x, y, t in product(range(7), repeat=3):
        cp = F(2*x+y+t, 4)
        assert cp >= 0 and 2*cp-F(y+t, 2) == x
        count += 1
    return count


if __name__ == "__main__":
    print("Exterior substitutions", law())
    print("All plane pairs and one-group distances", parity())
    print("Signed readings and recombined slacks", controls(), glue())
