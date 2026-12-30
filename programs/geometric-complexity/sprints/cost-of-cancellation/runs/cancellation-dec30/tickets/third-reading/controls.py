"""Exact probes on segments and the tractable cardinality image only."""
from fractions import Fraction
from itertools import combinations, permutations, product


def hinge(x):
    return max(0, x)


def triple_difference(f, a, b, c):
    return sum((-1)**(3-i-j-k) * f(a+i, b+j, c+k)
               for i, j, k in product(range(2), repeat=3))


def segments():
    def joint(x, y, z):
        return hinge(x+y+z)

    def pairwise(x, y, z):
        return hinge(x+y) + hinge(x+z) + hinge(y+z)

    for i, j in product(range(32), repeat=2):
        assert triple_difference(pairwise, i, -j, -2) == 0
        # The matrix is lower bidiagonal with a nonzero diagonal.
        assert triple_difference(joint, i, -j, -2) == (i == j) - (i == j+1)
    print("one joint hinge, mixed difference rank 32, pairwise rank 0")


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def probes(rows=2, m=4):
    # Final coordinate prices the squared cardinality.
    cells = rows * m
    generators = {(0,)*(cells+1)}
    for i in range(rows):
        for k in range(1, m+1):
            for subset in combinations(range(i*m, (i+1)*m), k):
                generators.add(tuple(int(j in subset) for j in range(cells)) + (k*k,))

    def active(w):
        scores = [(sum(p*q for p, q in zip(v, w)), v) for v in generators]
        best = max(scores)[0]
        return {v for score, v in scores if score == best}

    def profile(orders):
        w = [0]*cells + [1]
        prefixes = {(0,)*(cells+1)}
        for order in orders:
            for k, column in enumerate(order, 1):
                w[column] = 1-2*k
                prefixes.add(tuple(int(j in order[:k]) for j in range(cells)) + (k*k,))
        return tuple(w), prefixes

    # Arbitrary a near zero, b chosen to restore the tied profiles.
    a = tuple(Fraction(j % 3 - 1, 8) for j in range(cells)) + (0,)
    c = (-4,)*cells + (-2,)
    empty = {(0,)*(cells+1)}
    assert active(add(a, c)) == empty
    orders = [list(permutations(range(i*m, (i+1)*m))) for i in range(rows)]
    fixed = []
    all_faces = set()
    for sigma in product(*orders):
        w, prefixes = profile(sigma)
        b = tuple(q-x for q, x in zip(w, a))
        assert active(add(b, c)) == empty
        assert active(add(a, b)) == prefixes
        all_faces.add(frozenset(prefixes))
        if all(order[-1] == (i+1)*m-1 for i, order in enumerate(sigma)):
            fixed.append(sigma)
    assert len(all_faces) == len(orders[0])**rows

    # The free (a,b) list supplies all these old conditional columns.
    def derivative(sigma, z):
        result = 0
        for order in sigma:
            value = 0
            for column in order:
                value += z[column]
                result = max(result, value)
        return result

    checks = 0
    for pi in fixed:
        certificate = [0]*len(fixed)
        for signs in product((-1, 1), repeat=rows*(m-1)):
            z = [0]*cells
            for i, order in enumerate(pi):
                for k, j in enumerate(order[:-1]):
                    z[j] = (2**k) * signs[(m-1)*i+k]
                z[order[-1]] = -sum(z[j] for j in order[:-1])
            plus = z.copy()
            plus[pi[0][-1]] += 1
            for index, sigma in enumerate(fixed):
                change = derivative(sigma, plus) - derivative(sigma, z)
                certificate[index] += (-1)**signs.count(1) * change
                checks += 1
        assert certificate == [int(pi == sigma) for sigma in fixed]
    print(len(all_faces), "different tied faces,", len(fixed),
          "independent free columns,", checks, "signed probe pairs")


if __name__ == "__main__":
    segments()
    probes()
