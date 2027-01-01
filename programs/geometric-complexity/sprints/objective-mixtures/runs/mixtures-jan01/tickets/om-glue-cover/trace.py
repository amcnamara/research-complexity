"""Exact rational tests of partial traces, signed matchings and partition errors."""
from fractions import Fraction as F
from itertools import product, permutations
from random import Random

rng = Random(316)


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def minus(x, y, c=1):
    return tuple(a-b*c for a, b in zip(x, y))


def orthogonal(rows):
    ans = []
    for r in rows:
        x = tuple(map(F, r))
        for u, norm in ans:
            x = minus(x, u, dot(x, u)/norm)
        d = dot(x, x)
        if d:
            ans.append((x, d))
    return ans


def partial(basis, s, b):
    return tuple(sum(x[i+j*b]*x[k+j*b]/d for x, d in basis for j in range(2*s))
                 for i in range(b) for k in range(b))


def reflect(v, p, signs, s, b):
    y = [None]*len(v)
    for i, j in enumerate(p):
        for k in range(b):
            y[i*b+k] = signs[i]*v[(s+j)*b+k]
            y[(s+j)*b+k] = signs[i]*v[i*b+k]
    return tuple(y)


def reflections():
    cases = 0
    for s, b in ((2, 1), (2, 2), (3, 2)):
        choices = list(product(permutations(range(s)), product((-1, 1), repeat=s)))
        def unit(j):
            return tuple(int(i == j) for i in range(2*s*b))
        for r in range(2*s*b+1):
            for style in range(2):
                rows = ([unit(i) for i in range(r)] if style == 0 else
                        [tuple(rng.randrange(-2, 3) for _ in range(2*s*b)) for _ in range(r)])
                basis = orthogonal(rows)
                tr = partial(basis, s, b)
                total = 0
                for p, sig in choices:
                    shifted = [reflect(v, p, sig, s, b) for v, _ in basis]
                    inside = len(basis)-len(orthogonal(minus(x, y)
                                  for (x, _), y in zip(basis, shifted)))
                    energy = sum(dot(y, z)**2/(d*e) for (_, d), y in zip(basis, shifted)
                                 for z, e in basis)
                    assert inside <= energy
                    total += energy
                    cases += 1
                assert s*total <= len(choices)*dot(tr, tr)
    return cases


def variance():
    cases = 0
    s, b = 2, 3
    for t in range(5):
        groups = [[tuple(rng.randrange(-2, 3) for _ in range(2*s*b)) for _ in range(j)]
                  for j in (1, 2, 1, 3, 1)]
        values = {}
        for u in product((0, 1), repeat=len(groups)):
            rows = [x for g, bit in zip(groups, u) if bit for x in g]
            values[u] = partial(orthogonal(rows), s, b)
        for u, tr in values.items():
            for j, g in enumerate(groups):
                v = u[:j]+(1-u[j],)+u[j+1:]
                diff = minus(tr, values[v])
                assert dot(diff, diff) <= len(g)**2
        for p in (F(1, 5), F(1, 3), F(1, 2)):
            def mean(f):
                return sum(f(y)*p**sum(u)*(1-p)**(len(u)-sum(u)) for u, y in values.items())
            avg = [mean(lambda y: y[j]) for j in range(b*b)]
            assert mean(lambda y: dot(y, y)) - dot(avg, avg) <= (
                p*(1-p)*sum(len(g)**2 for g in groups))
            cases += 1
    return cases


def action_check():
    # K is a binary subspace of inequalities. Verify the rank of
    # restrictions to K of the parts of K-perpendicular supported on a cut.
    n = 4
    all_masks = list(range(1 << n))

    def subspaces():
        spaces = {frozenset([0])}
        for _ in range(n):
            spaces = {S.union(x ^ v for x in S) for S in spaces for v in all_masks}
        return spaces
    spaces = subspaces()
    assert len(spaces) == 67
    def dim(S):
        return len(S).bit_length()-1
    for K in spaces:
        perp = [v for v in all_masks if all((v & x).bit_count() % 2 == 0 for x in K)]
        for cut in all_masks:
            rank = dim({tuple((x & v & cut).bit_count() % 2 for x in K) for v in perp})
            sides = dim({x for x in K if not x & cut}) + dim({x for x in K if not x & ~cut})
            assert rank == dim(K)-sides
    return len(spaces)*len(all_masks)


def rescaling():
    # Two fixed first-column directions are heavy at cap 2 times
    # the mean dimension divided by the initial number of columns.
    base = [(1, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0, 0, 0)]
    T = partial(orthogonal(base+[(0, 4, 1, 0, 0, 0, 0, 0)]), 1, 4)
    assert T[0] == 2 > F(2*3, 4)
    # Separately test two kept columns at a tighter cap.
    # The mean partial trace on the quotient would exceed cap 7/10
    # in its first direction without the final scaling.
    # Two lines in a common row, either (4,1) or (4,-1).
    for factor in (F(1), F(1, 4)):
        p, q = (partial(orthogonal([(4*factor, t, 0, 0)]), 1, 2) for t in (1, -1))
        avg = tuple((i+j)/2 for i, j in zip(p, q))
        assert avg[1] == avg[2] == 0
        assert (avg[0] > F(7, 10)) == (factor == 1)
    return avg


if __name__ == "__main__":
    print("signed reflection instances", reflections())
    print("Bernoulli checks", variance())
    print("cuts", action_check())
    print("scaled partial trace", rescaling())
