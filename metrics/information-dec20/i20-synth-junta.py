"""Small exact checks of resetting, type posteriors, and two limitations."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def reset():
    # Mixture of two inputs with overlapping observation supports.
    # Index 0 is a common observation, also for the deterministic input.
    rules = ((F(1), F(0)), (F(1, 4), F(3, 4)))
    count = 0
    for row in product(rules, repeat=3):
        for j in range(3):
            pj = row[j]
            for f in product(range(2), repeat=8):
                cost = influence = F(0)
                for y in product(range(2), repeat=3):
                    weight = row[0][y[0]] * row[1][y[1]] * row[2][y[2]]
                    if not weight:
                        continue
                    index = y[0]+2*y[1]+4*y[2]
                    forced = index - y[j]*(1 << j)
                    cost += weight*(f[index] != f[forced])
                    influence += weight * pj[1-y[j]] * (f[index] != f[index ^ (1 << j)])
                assert pj[0] * cost <= influence
                count += 1
    print(f"{count} exact star-reset bounds")


def type_rows():
    # Balanced binary input type, independent half erasures.
    count = 0
    for n in (64, 128, 256):
        for zeros, ones in product(range(n+1), repeat=2):
            if max(abs(zeros-n//4), abs(ones-n//4))**2 > n//4:
                continue
            stars = n-zeros-ones
            needed = n//2-ones
            posterior = F(comb(stars-1, needed-1), comb(stars, needed))
            ratio = F(comb(stars, needed)*2**n, comb(n, n//2)*2**stars)
            assert F(1, 4) <= posterior == F(needed, stars) <= F(3, 4)
            assert F(1, 4) < ratio < 3
            count += 1
    print(f"{count} central count posteriors and likelihood ratios")


def threshold():
    count = 0
    for k in range(1, 7):
        n = 2*k+2
        alternating = sum(1 << i for i in range(0, n, 2))
        for certificate in combinations(range(n), k):
            labels = {3*(alternating ^ (1 << i)) > 2**n
                      for i in range(n) if i not in certificate}
            assert len(labels) == 2
            count += 1
    print(f"{count} alternating prefixes with specified certificate sets")


def repeated():
    for l in (4, 6, 9):
        r = 2*l*l+1
        # Error for majority through the binary symmetric channel (1/4).
        error = sum(F(comb(r, j)*3**(r-j), 4**r) for j in range(r//2+1, r+1))
        assert 2*l*r*error < 1
        print(f"{l} address bits, {r} repetitions, influence excess ≤ {float(2*l*r*error):.5g}")


if __name__ == "__main__":
    reset()
    type_rows()
    threshold()
    repeated()
