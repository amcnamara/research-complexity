"""Exact tests for the two observation kernels and the adverse clique."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def plans(terms):
    for flags in product([False, True], repeat=len(terms)):
        yield tuple(t for t, f in zip(terms, flags) if f)


def satisfied(x, term):
    indices, sign, _ = term
    return prod(x[i] for i in indices) == sign


def weight(x, terms):
    return prod((t[-1] for t in terms if satisfied(x, t)), start=Q(1))


def pins(x, marks):
    touched = {i//3 for indices, _, _ in marks for i in indices}
    return tuple((i, bit) for i, bit in enumerate(x) if i//3 in touched)


def check(b):
    words = list(product([-1, 1], repeat=9))
    # The third coordinate of a touched triple is always disclosed.
    a = [((0,), -1, Q(9, 8)), ((0, 4), 1, Q(5, 2)), ((6,), 1, Q(3)),
         ((2, 6), -1, Q(8, 5)), ((5, 7), -1, Q(9, 7)), ((7, 8), 1, Q(4))]
    d = [(tuple(range(i, i+3)), sign, b) for i, sign in zip((0, 3, 6), (-1, 1, -1))]
    rival = [(edge, (-1)**j, Q(j % 4+2)) for j, edge in enumerate(combinations(range(9), 2))]
    base = {x: weight(x, a) for x in words}
    residual = {x: weight(x, d) for x in words}
    actual = {x: base[x]*residual[x] for x in words}
    proposal = {x: weight(x, rival) for x in words}
    cells = [defaultdict(dict), defaultdict(dict)]
    for x in words:
        for dest, terms in zip(cells, (a, d)):
            valid = [t for t in terms if satisfied(x, t)]
            total = 0
            for marks in plans(valid):
                prob = prod((1-1/t[-1] if t in marks else 1/t[-1] for t in valid),
                            start=Q(1))
                assert prob*weight(x, terms) == prod(t[-1]-1 for t in marks)
                dest[marks, pins(x, marks)][x] = prob
                total += prob
            assert total == 1
    squared = 0
    free = [0]*4
    for j, dest in enumerate(cells):
        for (_, pin), kernel in dest.items():
            assert len(kernel) == 2**(9-len(pin))
            x0 = next(iter(kernel))
            posterior_mass = sum(actual[x]*p for x, p in kernel.items())
            for x, p in kernel.items():
                if j == 0:
                    assert actual[x]*p*residual[x0] == actual[x0]*kernel[x0]*residual[x]
                    reweighted = proposal[x]/base[x]
                    assert proposal[x]*p*proposal[x0]/base[x0] == (
                        proposal[x0]*kernel[x0]*reweighted)
                else:
                    assert actual[x]*p*base[x0] == actual[x0]*kernel[x0]*base[x]
                    squared += actual[x]*p*p/posterior_mass
            if j == 0:
                free[3-len(pin)//3] += 1
    assert all(free)
    assert 1 <= squared <= (1+4*(1-1/b))**3
    # Independent proposals before veto. Use rational Laplace factor 2/3.
    laplace, total, marginal = 0, 0, [0]*3
    for marks in plans(a):
        prob = prod(1-1/t[-1] if t in marks else 1/t[-1] for t in a)
        untouched = set(range(3)) - {i//3 for S, _, _ in marks for i in S}
        for i in untouched:
            marginal[i] += prob
        total += prob
        laplace += prob*Q(2, 3)**len(untouched)
    assert total == 1
    assert laplace**2 <= prod(1-p+p*Q(2, 3)**2 for p in marginal)
    return len(cells[0]), len(cells[1]), sum(map(len, cells[0].values()))


def clique(d):
    count = 0
    for x in product([-1, 1], repeat=3*d):
        signs = []
        corners = 0
        for i in range(0, 3*d, 3):
            u, v, w = x[i:i+3]
            corner = int(max(u, v, w) == -1)
            assert -u*v*w-8*corner == -1+u+v+w-u*v-u*w-v*w
            corners += corner
            signs.extend((u, -v))
        if corners:
            assert sum(1-a*b for a, b in combinations(signs, 2)) >= 4*d-2
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    cases = [check(b) for b in (Q(1001, 1000), Q(5, 4))]
    print("lower records, upper records, lower atoms", *map(sum, zip(*cases)))
    print("clique words with rare corner", sum(clique(d) for d in range(1, 5)))
