"""Exact binary consistency tests, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import comb


def bits(q):
    return 1-q, q


def tv(x, y):
    assert sum(x) == sum(y) == 1
    return sum(abs(a-b) for a, b in zip(x, y))/2


def transcript(first, continuations):
    return [first[a]*continuations[a][b] for a, b in product(range(2), repeat=2)]


def pair_replays():
    rows = [bits(F(0)), bits(F(2, 3))]
    q = [F(s, 9) for s in (5, 2, 2, 0)]
    f = F(1, 2000)
    target = F(4, 9)-f/9
    errors = []
    for x, i, j in product(range(2), repeat=3):
        ideal = transcript(rows[x], (rows[i], rows[j]))
        revealed = transcript(rows[x], (bits(F(1, 3)),)*2)
        mixed = [(1-f)*a+f*b for a, b in zip(q, revealed)]
        assert tv(q, ideal) == F(4, 9)
        assert tv(revealed, ideal) == F(1, 3)
        errors.append(tv(mixed, ideal))
    assert max(errors) == target
    print("Adaptive assignments", len(errors), "maximum TV", max(errors))
    # Check center weights against the three disjoint singleton events.
    assert q[:3] == [w-F(4, 9) for w in (1, F(2, 3), F(2, 3))]
    assert sum(q[:3]) == 1
    assert F(2, 9)+F(5, 9)/3-F(3, 8) == F(7, 216)
    assert F(7, 216)**2/2 > f


def word_replays():
    checks = 0
    c = F(7, 216)
    # Enumerate empirical tables for equally many zeros and ones in the input.
    for m in range(2, 41):
        for a, b in product(range(m+1), repeat=2):
            u, v = F(a, m), F(b, m)
            same = F(a*(a-1), m*(m-1))
            diff = F(a*b, m*m)
            assert same <= u*u and diff == u*v
            assert (v-1+u)**2 >= 2*c*(diff+same/3-F(3, 8))-c*c
            # Given the output, count inputs in the conditional type.
            zeros = a+(m-b)
            ones = 2*m-zeros
            size = comb(zeros, a)*comb(ones, b)
            mass = F(1)
            for n, k in [(zeros, a), (ones, b)]:
                if n:
                    p = F(k, n)
                    mass *= p**k*(1-p)**(n-k)
            assert 0 < size*mass <= 1
            checks += 1
    print("Balanced empirical tables", checks)


if __name__ == "__main__":
    pair_replays()
    word_replays()
