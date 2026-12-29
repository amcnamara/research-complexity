"""Heterogeneous terminal cost and leading coefficient tests."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod
from random import Random

from sorter import Gates, terminal_bound


def weight(dims):
    # Numerator of a seven-out-of-eight polynomial on d_i / 30.
    total = prod(dims)
    return total + sum((30-d)*(total//d) for d in dims)


def price():
    c = terminal_bound(30)
    rho = F(1091*13500, 30*10**6)
    leading = F(c, factorial(8)*(16*13500)**8)*(8*rho**7 - 7*rho**8)
    leading += F(2**80, (16*13000)**8)
    assert leading < F(31, 10000)
    rng = Random(52866)
    cases = 0
    for j in range(500):
        ds = [rng.randint(1, 30) for _ in range(10)]
        if j < 11:
            ds = [30]*j + [1]*(10-j)
        used = 0
        for subset in combinations(ds, 8):
            dec = sorted(subset, reverse=True)
            assert (1 << 120)*weight(subset) >= (1 << sum(dec[::2]))*30**8
            used += weight(subset)
            cases += 1
        # Dropping distinctness can only increase this sum.
        assert factorial(8)*used <= 8*sum(ds)**7*len(ds)*30 - 7*sum(ds)**8
    print("volume cases", cases, "coefficient", float(leading))


def heterogeneous():
    rng = Random(2747)
    n = 256
    for sizes in [(2, 1, 1, 1, 1, 1, 1, 1), (3, 2, 2, 2, 1, 1, 1, 1), (3, 3, 3, 2, 2, 1, 1, 1)]:
        dims = sizes[::2]+sizes[1::2]
        m = 1+sum(dims)
        g = Gates(n)
        flags = [[rng.getrandbits(n) for _ in range(1 << d)] for d in dims]
        system = [[g.given_pair(rng.getrandbits(n) if row < 6 else 0)
                   for _ in range(m)] for row in range(m)]
        direct = 0
        for word in product(*(range(1 << d) for d in dims)):
            valid = g.ones
            for bank, part in zip(flags, word):
                valid &= bank[part]
            if not valid:
                continue
            for eq in system:
                bad = eq[-1][0]
                j = 0
                for part, d in zip(word, dims):
                    for k in range(d):
                        if part >> k & 1:
                            bad ^= eq[j+k][0]
                    j += d
                valid &= ~bad
                if not valid:
                    break
            direct |= valid
        assert g.match(flags, max(dims), system, dims) == direct
        assert m*g.count*(1 << 120) <= terminal_bound(30)*(1 << sum(dims[:4]))
        print(dims, "gates", g.count, "accept", direct.bit_count())


if __name__ == "__main__":
    price()
    heterogeneous()
