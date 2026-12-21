"""Exact small controls for the dilation proof. Python 3.13, standard library."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, prod


def mul(a, b):
    c = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def recurrence(nodes, steps):
    poly = [F(1)]
    for z in nodes:
        poly = mul(poly, [-z, 1])
    size = len(nodes)
    m = [[F(i == j) for j in range(size)] for i in range(size)]
    while len(m) < steps:
        m.append([-sum(a*v[j] for a, v in zip(poly, m[-size:])) for j in range(size)])
    return m


def det(rows):
    out = {}
    size = len(rows)
    for p in permutations(range(size)):
        current = {F(1): (-1)**sum(i > j for i, j in combinations(p, 2))}
        for i, col in enumerate(p):
            result = {}
            for q, val in current.items():
                for b, c in rows[i][col].items():
                    result[q*b] = result.get(q*b, 0) + c*val
            current = {x: v for x, v in result.items() if v}
        for q, val in current.items():
            out[q] = out.get(q, 0)+val
    return {x: v for x, v in out.items() if v}


def dilation(nodes, h):
    e = len(nodes)
    m = recurrence(nodes, h*e)
    rows = []
    for k, coeff in enumerate(m, 1):
        columns = []
        for a in range(e):
            for j in range(h):
                columns.append({F(b, k): (-1)**b*comb(k, b)*coeff[a]*comb(b, j)
                                for b in range(1, k+1) if coeff[a] and b >= j})
        rows.append(columns)
    return det(rows)


def row_tests():
    cases = 0
    for e in range(1, 4):
        for h in range(1, 4):
            if e*h > 6:
                continue
            for gap in (0, F(1, 8), F(1, 2**90)):
                nodes = [F(1, 2)+j*gap for j in range(e)]
                poly = dilation(nodes, h)
                assert poly
                if h*e == 4:
                    assert (F(1) in poly) == bool(gap)
                if e > 1 and h > 1 and not gap:
                    assert F(1) not in poly  # pure diagonal comparison really fails
                cases += 1
    return cases


def power_tests():
    count = 0
    for h in range(1, 6):
        for gap in (0, F(1, 8), F(1, 2**60)):
            for r in (F(1, 100), F(1, 2**30)):
                v = [F(1, 2)+i*gap for i in range(h)]
                a = [y/(1-2*r*y) for y in v]
                matrix = recurrence(a, 12)
                for y in a:
                    w = r*y
                    for b in range(h, len(matrix)):
                        assert w**b == sum(w**j*r**(b-j)*c
                                           for j, c in enumerate(matrix[b]))
                        count += 1
                for k in [1, 4, 7, 11]:
                    # Exact slow-row expansion, with the low amplitude operator
                    # and reduced remainder evaluated separately.
                    s = F(19, 20)
                    for y in a:
                        w = r*y
                        low = high = F(0)
                        for b in range(k+1):
                            factor = (-1)**b*comb(k, b)*s**b
                            low += factor*sum(comb(b, j)*w**j for j in range(h))
                            for l in range(h, b+1):
                                high += factor*comb(b, l)*sum(
                                    w**j*r**(l-j)*c for j, c in enumerate(matrix[l]))
                        assert low+high == (1-(1+w)*s)**k
                        count += 1
    return count


def shifted():
    cases = 0
    for h in range(2, 11):
        for i, j in combinations(range(h), 2):
            assert len({F(k-i, k-j) for k in range(h, h+200)}) == 200
            cases += 1
        for k in range(h, h+10):
            for l in range(h, k):
                weights = [prod(F(l-i, a-i) for i in range(h) if i != a)
                           for a in range(h)]
                for j in range(h):
                    assert sum(w*comb(k-a, j) for a, w in enumerate(weights)) == comb(k-l, j)
                    cases += 1
    return cases


if __name__ == "__main__":
    print("formal dilation minors", row_tests())
    print("exact power reductions and full slow rows", power_tests())
    print("shift and ratio checks", shifted())
