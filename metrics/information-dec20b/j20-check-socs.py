"""Small exact checks of the balanced split and moment hypotheses."""
from fractions import Fraction as F
from functools import cache
from itertools import permutations
from math import comb, prod


@cache
def ordered(xs):
    """All bracketings on a given leaf sequence, store splits as masks."""
    if len(xs) == 1:
        return ((),)
    scope = sum(1 << i for i in xs)
    result = []
    for k in range(1, len(xs)):
        left = sum(1 << i for i in xs[:k])
        for a in ordered(xs[:k]):
            for b in ordered(xs[k:]):
                result.append(((scope, min(left, scope-left)),) + a + b)
    return tuple(result)


def trees(d):
    seen = {}
    count = 0
    for xs in permutations(range(d)):
        for t in ordered(xs):
            count += 1
            key = tuple(sorted(t))
            seen[key] = seen.get(key, 0)+1
    assert set(seen.values()) == {2**(d-1)}
    trees = [dict(k) for k in seen]
    for i, a in enumerate(trees):
        scope = (1 << d)-1
        while 3*scope.bit_count() > 2*d:
            left = a[scope]
            scope = max((left, scope-left), key=int.bit_count)
        assert d <= 3*scope.bit_count() <= 2*d
        for j, b in enumerate(trees):
            # Compare only product pairs having the exact same scope.
            assert all(v == b.get(k, v) for k, v in a.items()) == (i == j)
    return count, len(seen), len(seen)**2


def quadratic(f, b):
    return sum(sum(x*y for x, y in zip(f, col))**2 for col in b)


def dictionary():
    # Two shared stopped features, one linearly dependent feature.
    # Repeated uses in an amplitude include exact signed cancellations.
    cases = 0
    for x in range(-3, 4):
        for y in range(-3, 4):
            f = [x, 2*x+1, 4*x+1]
            shared = y*f[0]+f[1]
            actual = [shared+y*f[2]-y*f[0], y*shared-f[2], shared-shared]
            b = [[0, 1, y], [y*y, y, -1], [0, 0, 0]]
            gram = [[sum(v[i]*v[j] for v in b) for j in range(3)] for i in range(3)]
            trace = sum(f[i]*f[j]*gram[j][i] for i in range(3) for j in range(3))
            assert trace == quadratic(f, b) == sum(v*v for v in actual)
            cases += 1
    return cases


def pseudo(m):
    # Moments of squarefree monomials obtained by evaluating the
    # normalized falling factorial at m/2, no Lagrange table as input.
    mu = [F(1)]
    for i in range(m):
        mu.append(mu[-1]*F(m-2*i, 2*(m-i)))
    basis = [i for i in range(2**m) if 2*i.bit_count() <= m]
    mat = [[mu[(i | j).bit_count()] for j in basis] for i in basis]
    # Exact elimination with zero-pivot tests on the remaining block.
    r = 0
    while mat:
        pivot, row = mat[0][0], mat[0][1:]
        assert pivot >= 0
        if not pivot:
            assert not any(row)
            mat = [v[1:] for v in mat[1:]]
        else:
            r += 1
            mat = [[v[j+1] - v[0]*a/pivot for j, a in enumerate(row)]
                   for v in mat[1:]]
    # Signed masses per level from inclusion-exclusion on forced zeros.
    weight = [comb(m, i)*sum((-1)**j*comb(m-i, j)*mu[i+j] for j in range(m-i+1))
              for i in range(m+1)]
    assert sum(weight) == 1
    assert all((w*2**m / comb(m, i))**2 <= m**3 for i, w in enumerate(weight))
    assert max(abs(w*2**m/comb(m, i)) for i, w in enumerate(weight)) == F((m+1)*comb(m+1, (m+1)//2), 2**(m+1))
    for z in (F(1), 1-F(1, 4*m)):
        # Conditional second moment via independent bit variances.
        vals = [(z*F((2*t-m)**2, 4) + (1-z)*m/4 - F(1, 8))/m**2 for t in range(m+1)]
        assert sum(w*v for w, v in zip(weight, vals)) == -F(1, (8 if z == 1 else 16)*m*m)
    return m, len(basis), r


if __name__ == "__main__":
    print("ordered and unoriented trees, comparisons", trees(6))
    print("shared feature checks", dictionary())
    print("odd size, moments, ordinary rank of PSD moment matrix", [pseudo(m) for m in [5, 7]])
