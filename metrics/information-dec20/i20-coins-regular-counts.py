"""Finite checks for exact correction using the conditional count criterion."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod


def repair():
    # Two states, binary symmetric observation, crossover 1/4.
    # Four core state/auxiliary pairs used once each. Copy the observation.
    # In a reserve of one position per state return a fair coin instead.
    bits = range(2)
    inputs = [x for x in product(bits, repeat=6) if sum(x) == 3]
    lists = [u for u in product(bits, repeat=4) if sum(u) == 2]
    assignments = defaultdict(list)
    laws = defaultdict(Counter)
    for order in permutations(range(6)):
        for u in lists:
            for row in product(bits, repeat=4):
                if len(set(zip(row, u))) != 4:
                    continue
                x = [None]*6
                for i, a in zip(order, row + (0, 1)):
                    x[i] = a
                x = tuple(x)
                assignments[order, u].append(row)
                # Conditional noise pattern measured in the original order.
                laws[x][order[4:]] += 1
    assert len(assignments) == 720 * 6
    assert set(laws) == set(inputs)
    assert all(len(v) == len(set(v)) == 4 for v in assignments.values())
    assert all(len(laws[x]) == 9 and set(laws[x].values()) == {96} for x in inputs)

    # Given the list and permutation the hidden assignment is uniform over four
    # possibilities. Entropy reduction by observations is H(Y|W)-4h(1/4).
    # Bound H(Y|W) by four, in its exact exponentiated form for integer masses.
    distinct = set(tuple(rows) for rows in assignments.values())
    for rows in distinct:
        masses = [sum(prod(3 if a == b else 1 for a, b in zip(row, y))
                      for row in rows) for y in product(bits, repeat=4)]
        total = sum(masses)
        assert total == 4**5
        assert total**total <= 16**total * prod(m**m for m in masses)

    # Noise count per state is Bin(2,1/4)+Bernoulli(1/2) vs Bin(3,1/4).
    count = [F(0)]*4
    for k in range(3):
        for h in bits:
            count[k+h] += F(comb(2, k)*3**(2-k), 32)
    assert sum(count) == 1
    cells = 0
    for x in inputs:
        mass = target = residual = 0
        peak = 0
        for z in product(bits, repeat=6):
            w = tuple(a != b for a, b in zip(x, z))
            p = sum(f * 3**(4-sum(w)+w[i]+w[j]) for (i, j), f in laws[x].items())
            p = F(p, sum(laws[x].values()) * 4**4 * 4)
            q = F(3**(6-sum(w)), 4**6)
            h = [sum(e for a, e in zip(x, w) if a == b) for b in bits]
            assert p == prod(count[k]/comb(3, k) for k in h)
            peak = max(peak, p/q)
            r = (4*q-p)/3
            assert r >= 0 and (p+3*r)/4 == q
            mass += p
            target += q
            residual += r
            cells += 1
        assert mass == target == residual == 1 and peak == 4
    return len(assignments), len(distinct), cells


def tails():
    for n in range(4, 132, 2):
        b = [F(comb(n, k), 2**n) for k in range(n+1)]
        e = [F(0)]*(n+1)
        e[n//2] = 1-F(1, n)
        e[0] = e[n] = F(1, 2*n)
        o = [p + (q-p)/n for p, q in zip(b, e)]
        assert sum(abs(p-q) for p, q in zip(b, o)) <= F(2, n)
        for row in (b, e, o):
            assert sum(row) == 1
            assert sum((2*k-n)*p for k, p in enumerate(row)) == 0
            assert sum((2*k-n)**2*p for k, p in enumerate(row)) == n
        # Exponential weights with v=ln 4. Compare the uncentered moments.
        if n >= 32:
            assert o[n]*4**n >= F(5, 2)**n * 2**(n//4)
        assert 1-b[n//2] >= F(1, 2)
    return 64


if __name__ == "__main__":
    print("Permutation/list fields, conditional laws, corrected cells:", repair())
    print("Matched moment controls:", tails())
