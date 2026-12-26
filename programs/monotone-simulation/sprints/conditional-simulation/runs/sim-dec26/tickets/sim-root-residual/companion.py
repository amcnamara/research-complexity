"""Finite incidence and simultaneous matching controls for the added disjunct."""
from collections import Counter
from itertools import combinations, product
from math import perm


def incidence():
    checked = 0
    # Exact upper bound via the value-set involution in two small fields.
    for m, k, c in ((11, 5, 3), (13, 6, 3)):
        counts = Counter()
        for coefficients in product(range(m), repeat=c):
            values = tuple(sum(v*x**i for i, v in enumerate(coefficients)) % m
                           for x in range(1, k+1))
            counts[values] += 1
        assert len(counts) == m**c
        through, fixed = Counter(), Counter()
        for word in counts:
            assert word[::-1] in counts
            for j in range(c+1):
                for marked in combinations(sorted(set(word)), j):
                    through[marked] += 1
                    fixed[marked] += word == word[::-1]
        for marked, occurrences in through.items():
            j = len(marked)
            M = perm(k, j)*m**(c-j)
            assert occurrences <= M
            assert k*fixed[marked] <= (k-1)*M
            assert (occurrences+fixed[marked]) % 2 == 0
            orbits = (occurrences+fixed[marked]) // 2
            assert 2*k*orbits <= (2*k-1)*M
            checked += 1
    return checked


def matching():
    # Four blocks and b=1. Each has two groups. In a chosen group take
    # one or both singles and one position from the pair.
    n = 4
    bags = [()] + [(i,) for i in range(n)]
    def block(bit, pair, omission):
        singles = 3 if omission is None else 1 << omission
        return (singles | (4 << pair)) << (4*bit)
    low, high = [], []
    for bits, pairs in product(product(range(2), repeat=n), repeat=2):
        if sum(bits) % 2:
            for drops in product(range(2), repeat=n):
                low.append(tuple(map(block, bits, pairs, drops)))
        else:
            high.append(tuple(map(block, bits, pairs, [None]*n)))
    assert len(low) == 2048 and len(high) == 128

    def acceptance(row):
        states = {0}
        for x in row:
            states = {state ^ bit for state in states for bit in range(2)
                      if x & (3 << (4*bit)) and x & (12 << (4*bit))}
        return 1 in states

    assert all(map(acceptance, low)) and not any(map(acceptance, high))
    def collapse(entries, scope):
        sizes = Counter()
        for row in entries:
            sizes[tuple(row[i] for i in scope)] += 1
        return sizes
    tested = 0
    for s, t in product(bags, repeat=2):
        scope = sorted(set(s+t))
        j = len(scope)
        freq_low = collapse(low, scope)
        freq_high = collapse(high, scope)
        for row in high:
            high_value = tuple(row[i] for i in scope)
            assert freq_high[high_value]*4**j == len(high)
            values = []
            for word in high_value:
                group = int(word > 15)
                values.append([word ^ (1 << (4*group+o)) for o in (0, 1)])
            for z in product(*values):
                assert all(z[i] & high_value[i] == z[i] for i in range(j))
                assert freq_low[z]*8**j == len(low)
                tested += 1
    return len(low), len(high), tested


if __name__ == "__main__":
    print("incidence bounds", incidence())
    print("low, high, matched projections", *matching())
