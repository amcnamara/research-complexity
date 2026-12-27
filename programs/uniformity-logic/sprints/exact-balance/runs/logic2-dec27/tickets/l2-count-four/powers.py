"""Recover aggregate component weights without seeing a component partition."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod


def columns(b, n):
    """Products p_i^m_i of weighted degree n as coefficient vectors."""
    def parts(left, hi, seq):
        if left == 0:
            yield seq
        for i in range(1, min(left, hi)+1):
            yield from parts(left-i, i, seq+(i,))

    for sizes in parts(n, b, ()):
        poly = Counter()
        for colors in product(range(b), repeat=len(sizes)):
            deg = [0]*b
            for a, i in zip(colors, sizes):
                deg[a] += i
            poly[tuple(deg)] += 1
        yield sizes, poly


def solve(cols, data):
    keys = sorted(set().union(*(set(p) for p in cols.values()), set(data)))
    table = [list(map(Fraction, [p[k] for p in cols.values()]+[data[k]])) for k in keys]
    for j in range(len(cols)):
        i = next(i for i in range(j, len(keys)) if table[i][j])
        table[i], table[j] = table[j], table[i]
        table[j] = [x/table[j][j] for x in table[j]]
        for i in range(len(keys)):
            if i != j and table[i][j]:
                table[i] = [a-table[i][j]*b for a, b in zip(table[i], table[j])]
    assert not any(any(row) for row in table[len(cols):])
    return {s: table[i][-1] for i, s in enumerate(cols)}


def check(b, n):
    cols = dict(columns(b, n))
    # Each case has an integer signed weight. Some artificial multi-mark
    # cases are removed. All single-representative choices must stay.
    terms = Counter()
    target = Counter()
    for number, sizes in enumerate(cols, 1):
        value = number*(-1)**number
        target[len(sizes)] += value
        for marks in product(*(range(1, k+1) for k in sizes)):
            if max(marks) > 1 and (number+sum(marks)) % 3 == 1:
                continue
            choices = prod(comb(k, j) for k, j in zip(sizes, marks))
            for colors in product(range(b), repeat=len(sizes)):
                monomial = tuple(sum(k for a, k in zip(colors, sizes) if a == i)
                                 for i in range(b))
                terms[sum(marks), monomial] += value*choices
    got = Counter()
    for r in range(1, n+1):
        data = Counter({m: x for (j, m), x in terms.items() if j == r})
        for sizes, wt in solve(cols, data).items():
            if len(sizes) == r:
                got[r] += wt/prod(sizes)
    assert got == target
    return len(cols), len(terms)


if __name__ == "__main__":
    cases = [check(3, n) for n in range(1, 8)] + [check(4, 5)]
    print("palette inversions", len(cases), "max columns and terms", tuple(map(max, zip(*cases))))
