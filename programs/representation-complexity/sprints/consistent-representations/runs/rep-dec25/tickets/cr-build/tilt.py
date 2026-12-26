"""Exact finite controls for tilt.md. Run with python3 -B tilt.py."""
from fractions import Fraction
from itertools import combinations, permutations
from math import isqrt, prod

PRIMES = (2, 3, 5, 7)
DEN = 2**40


def weights(d):
    # Use squared primes so the amplitude update is rational as well.
    return [prod(p for i, p in enumerate(PRIMES[:d]) if x >> i & 1)
            for x in range(1 << d)]


def private_factors(d, b, entire_range):
    g = [v*v for v in weights(d)]
    m = max(g)
    assert len(set(g)) == 1 << d
    primes = [p for p in range(2, m+1)
              if all(p % j for j in range(2, isqrt(p)+1))]
    candidates = range(1, m+1) if entire_range else g
    for a in candidates:
        n = DEN**2 + a * b**2
        for p in primes:
            while not n % p:
                n //= p
        # A prime above m occurs oddly. It cannot divide another numerator,
        # since it would divide DEN**2 times the nonzero index difference.
        assert isqrt(n)**2 != n
    print(d, "bits, odd large-prime factor certificates", len(candidates))


def cuts(d):
    for side in range(1, (1 << d)-1):
        rows = [x for x in range(1 << d) if x & side == x]
        cols = [x for x in range(1 << d) if x & side == 0]
        yield rows, cols


def matching(rows, cols, support):
    """Maximum matching, allowing unmatched rows."""
    if not rows:
        return 0
    best = matching(rows[1:], cols, support)
    for y in cols:
        if (rows[0] | y) in support:
            rest = tuple(z for z in cols if z != y)
            best = max(best, 1 + matching(rows[1:], rest, support))
    return best


def all_minors(d, supports):
    # Each subset is a basis element for the private radical extension.
    # Every supported determinant term has coefficient of absolute value one,
    # independently of the entry signs. Check for any coincident basis labels.
    count = full = 0
    for support in supports:
        for rows, cols in cuts(d):
            for k in range(1, min(len(rows), len(cols))+1):
                for rs in combinations(rows, k):
                    for cs in combinations(cols, k):
                        monomials = []
                        for perm in permutations(cs):
                            cells = frozenset(x | y for x, y in zip(rs, perm))
                            assert len(cells) == k
                            if cells <= support:
                                monomials.append(cells)
                        assert len(monomials) == len(set(monomials))
                        assert bool(monomials) == (matching(rs, cs, support) == k)
                        count += 1
                        full += bool(monomials)
    print(d, "bits, square minors", count, "supported", full)


def rank(mat):
    mat = [list(map(Fraction, row)) for row in mat]
    piv = 0
    for col in range(len(mat[0])):
        idx = next((i for i in range(piv, len(mat)) if mat[i][col]), None)
        if idx is None:
            continue
        mat[piv], mat[idx] = mat[idx], mat[piv]
        row = mat[piv]
        for j in range(piv+1, len(mat)):
            if mat[j][col]:
                ratio = mat[j][col] / row[col]
                mat[j] = [x-ratio*y for x, y in zip(mat[j], row)]
        piv += 1
        if piv == len(mat):
            break
    return piv


def joint(v, rows, cols):
    return rank([[a for y in cols for a in v[x | y]] for x in rows])


def update(d, v, b):
    out = []
    for w, vec in zip(weights(d), v):
        s = Fraction(b*w, DEN)
        pair = list(vec) + [0]*(len(vec) % 2)
        result = []
        for x, y in zip(pair[::2], pair[1::2]):
            result.extend([x-s*y, y+s*x])
        assert sum(x*x for x in result) == (1+s*s)*sum(x*x for x in vec)
        out.append(result)
    for rows, cols in cuts(d):
        assert joint(out, rows, cols) <= 2*joint(v, rows, cols)
    return out


def profiles():
    for mask in range(256):
        for r in (1, 2, 3, 4):
            v = [[(1 + (x + j) % 3)*(-1)**(j*x) if mask >> x & 1 else 0
                  for j in range(r)] for x in range(8)]
            update(3, v, 1)
    print("exact pair updates on all six oriented cuts", 256*4)
    # Two 2-by-2 disjoint blocks. The original vector has just one output.
    v = [[int(x & 1 == x >> 2 & 1)] for x in range(16)]
    out = update(4, v, 3)
    rows, cols = list(range(4)), list(range(0, 16, 4))
    assert joint(v, rows, cols) == 2 and joint(out, rows, cols) == 4
    q = [sum(x*x for x in vec) for vec in out]
    for first in (0, 1):
        a = 5*first
        assert q[a] * q[a+10] != q[a+2] * q[a+8]
    print("two-block joint ranks 2 to 4, both law determinants nonzero")
    # A table chosen after seeing lambda can cancel the perturbation.
    for w in weights(3):
        p = Fraction(DEN**2, DEN**2 + w*w)
        assert p * (1 + Fraction(w, DEN)**2) == 1


if __name__ == "__main__":
    private_factors(3, 1, True)
    private_factors(4, 3, False)
    all_minors(3, ({x for x in range(8) if mask >> x & 1} for mask in range(256)))
    all_minors(4, [set(range(16))])
    profiles()
