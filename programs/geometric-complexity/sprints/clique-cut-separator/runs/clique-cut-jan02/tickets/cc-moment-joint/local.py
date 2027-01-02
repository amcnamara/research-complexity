"""Exact controls for the multiplier estimate in local.md."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb


def hit(n):
    return (n-1)*(n-2)//2


def endpoint():
    # The last two independent bits are triggers for disjoint cells.
    n = 7
    rows = []
    for bits in product((0, 1), repeat=n+2):
        x = list(bits[:n])
        if bits[-2]:
            x[:2] = [1, 1]
        if bits[-1]:
            x[2:5] = [1, 1, 1]
        f = (x[0]-x[1]*x[5]+2*x[2]*x[4], 2*x[1]-x[3]+x[5])
        rows.append((bits, sum(v*v for v in f)))
    # Expand the independent law around p=0.
    coeff = [0]*(n+3)
    for bits, score in rows:
        w = sum(bits)
        for j in range(n+3-w):
            coeff[w+j] += score*comb(n+2-w, j)*(-1)**j
    assert coeff[1] == sum(v for b, v in rows if sum(b) == 1)
    assert not any(coeff[9:])
    for p in (Q(1, 13), Q(1, 3), Q(1, 2)):
        value = sum(v*p**sum(b)*(1-p)**(len(b)-sum(b)) for b, v in rows)
        assert value == sum(c*p**i for i, c in enumerate(coeff))
        # Reproducing kernel, using centered products to avoid square roots.
        def kernel(a, b):
            v = [(x-p)*(y-p)/(p*(1-p)) for x, y in zip(a, b)]
            return 1+sum(v)+sum(i*j for i, j in combinations(v, 2))
        for target in product((0, 1), repeat=4):
            # Kernel bound on a nonnegative degree-two polynomial.
            f = lambda b: (b[0]+b[1]-b[2]+b[3])**2
            recon = sum(f(b)*kernel(target, b)*p**sum(b)*(1-p)**(4-sum(b))
                        for b in product((0, 1), repeat=4))
            avg = sum(f(b)*p**sum(b)*(1-p)**(4-sum(b))
                      for b in product((0, 1), repeat=4))
            assert recon == f(target) <= (8/p)**2 * avg
    return coeff[1]


def sizes():
    # t^25 <= r. L0 and S are the two size thresholds in the note.
    for j in (8, 16, 32, 64, 128, 256):
        t = 2**j
        r = t**25
        base = Q(r, 65536*t**3)
        second = t**6
        assert base >= second
        assert base**2*second**2 * Q(1, 16*(8*t)**2)**2 == Q(r**2*t**2, 65536**2*1024**2)
        assert Q(2048*t**2*t*base, r) <= Q(1, 32)
        for size, degree in [(base, 8*t**7), (second, 8*t)]:
            p = Q(1, 16*degree**2)
            assert 8*degree**2*p <= Q(1, 2)
            if j >= 64:
                # ln(8r/p) <= bit_length(8r/p).
                assert size*p/8 > 2+degree*int(8*r/p).bit_length()
            assert 4*degree <= r
    for j in range(4, 1000):
        assert 8*hit(j) >= j*j
    return 6


def avoid():
    # Conditional interpolation at degree two on different untouched sets.
    n = 10
    words = range(n)
    vals = (1, 2, 4, 6)
    checks = 0
    for avoid in [set(), {3}, {1, 7}, {0, 6, 9}]:
        f = lambda x: 3+len(x)-2*int(1 in x and 5 in x)+int(4 in x)
        recovered = Q()
        for j in vals:
            coeff = Q(1)
            for h in vals:
                if h != j:
                    coeff *= Q(h, h-j)
            cond = [s for s in combinations(words, j) if not avoid.intersection(s)]
            assert Q(len(cond), comb(n, j)) >= 1-Q(j*len(avoid), n)
            recovered += coeff*Q(sum(f(s) for s in cond), len(cond))
            checks += 1
        assert recovered == f(())
    return checks


if __name__ == "__main__":
    print("Endpoint coefficient, sizes, conditional layers", endpoint(), sizes(), avoid())
