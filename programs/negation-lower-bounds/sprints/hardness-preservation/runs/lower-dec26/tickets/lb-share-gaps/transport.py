"""Check the signed interpolation and both quotient bounds on small grids."""

from fractions import Fraction as Rat
from itertools import combinations
from math import comb, factorial, prod


def one_source(j, nodes):
    q = len(nodes)
    weights = {
        y: (-1)**(y-j) * prod(Rat(j-t, y-t) for t in nodes if t != y)
        for y in nodes
    }
    residual = {j: Rat(1), **{k: -v for k, v in weights.items()}}
    a = []
    for h in range(nodes[-1]+1):
        x = residual.get(h, 0)
        for s in range(1, min(q, h)+1):
            x -= a[h-s]*comb(q, s)
        a.append(x)
    assert all(not a[h] for h in range(nodes[-1]-q+1, nodes[-1]+1))
    mass = Rat(prod(y-j for y in nodes), factorial(q))
    assert sum(map(abs, a)) == mass
    for h in range(j, len(a)):
        assert 0 <= (-1)**(h-j)*a[h] <= min(mass, comb(q+h-j-1, h-j))
        if h < nodes[0]:
            assert a[h].denominator == 1


def main():
    grids = 0
    for size in range(2, 10):
        for knots in combinations(range(13), size):
            one_source(knots[0], knots[1:])
            grids += 1
    print("exact signed transport grids", grids)


if __name__ == "__main__":
    main()
