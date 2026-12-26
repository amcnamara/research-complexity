"""Exact controls for alternating Bernoulli blocks, using only the standard library."""

from itertools import product, permutations
from math import gcd, isqrt, prod, log2, comb


def score(h, word):
    odd = (h+1)//2
    even = h//2
    total = odd + 2*even
    k = sum(x*(1 + i % 2) for i, x in enumerate(word))
    return total-k, k


def fresh():
    # Work with numerators, denominator 2*3^odd*5^even per block.
    # Surds a+b*sqrt(2) are stored as integer pairs.
    def mul(z, w):
        a, b = z
        c, d = w
        return a*c + 2*b*d, a*d+b*c

    def add(z, w, s=1):
        return z[0]+s*w[0], z[1]+s*w[1]

    def root(t):
        return (0, 2**(t//2)) if t % 2 else (2**(t//2), 0)

    count = 0
    for h, r in [(2, 4), (3, 3), (4, 3), (5, 2), (6, 2)]:
        total = 0
        for bits in product(range(2), repeat=r*h):
            powers = [score(h, bits[i:i+h]) for i in range(0, h*r, h)]
            mass = prod(2**a + 2**b for a, b in powers)
            a, b = (1, 0), (0, 0)
            for x, y in powers:
                u, v = root(x), root(y)
                a, b = add(mul(a, u), mul(b, v), -1), add(mul(a, v), mul(b, u))
            # Independent hidden-string expansion with the phase i^popcount.
            parts = [(0, 0), (0, 0)]
            exposed = 0
            for z in product((0, 1), repeat=r):
                term = sum(row[i] for i, row in zip(z, powers))
                exposed += 2**term
                j, s = sum(z) % 2, 1 - 2*(sum(z)//2 % 2)
                parts[j] = add(parts[j], root(term), s)
            assert [a, b] == parts and mass == exposed
            assert add(mul(a, a), mul(b, b)) == (mass, 0)
            count += 1
            total += mass
        assert total == (2*3**((h+1)//2)*5**(h//2))**r
    print("Exact hidden-label, exposed-label and phase calculations:", count, "words")


def prime(n):
    return n >= 2 and all(n % a for a in range(2, isqrt(n)+1))


def diagonal():
    tested = 0
    for h in [*range(64, 257), 511, 512, 1023, 1024, 4095, 4096]:
        p = next(t for t in range(h//8 + 1, h//4 + 1) if prime(t))
        o, e = (h+1)//2, h//2
        w = o + 2*e
        g = 1 if w % 2 else 2
        n = g*p
        k = (w+n)//2
        assert 2*k-w == n
        m = h//48
        assert 4*m < p and 2*n <= h
        d = 2**g + 1
        q, rem = divmod(2**n+1, d)
        assert rem == 0 and gcd(q, d) == 1 and q % 8 in (3, 5)
        for delta in range(-m, m+1):
            if delta:
                assert gcd(2**(n+4*delta)+1, q) == 1

        # Every color-count split of the h leaves, including all odd vs all even.
        # The largest controls sample three near-balanced splits, both orders.
        pairs = product(range(o+1), range(e+1)) if h <= 256 else (
            (o, 0), (0, e), (o//2, e//2), (o, h//7), (h//7, e))
        for a, b in pairs:
            if not h <= 3*(a+b) <= 2*h:
                continue
            left, right = a+2*b, w-a-2*b
            t = k*left // w
            u = next(x for x in (t, t+1) if (a or x % 2 == 0)
                     and (o-a or (k-x) % 2 == 0))
            v = k-u
            assert 0 <= u <= left-2*m and 2*m <= v <= right
            assert abs(u*w-k*left) <= w
            assert min(u, left-u, v, right-v) >= 2*m
            tested += 1
    print("Balanced cut profiles and isolated diagonal:", tested)


def determinant():
    # Enclose each root from below with absolute error < 1/scale.
    # Each determinant error is < 18/scale by telescoping its six products.
    scale = 10**12
    signed = 0
    for a, b in [((0, 1, 2), (0, 2, 4)), ((0, 2, 3), (0, 1, 3))]:
        r = [isqrt((2**(i+j)+2**(6-i-j))*scale**2//450) for i in a for j in b]
        for signs in product((-1, 1), repeat=9):
            v = [x*y for x, y in zip(r, signs)]
            det = 0
            for p in permutations(range(3)):
                inv = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
                det += (-1)**inv * prod(v[3*i+j] for i, j in enumerate(p))
            assert 4000*(abs(det)-18*scale**2) > 3*scale**3
            signed += 1
    print("Signed minors with absolute determinant above 3/4000:", signed)


def triangle():
    # h=3 certificate expanded on a rational grid. The diagonal weights are
    # the negative entropy derivatives for odd and even sites respectively.
    for x, y, z in product(range(-10, 11), repeat=3):
        lhs = 90*(x*x + z*z) + 100*y*y - 180*y*(x+z) + 144*x*z
        rhs = (10*y - 9*(x+z))**2 + 9*(x-z)**2
        assert lhs == rhs and lhs >= 0
        if (x, y, z) == (5, 9, 5):
            assert lhs == 0
    print("Three-site entropy certificate: 9261 integer triples")


def rate(h):
    # Numerical illustrations only. Compute I(Z;X) from the block counts.
    o, e = (h+1)//2, h//2
    total = o+2*e
    denominator = 3**o * 5**e
    info = 0.
    for u, v in product(range(o+1), range(e+1)):
        k = u+2*v
        a, b = 2**(total-k)/denominator, 2**k/denominator
        info += comb(o, u)*comb(e, v)*(a*log2(2*a/(a+b))+b*log2(2*b/(a+b)))/2
    return info


if __name__ == '__main__':
    fresh()
    diagonal()
    determinant()
    triangle()
    print("Numerical bits per block:", [(h, round(rate(h), 6)) for h in (3, 4, 8, 16, 64)])
