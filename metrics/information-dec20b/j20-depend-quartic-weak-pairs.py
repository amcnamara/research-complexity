"""Exact tests of weak-pair cavity and contraction formulas."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial, prod
from random import Random


@cache
def partitions(n):
    if n == 0:
        return ((),)
    rows = []
    for pi in partitions(n-1):
        rows.append(pi + ((n-1,),))
        for k in range(len(pi)):
            rows.append(pi[:k]+(pi[k]+(n-1,),)+pi[k+1:])
    return tuple(rows)


def tau(odds):
    return (odds-1)/(odds+1)


def derivatives(m):
    return (m, 1-m*m, -2*m*(1-m*m), -2*(1-m*m)*(1-3*m*m))


def chain(coeff, jets, args):
    return sum(coeff[len(pi)] * prod(jets[tuple(args[k] for k in block)]
                                     for block in pi) for pi in partitions(len(args)))


def check_case(field, edges):
    # e^(2h_i) and e^(2J_ij) make every derivative rational.
    n = len(field)
    sites = tuple(range(n))
    args_list = [indices for k in (1, 2, 3) for indices in product(sites, repeat=k)]
    words = list(product((-1, 1), repeat=n))
    weights = [prod(field[i] for i in sites if x[i] > 0) *
               prod(w for (i, j), w in edges.items() if x[i] == x[j])
               for x in words]
    mass = sum(weights)

    @cache
    def moment(indices):
        return sum(w * prod(x[i] for i in indices) for w, x in zip(weights, words))/mass

    def cumulant(indices):
        return sum((-1)**(len(pi)-1)*factorial(len(pi)-1) *
                   prod(moment(tuple(indices[k] for k in block)) for block in pi)
                   for pi in partitions(len(indices)))

    def recurse(active, h, i):
        remaining = tuple(j for j in active if j != i)
        out = {args: F(args == (i,)) for args in args_list}
        odds = h[i]
        for j in remaining:
            weight = edges.get(tuple(sorted((i, j))), F(1))
            if weight == 1:
                continue
            hs = list(h)
            for k in remaining:
                if k != j:
                    c = edges.get(tuple(sorted((i, k))), F(1))
                    hs[k] *= c if k < j else 1/c
            child, jets = recurse(remaining, hs, j)
            odds *= (child*weight + 1)/(child+weight)
            plus = derivatives(tau(child*weight))
            minus = derivatives(tau(child/weight))
            coeff = [F(0)] + [(a-b)/2 for a, b in zip(plus, minus)]
            for args in args_list:
                out[args] += chain(coeff, jets, args)
        for k, bound in enumerate((2, 4, 40), start=1):
            assert sum(abs(v) for a, v in out.items() if len(a) == k) <= bound
        return odds, out

    for i in sites:
        odds, h_jets = recurse(sites, field, i)
        m = tau(odds)
        assert m == moment((i,))
        for args in args_list:
            assert chain(derivatives(m), h_jets, args) == cumulant((i,)+args)
    return n*len(args_list)


def selector_test():
    rng = Random(713)
    n = 5
    # At a common point z, signed row extrema exactly maximize the contraction.
    f = {tuple(j for j in range(n) if j != i): rng.randint(-9, 9) for i in range(n)}
    count = 0
    for _ in range(5):
        z = [rng.randint(-8, 8) for i in range(n)]
        matrix = [[sum(a*prod(z[k] for k in e if k not in (i, j))
                       for e, a in f.items() if i in e and j in e and i != j)
                   for j in range(n)] for i in range(n)]
        bound = sum(max(map(abs, row)) for row in matrix)
        rows = [[val*sign for val in row for sign in (-1, 1)] for row in matrix]
        assert max(map(sum, product(*rows))) == bound
        count += (2*n)**n
    return count


if __name__ == "__main__":
    n = 4
    strong = F(9, 8)  # 3 log(9/8)/2 < 1/4
    dense = {(i, j): strong**((-1)**(i+j)) for i in range(n) for j in range(i+1, n)}
    fields = [F(1), F(1, 7), F(4), F(10**10)]
    print("cumulants including repeats", sum(
        check_case(h, graph) for h, graph in [
            (fields, dense), (fields, dict(list(dense.items())[1:4])),
            ([F(1)]*4, dense), (fields, {})]))
    print("signed row selections", selector_test())
