"""Exact finite product-score and support-mixing checks."""
from itertools import product, combinations
from math import prod


def terms(groups, h):
    m = 2*groups*h
    return [(i,) for i in range(1, m+1)] + list(combinations(range(m+1), 2))


def mask_coeff(indices, g, h, choices):
    def coefficient(b):
        if len(b) == 1:
            return 0
        i, j = b
        if i == 0:
            return -1
        l, u = divmod(i-1, h)
        r, v = divmod(j-1, h)
        if r < g or l >= g:
            return -2 if r != l else 0
        A = choices[g*l+r-g]
        return (1 if u == v else -1) if (A >> u) & (A >> v) & 1 else 0
    return tuple(map(coefficient, indices))


def score(indices, coeff, X):
    return int(0 in X)-1+sum(c for t, c in zip(indices, coeff)
                            if all(i in X for i in t))


def repeated(g, h, i, j, S):
    return {1+l*h+s for l in (i, g+j) for s in range(h) if (S >> s) & 1}


def check(g, h):
    indices = terms(g, h)
    m = 2*g*h
    words = [{i for i, val in enumerate(w) if val}
             for w in product((0, 1), repeat=m+1)]
    count = rows = 0
    for array in product(range(1, 1 << h), repeat=g*g):
        a = mask_coeff(indices, g, h, array)
        for X in words:
            assert -(m+2)**2 <= score(indices, a, X) <= 0
            count += 1
        for ell, A in enumerate(array):
            i, j = divmod(ell, g)
            for S in range(1 << h):
                assert -score(indices, a, repeated(g, h, i, j, S)) == (1-(A & S).bit_count())**2
                rows += 1
    return count, rows


def mixing(g):
    indices = terms(g, 2)
    slots = list(product((1, 2), repeat=g*g))
    coeffs = [mask_coeff(indices, g, 2, x) for x in slots]
    witnessed = 0
    for i, j in combinations(range(len(slots)), 2):
        location = next(l for l in range(g*g) if slots[i][l] != slots[j][l])
        r, c = divmod(location, g)
        X = repeated(g, 2, r, c, 3)
        a, b = coeffs[i], coeffs[j]
        assert score(indices, a, X) == score(indices, b, X) == 0
        assert score(indices, tuple(map(max, a, b)), X) == 1
        diff = sum(u != v for u, v in zip(a, b))
        assert diff == 2*sum(u != v for u, v in zip(slots[i], slots[j]))
        witnessed += 1
    return witnessed


def filters():
    # Four counts. Zero on the diagonal. A positive small entry erases a pair.
    for t in range(5):
        for counts in product(range(6), repeat=4):
            value = prod(j-c for c in counts for j in range(1, t+1))
            assert (value == 0) == any(1 <= c <= t for c in counts)


if __name__ == "__main__":
    filters()
    checks = [check(g,h) for g,h in ((1,3),(2,2),(3,1))]
    print(sum(x for x, _ in checks), "scores,", sum(y for _, y in checks),
          "slot columns,", mixing(2), "mixed pairs, 6480 filter checks")
