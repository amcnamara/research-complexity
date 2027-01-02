"""Rational checks for histogram.md. No enumeration over the full number of groups."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, prod


def histogram(t, pins):
    m = 2048*t*t
    groups = 2**18*m**4
    eta = F(1, 512)
    high = [2048*i*i for i in range(1, t+1)]
    pos = {1: F(1, 2), 2: F(1, 2)}
    pos.update({j: eta/j**3 for j in high})
    lag = {j: prod(F(a, a-j) for a in pos if a != j) for j in pos}
    for e in range(t+2):
        assert sum(lag[j]*j**e for j in pos) == int(e == 0)
    assert eta*sum(lag[j]**2/pos[j] for j in pos) <= F(3, 8)
    z = sum(pos.values())-eta
    counts = {j: ci*groups/z for j, ci in pos.items()}
    counts[0] = -eta*groups/z
    loss = sum(n*(j-1)*(j-2)/2 for j, n in counts.items())
    assert loss < -groups*F(1, 1024)
    middle = high[t//2-1]
    assert min(middle, m-middle) >= t
    counts[middle] -= pins
    assert -counts[0]*sum(lag[j]**2/counts[j] for j in pos) <= F(3, 4)
    smallest = min(map(abs, counts.values()))
    assert sum(counts.values()) == groups-pins
    assert smallest >= 256*m
    assert 49*comb(t, 2)/smallest <= F(1, 3)
    return counts


def falling(x, b):
    return prod(x-i for i in range(b))


def draws(counts, seq):
    total = sum(counts.values())
    return (F(prod(falling(counts[j], seq.count(j)) for j in set(seq)))
            / falling(total, len(seq)))


def gram(counts):
    """Use all monomials of degree <=2 in four layer counts."""
    total = sum(counts.values())

    @lru_cache(None)
    def avg(degs):
        if not degs:
            return F(1)
        e, a = degs[-1], degs[:-1]
        h = sum(n*j**e for j, n in counts.items())*avg(a)
        for i, exponent in enumerate(a):
            h -= avg(a[:i]+(e+exponent,)+a[i+1:])
        return h/(total-len(a))

    tests = 0
    for length in range(5):
        for ds in product([1, 2], repeat=length):
            if sum(ds) > 4:
                continue
            v = sum(draws(counts, js)*prod(j**d for j, d in zip(js, ds))
                    for js in product(counts, repeat=length))
            assert v == avg(ds)
            tests += 1
            for power in [1, 2]:
                h = sum(n*j**power for j, n in counts.items())
                restored = (total-length)*avg(ds+(power,))
                for i in range(length):
                    restored += avg(ds[:i]+(power+ds[i],)+ds[i+1:])
                assert restored == h*v
    words = [s for b in range(3)
             for s in combinations_with_replacement(range(4), b)]
    matrix = [[avg(tuple((x+y).count(i) for i in set(x+y))) for y in words]
              for x in words]
    for i in range(len(words)):
        a = matrix[i][i]
        assert a > 0
        for j in range(i+1, len(words)):
            for k in range(i+1, len(words)):
                matrix[j][k] -= matrix[j][i]*matrix[i][k]/a
    return tests, len(words)


if __name__ == "__main__":
    for t in [4, 5, 8, 12, 20, 32, 40]:
        for pins in [0, 1, t]:
            histogram(t, pins)
    print("Signed populations", 21)
    for pins in [0, 4]:
        print("Joint draw checks and positive pivots", gram(histogram(4, pins)))
