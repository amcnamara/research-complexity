"""Exact checks for linear.md, including correlated even switch errors."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, prod
from pathlib import Path
import subprocess
import sys

ROOT = Path("programs/guaranteed-existence/sprints/proofs-and-total-search/"
            "runs/total-dec25/tickets/ge-unary-sparse-cost")
PIN = "ab31d097a0f201e4a3538f630ba4c8fdc12df86e"
source = ROOT / "slice.py"
assert source.read_bytes() == subprocess.check_output(["git", "show", f"{PIN}:{source}"])
sys.path.insert(0, str(ROOT))
from slice import ports, route


def grid(d):
    h = 8*d
    p = 32
    n = max(1 << 24, 64*4097*d)
    m = 1 << (8*n-1).bit_length()
    xs = [0] + [sign*p*(2*j-1) for j in range(1, h+1) for sign in (1, -1)]
    central = F(comb(2*h, h), 4**h)
    assert (h+1)*central**2 <= 1
    ratios = [F(4, 2*j-1)*central**2*factorial(h)**2 /
              (factorial(h-j)*factorial(h+j-1)) for j in range(1, h+1)]
    assert all(r*(2*j-1) <= 4 for j, r in enumerate(ratios, 1))

    def denom(z):
        return prod((z-a)*(m-z-a) for a in range(d))

    nodes = [2*n + 2*x for x in xs]
    assert all(z % 2 == 0 and 2*z >= 3*n and 3*z <= m for z in nodes)
    for u in (F(1, 2), F(1, 4), F(1, 128)):
        center = 2*n+2*u
        assert denom(max(nodes)) > denom(center)
        w0 = prod(1-(u/x)**2 for x in xs if x > 0)
        bound = w0*(1+sum(u*r/(2*abs(u-x))
                          for x, r in zip(xs[1:], [v for v in ratios for _ in range(2)])))
        assert bound <= 1+u/2
        for z in nodes:
            assert 0 < denom(z)*denom(2*center-z) <= denom(center)**2
        if d <= 8:
            # Compute the weights independently. Test recovery even at the
            # top allowed cleared degree and after multiplying by reflection.
            w = [prod((u-y)/(x-y) for y in xs if y != x) for x in xs]
            assert sum(w) == 1 and sum(map(abs, w)) == bound
            def polynomial(z):
                return (z-2*n+1)**(10*d) * denom(2*center-z)**2
            assert sum(a*polynomial(z) for a, z in zip(w, nodes)) == polynomial(center)
        if u == F(1, 2):
            print("cutoff, nodes, sum of absolute weights", d, len(xs), float(bound))


def bitmask(bits):
    return sum(b << i for i, b in enumerate(bits))


def chi(u, x):
    return 1 - 2*((u & x).bit_count() % 2)


def neighbors():
    # The last switch of a copy and the first of the next share both
    # connecting wires. Use the first such pair and the three other batches.
    m = 8
    a, b, c, d = ports(m)[-1][0]
    i, j, k, l = ports(m)[0][0]
    assert (c, d) == (i, j) == (0, 1)
    second = route(tuple(reversed(range(m))))[0]
    assert {second[k], second[l]} == {0, 1}
    hist = Counter()
    first = Counter()
    observed = Counter()
    for pi in permutations(range(m)):
        rows = route(pi)
        before = [int(y < 3) for y in rows[-2]]
        middle = [int(y < 3) for y in rows[-1]]
        ports6 = [before[a], before[b], middle[c], middle[d],
                  middle[second[k]], middle[second[l]]]
        assert sum(ports6[:2]) == sum(ports6[2:4]) == sum(ports6[4:])
        hist[bitmask(ports6 + middle[2::2])] += 1
        z = bitmask(middle)
        first[z] += 1
        observed[z] += 1-2*before[a]
    assert len(first) == comb(m, 3)
    assert set(first.values()) == {factorial(3)*factorial(5)}
    assert len(set(observed.values())) > 1
    print("first slice words, multiplicity, first-factor conditional numerators",
          len(first), first[7], sorted(set(observed.values())))

    # Coordinates 6,7,8 are the selected middle wires. The shared parity
    # consists of both lifted bits at each of these three sites.
    h = 0b111000000
    moments = [F(sum(n*chi(u, x) for x, n in hist.items()), factorial(m))
               for u in range(512)]

    def price(bits, mask, u, t, correct=True):
        # A lifted pattern fixes both coordinates at each listed site.
        # Its raw point indicator expands with coefficient 2^(-b), then
        # the uniform choice of lift contributes another factor 2^(-b).
        total = F(0)
        for v in range(64):
            if v & ~mask:
                continue
            freq = v ^ u
            dist = min(freq.bit_count(), (freq ^ h).bit_count()) if correct else freq.bit_count()
            if dist <= t:
                total += chi(bits, v)*moments[freq]
        return total / (4**mask.bit_count())

    singles = [(bits, 15 << shift) for shift in (0, 2)
               for bits in (3 << shift, 12 << shift)]
    doubles = [(12, 63), (51, 63)]
    for bits, mask in singles+doubles:
        t = mask.bit_count()
        for u in (0, h):
            assert price(bits, mask, u, t) == 0
        # Every helper polarity is a half-sum or half-difference.
        if mask == 63:
            counts = [(bits >> shift & 3).bit_count() for shift in (0, 2, 4)]
            assert counts[0] == counts[2] and abs(counts[0]-counts[1]) == 2
    naive = [price(x, mask, h, mask.bit_count(), False) for x, mask in singles+doubles]
    assert any(naive[:4]) and any(naive[4:])
    print("single and joint prices with naive truncation", *naive)
    # Also check every complete ordinary pattern on six sites if only four
    # are affordable. These tests can use the wide-cube allowance.
    wide = max(abs(price(x, 63, u, 4)) for x, u in product(range(64), (0, h)))
    assert wide <= F(1, 64)
    print("peak wide price", wide)


if __name__ == "__main__":
    for cutoff in (1, 2, 4, 8, 63):
        grid(cutoff)
    neighbors()
