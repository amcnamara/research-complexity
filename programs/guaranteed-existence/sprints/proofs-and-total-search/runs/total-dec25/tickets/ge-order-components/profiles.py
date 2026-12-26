"""Check the five-slot identity without quotienting by triangle rotations."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations


def template(n, mask):
    return [(i, j) if mask & (1 << b) else (j, i)
            for b, (i, j) in enumerate(combinations(range(n), 2))]


def concatenate(*blocks):
    edges = []
    start = 0
    for size, block in blocks:
        edges.extend((i, start + j) for i in range(start) for j in range(size))
        edges.extend((start + i, start + j) for i, j in block)
        start += size
    return start, edges


def profiles(n, edges):
    # Each cyclic alignment is counted separately. Keys retain all zero masks.
    assert len(edges) == len({tuple(sorted(e)) for e in edges}) == n*(n-1)//2
    assert {j for i, j in edges} == set(range(n))  # no minimum
    edges = set(edges)
    result = Counter()
    for a, b, c in permutations(range(n), 3):
        if {(a, b), (b, c), (c, a)} <= edges:
            masks = [sum(1 << i for i, v in enumerate((a, b, c)) if (x, v) in edges)
                     for x in set(range(n)) - {a, b, c}]
            result[tuple(sorted(masks))] += 1
    return result


def translate(four, j):
    return Counter({k + (7,)*j: v for k, v in four.items()})


def check_profiles():
    rows = {844: -5, 10: 5, 12: -5, 41: 5, 76: 1}
    assert sum(rows.values()) == 1
    signed = Counter()
    cost = 0
    for mask, c in rows.items():
        counts = profiles(5, template(5, mask))
        print(mask, sorted(counts.elements()))
        signed.update({k: v*c for k, v in counts.items()})
        cost += abs(c) * counts.total()
    assert cost == 3 * 70
    block = (4, template(4, 4))
    four = profiles(*block)
    assert four == Counter({(i,): 1 for i in range(1, 7)})
    assert signed == Counter({k: 5*v for k, v in translate(four, 1).items()})
    triangle = (3, template(3, 2))
    for j in range(3, 12):
        head = [triangle] + [(1, [])] * (j - 3)
        left = profiles(*concatenate(*head, block))
        right = profiles(*concatenate(*head, (4, template(4, 0))))
        assert left.total() + right.total() == 3 * 4
        left.subtract(right)
        assert left == translate(four, j)
    print('profile identity and shifts 3 through 11 passed')


def square(coeffs):
    out = [0] * (2 * len(coeffs) - 1)
    for i, a in enumerate(coeffs):
        for j, b in enumerate(coeffs):
            out[i+j] += a*b
    return out


def check_polynomial():
    u = [0, 1]
    for step in range(1, 7):
        m = 2 ** step
        u = [4 * ((u[i] if i < len(u) else 0) - v) for i, v in enumerate(square(u))]
        assert len(u) == m+1 and u[:2] == [0, m*m]
        assert sum(map(abs, u)) <= 8**(m-1)
        q = [0] + square([0] + u[2:])  # numerator over m^4
        assert len(q) == 2*m and q[:3] == [0]*3
        assert sum(map(abs, q)) <= m**4 * 64**m
        for i in range(101):
            z = Fraction(i, 100)
            value = 0
            for c in reversed(q):
                value = value*z + c
            assert 0 <= z - value/m**4 <= Fraction(2, m*m)
        assert 1800*m**4 * 64**m <= 2**(20*m)
    print('coefficient checks and 101 rational arguments for dyadic m = 2,...,64 passed')


if __name__ == '__main__':
    check_profiles()
    check_polynomial()
