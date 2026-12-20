"""Exact controls for the private power-sum transfer. Python 3.13, stdlib."""
from fractions import Fraction as F
from itertools import product
from math import prod


def risks():
    # At overlap r in t letters, twice the normalized deficit is
    # (1-r/t)(2-sqrt(2)). Compare by squaring after isolating sqrt(2).
    tested = 0
    for t in range(1, 129):
        for r in range(t//2+1):
            a = F(r, t)
            assert 7/8-a >= 0 and (F(7, 8)-a)**2 >= (1-a)**2/2
            tested += 1
    return tested


def selector():
    # Four distinct private one-bit channels, each likelihood ratio < exp(1/2).
    words = list(product(range(2), repeat=4))
    channels = [[F(9+(x*(i+1)+i)%3, 20) for x in range(8)] for i in range(4)]
    for q in channels:
        for b in (q, [1-z for z in q]):
            assert max(b) < F(3, 2)*min(b)

    def law(T):
        probs = [sum(q[x] for x in T)/len(T) for q in channels]
        return {w: prod(p if z else 1-p for p, z in zip(probs, w)) for w in words}

    cases = [[0, 1, 2, 3], [0, 1, 4, 5], [2, 3, 4, 5], [4, 5, 6, 7]]
    checked = wrong = 0
    for U, V in product(cases, repeat=2):
        x, y, target = law(U), law(V), law(U+V)
        assert U == V or len(set(U)&set(V)) <= 2
        mixed = dict.fromkeys(words, F())
        for a, b in product(words, repeat=2):
            weight = x[a]*y[b]/len(words)
            for coin in words:
                w = tuple(u if c else v for c, u, v in zip(coin, a, b))
                mixed[w] += weight
        assert mixed == target
        checked += len(mixed)
        wrong += any((x[w]+y[w])/2 != target[w] for w in words)
    assert wrong > 0
    return checked, wrong


def scales():
    # log S = N, nominal squared comparison constant 27, A=4.
    for N in range(1, 4097):
        t = 1
        while t**3 < 64*N:
            t += 1
        assert 27*N*N < t**3*N
        assert t**3 <= 8*64*N
    return N


if __name__ == "__main__":
    print("overlaps", risks(), "selector cells, wrong whole-block pairs", selector(),
          "rounded scales", scales())
