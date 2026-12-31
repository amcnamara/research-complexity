"""Exact checks on simultaneous decoder changes and four-word identities."""
from itertools import combinations, product

from sympy import Matrix, Rational, eye, ones

from check_sharing import multiplier_dimension, rank


def cubic_rows():
    # Full u=2 nonzero grid. The adjusted scalar decoder is used
    # separately in each output, so all four output-map entries have
    # the same multiplier test, with disjoint coefficient variables.
    words = [x for x in product(range(16), repeat=2) if any(x)]
    p = {(a, b): Matrix([Rational((a+b)**(3-j)*b**j, (a+b)**2)
                         for j in range(4)]) for a, b in words}
    q = p.copy()
    pivots = ((1, 0), (0, 1), (1, 1), (1, 2))
    assert rank(Matrix.hstack(*(p[x] for x in pivots))) == 4
    for x in pivots[1:]:
        q[x[0]+2, x[1]] = p[x]+2*p[1, 0]
    y = Matrix(words)
    original, changed = [Matrix.hstack(*(a[x] for x in words)).T for a in (p, q)]
    assert sum(p[x] != q[x] for x in words) == 3
    d = Matrix([[1, -1, 0, 0], [0, 1, 0, 0]])
    for a, dim in ((original, 3), (changed, 1)):
        assert a*d.T == y and rank(a) == 4
        assert multiplier_dimension(y, a) == dim
        # A dense invertible re-expression leaves the dimension unchanged.
        assert multiplier_dimension(y, a*(eye(4)+ones(4))) == dim
    print("grid words, replacements, scalar dimensions", len(words), 3, 3, 1)


def stability():
    # Three copies of a triangle in a plane and one independent outlier.
    # Each vector is used in both outputs. Check all subfamilies.
    rows = [(1, 0, 0), (0, 1, 0), (1, 1, 0)]*3+[(0, 0, 1)]
    n = len(rows)
    dims = [2*rank(Matrix([x for i, x in enumerate(rows) if b >> i & 1]))
            if b else 0 for b in range(1 << n)]
    seen = 0
    for w in range(1, 5):
        costs = [n-a.bit_count()+w*d for a, d in enumerate(dims)]
        for a, cost in enumerate(costs):
            if cost != min(costs):
                continue
            assert n-a.bit_count() <= w*dims[-1]
            for b, d in enumerate(dims):
                if b & a == b and a.bit_count()-b.bit_count() < w:
                    assert dims[a] == d
                    seen += 1
    print("stable subfamilies", seen)


def grid_budgets():
    # Use integers to check the digit shift and tail estimates
    # simultaneously at the largest allowed rank.
    for u in range(16, 161):
        k, r, n = u**4, u**3, u**(4*u)
        assert n > 40*r
        assert 5*(k-u**2)**u > 4*n
        assert 2*(k+1)*128*r <= k**(u//2)
        # log2 of the number of linear zero patterns, using at most
        # u**3 equations per lift, padded by a blank.
        bits = u**5 * (u**3*n*(n+1)+1).bit_length()
        assert n > (bits+1)*1024*r
    print("grid size budgets", 145)


def sign_links():
    # All pairs of possible Hamming distances to the two anchors,
    # grouped by numbers of negative signs inside and outside the split.
    cases = 0
    shortfall = []
    for u in range(10, 201):
        n = u//2
        assert 5*n >= u and 5*n <= 4*u
        for i, j in product(range(n+1), range(u-n+1)):
            cases += 1
            assert any(u <= 5*d <= 4*u for d in (i+j, n-i+j))
        if 2**((u+4)//5) <= 2*(3*u**3+4):
            shortfall.append(u)
    assert max(shortfall) == 115
    # Verify rank on the three coordinate types for any nontrivial split.
    assert abs(Matrix([[1, 1, 1], [1, -1, 1], [1, -1, -1]]).det()) == 4
    print("sign distance cases", cases)


def independent_pair(x, y):
    return any(x[i]*y[j] != x[j]*y[i] for i, j in combinations(range(len(x)), 2))


def rank_three(x, y, t):
    for i, j, k in combinations(range(len(x)), 3):
        if (x[i]*(y[j]*t[k]-t[j]*y[k]) - x[j]*(y[i]*t[k]-t[i]*y[k])
                + x[k]*(y[i]*t[j]-t[i]*y[j])):
            return True
    return False


def rectangles(u, alphabet):
    words = list(product(alphabet, repeat=u))
    n, b = u//2, len(alphabet)
    total, missed, dependent = len(words)**2, 0, 0
    seen = set()
    for z, t in product(words, repeat=2):
        x, y = z[:n]+t[n:], t[:n]+z[n:]
        seen.add((x, y))
        assert all(a+b == c+d for a, b, c, d in zip(x, y, z, t))
        valid = independent_pair(x[:n], y[:n]) and independent_pair(x[n:], y[n:])
        full = rank_three(x, y, t)
        assert not valid or full
        missed += not valid
        dependent += not full
    assert len(seen) == total
    assert dependent <= missed and missed*b**n <= 2*(b+1)*total
    print("alphabet, width, pairs, dependent, half-test misses", b, u, total,
          dependent, missed)


if __name__ == "__main__":
    cubic_rows()
    stability()
    grid_budgets()
    sign_links()
    rectangles(7, (-1, 1))
    rectangles(5, range(3))
