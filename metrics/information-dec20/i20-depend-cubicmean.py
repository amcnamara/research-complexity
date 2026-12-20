"""Checks for the four-copy cubic proof. Standard library, exact integer log scores."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod
from random import Random


def replicas():
    rng = Random(2051)
    # Three tested triples, one inactive triple and a frozen control.
    terms = {e: rng.randrange(-9, 10) for d in (1, 2, 3)
             for e in combinations(range(13), d)}
    terms[0, 1, 2] = 4
    terms[3, 4, 5] = -5
    terms[6, 7, 8] = 7
    terms[0, 1, 12] = 10**24
    terms[3, 7, 12] = -(10**27)
    axis = (0, 1, 3, 4, 6, 7)
    # Fixed inactive words. In the first pair the leading bits agree.
    inactive = ((1, 1, 0), (1, 0, 1), (0, 0, 1), (1, 0, 0))

    def height(x):
        return sum(a for e, a in terms.items() if all(x[i] for i in e))

    def words(h, c, t):
        x = tuple(u for j in range(3) for u in (*t[2*j:2*j+2], c[j]))
        y = tuple(1-u if i in axis else u for i, u in enumerate(x))
        return (x+inactive[2*h]+(1,), y+inactive[2*h+1]+(1,))

    total_matrix = None
    checks = flips = 0
    letters = list(product((0, 1), repeat=6))
    for signs in product((0, 1), repeat=3):
        matrices = []
        for h in (0, 1):
            c = tuple(s ^ h for s in signs)
            values = {t: sum(map(height, words(h, c, t))) for t in letters}
            base = values[(0,)*6]
            linear = {i: values[tuple(int(a == i) for a in axis)]-base for i in axis}
            coeff = {}
            x, y = words(h, c, letters[0])
            for i, j in combinations(axis, 2):
                coeff[i, j] = (values[tuple(int(a in (i, j)) for a in axis)]
                               - base - linear[i]-linear[j])
                mid = 2*terms[i, j] + sum(
                    a*(x[k]+y[k]) for e, a in terms.items()
                    if len(e) == 3 and i in e and j in e for k in e if k not in (i, j))
                assert coeff[i, j] == mid
            matrices.append(coeff)
            for t, value in values.items():
                xx, yy = words(h, c, t)
                assert value == (base + sum(linear[i]*xx[i] for i in axis)
                                 + sum(a*xx[i]*xx[j] for (i, j), a in coeff.items()))
                checks += 1
                for b, i in enumerate(axis):
                    def gap(z, i=i):
                        return (height(z[:i]+(1,)+z[i+1:])
                                - height(z[:i]+(0,)+z[i+1:]))
                    diff = (values[t[:b]+(1,)+t[b+1:]]-values[t[:b]+(0,)+t[b+1:]])
                    assert diff == gap(xx)-gap(yy)
                    flips += 1
        current = {p: matrices[0][p]+matrices[1][p] for p in matrices[0]}
        if total_matrix is None:
            total_matrix = current
        assert total_matrix == current
        for i in (0, 3, 6):
            own = 2*(2*signs[i//3]-1)*terms[i, i+1, i+2]
            rest = 2*sum(terms[i, i+1, j]*(2*signs[j//3]-1)
                         for j in (2, 5, 8) if j > i+2)
            rest += 2*sum(terms[j, i, i+1]*(2*signs[j//3]-1)
                          for j in (2, 5, 8) if j < i)
            rest += sum(terms[i, i+1, j+9]*(inactive[0][j]+inactive[1][j]
                        - inactive[2][j]-inactive[3][j]) for j in range(3))
            assert matrices[0][i, i+1]-matrices[1][i, i+1] == own+rest
    print(f"{checks} quadratic reconstructions, {flips} exterior logit differences")


def translations():
    rng = Random(446)
    letters = list(product((0, 1), repeat=2))
    edges = [((0, 0, 0, 0), 3), ((0, -1, -1, 1), 2), ((0, -1, 0, 1), 1)]
    moves = cycles = clipped = 0
    for _ in range(200):
        aa, bb, ab, u, v, w = [2*rng.randint(-8, 8) for _ in range(6)]

        def D(t, x):
            return u*t[0]*x[0]+v*t[1]*x[1]+w*(t[0]*x[1]+t[1]*x[0])

        def odds(t):
            return aa*t[0]+bb*t[1]+ab*prod(t)

        def weight(g, x):
            d = tuple(sum(j*t[i] for j, t in zip(g, letters)) for i in range(2))
            b = [odds(t)+D(t, x)-D(t, t)//2 for t in letters]
            assert b[3]-b[2]-b[1]+b[0] == ab-w
            exponent = odds(x)-sum(j*z for j, z in zip(g, b))+D(d, d)//2
            cutoff = max(abs(z-D(t, d)) for z, t in zip(b, letters))
            return exponent, cutoff

        for g, h in edges:
            dest = tuple(j+int(i == h) for i, j in enumerate(g))
            a = weight(g, letters[0])
            assert a == weight(dest, letters[h])
            clipped += a[1] > 25
            moves += 1
        for x in letters:
            z, radius = weight(edges[0][0], x)
            assert weight(edges[1][0], x) == (z-ab+w, radius)
            cycles += 1
    assert 0 < clipped < moves
    print(f"{moves} transports with {clipped} outside cutoff, {cycles} cycles")


def signed_trace():
    # S = W W^T. Two rows per pair. Allow a huge first pair, then trim.
    # For each sign word split S adaptively along any of eight directions.
    W = [(10**10, -1), (10**10, 1)] + [
        u for i in range(9) for u in ((1, (i % 3)-1), (1, (i % 2)))]
    # W^T C W stored as (a,b,d) with b the off-diagonal entry.
    blocks = [(2*a*c, a*d+b*c, 2*b*d) for (a, b), (c, d)
              in zip(W[2::2], W[3::2])]

    def size2(a, b, d):
        return a*a+2*b*b+d*d

    tot = count = 0
    for s in product((-1, 1), repeat=len(blocks)):
        a, b, d = [sum(z*x[j] for x, z in zip(blocks, s)) for j in range(3)]
        tot += size2(a, b, d)
        trace2 = size2(a, b, d)+2*abs(a*d-b*b)
        # First component is the rank-one part for this direction,
        # second component its orthogonal complement.
        for x, y in [(1, j) for j in range(-3, 4)]+[(0, 1)]:
            num = a*x*x+2*b*x*y+d*y*y
            den = x*x+y*y
            assert max(num**2, ((a+d)*den-num)**2) <= trace2*den**2
            count += 1
    assert tot == 2**len(blocks)*sum(size2(*x) for x in blocks)
    assert sum(x[0] for x in blocks) == 2*len(blocks)  # aligned signs can cost linearly
    print(f"{count} adaptive trace tests, exact fair-sign second moment")


def balanced():
    # Negative unit coefficient penalty log score -(count-k)^2, 2k bits.
    # Raw pair coefficient -2. One high eigenvalue -2(2k-1).
    for k in (2, 8, 32, 128, 512):
        def mass(shift):
            return sum(comb(2*k-2, j) << (k*k-(j+shift-k)**2)
                       for j in range(2*k-1))
        # Common denominator 2^(k^2) cancels. Logarithms in base two.
        center, off = mass(0), mass(1)
        assert (k-1)*off <= k*center <= k*off
        # D(true || uniform) is at most log(2k+1) by the central slice mass.
        assert comb(2*k, k)*(2*k+1) >= 2**(2*k)
        assert -2+Fraction(2*(2*k-1), 2*k) == -Fraction(1, k)
    print("5 negative count penalties, including 1024 bits")


if __name__ == "__main__":
    replicas()
    translations()
    signed_trace()
    balanced()
