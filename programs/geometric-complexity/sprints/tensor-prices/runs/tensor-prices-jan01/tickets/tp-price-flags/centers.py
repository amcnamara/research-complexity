"""Finite arithmetic controls for centers.md. Only preassigned arrays and laws."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt, prod

counts = Counter()


def grid():
    # A triangle with a single perturbed pair. The adverse sign can be tiny
    # even when the normalized singleton estimates approach a pure mask.
    r, k = 3, 9
    mask = (0, 1, 2)
    for u in (1, 11, 2**60 - 1):
        for extra in (0, 1):
            mass = Q(3*u + extra, 3)
            delta = Q(1, 4*r*(r-1)*comb(k, 2)*(u+1))
            hits = []
            for x in product((0, 1), repeat=k):
                j = sum(x[i] for i in mask)
                pairs = u*sum(x[i]*x[h] for i, h in combinations(mask, 2))
                pairs += extra*x[0]*x[3]
                value = 1 - (Q(2*u*j + extra*(x[0]+x[3]), 2) - pairs)/mass
                assert (r*(r-1)*mass*value).denominator == 1
                assert value >= 0 or value <= -delta
                if not extra:
                    assert value == (2*j-3)**2*Q(1, 8)-Q(1, 8)
                if x == (1,)+(0,)*8:
                    assert value == -extra/(6*mass)
                if value < 0:
                    hits.append((1, *x))
                counts["grid signs"] += 1
            if extra:
                assert hits
            else:
                assert not hits
    return hits


def det(a):
    # All leading principal minors must be positive in these samples.
    m = [list(map(Q, row)) for row in a]
    val = Q(1)
    for i, row in enumerate(m):
        assert row[i] > 0
        val *= row[i]
        for other in m[i+1:]:
            f = other[i]/row[i]
            for j in range(i, len(m)):
                other[j] -= f*row[j]
    return val


def verify_matrices(hits):
    # Test determinant bounds on fixed distributions. No SDP or search.
    l = len(hits[0])
    I = range(l)
    alpha, beta, mesh = Q(1, 100*l), Q(1, 2*l), 2**(400*l*l).bit_length()
    assert Q(1, mesh) <= alpha/(4*l)

    def matrix(f):
        return [[f(i, j) for j in I] for i in I]

    def adjust(law):
        m = matrix(lambda i, j: sum(w*v[i]*v[j] for w, v in law))
        assert sum(w for w, _ in law) == 1
        d = matrix(lambda i, j: Q(round(mesh*m[i][j]), mesh) + 2*alpha*(i == j))
        det(matrix(lambda i, j: d[i][j]-m[i][j]-alpha*(i == j)))
        det(matrix(lambda i, j: m[i][j]+3*alpha*(i == j)-d[i][j]))
        counts["ridge brackets"] += 1
        return d

    first = adjust([(Q(1), hits[0])])
    uniform = adjust([(Q(1, len(hits)), v) for v in hits])
    light = adjust([(Q(1, 3), hits[0]), (Q(2, 3), hits[-1])])
    for c, d in ((first, light), (first, uniform), (light, uniform)):
        # Extract Tr(C^{-1}D) as the linear coefficient by multilinearity.
        prev = det(c)
        # Principal pivoting is not guaranteed for the mixed column
        # determinants. Instead interpolate at positive definite matrices.
        samples = [det(matrix(lambda i, j: c[i][j]+a*d[i][j])) for a in range(1, l+1)]
        trace = sum(((-1)**(a-1))*comb(l, a)*(samples[a-1]/prev-1)/a
                    for a in range(1, l+1))
        assert trace > 8*l-1
        update = matrix(lambda i, j: (1-beta)*c[i][j] + beta*d[i][j])
        bound = (1-beta)**(l-1)*(1-beta+beta*trace)
        assert det(update)/prev >= bound > 2
        counts["determinant updates"] += 1
    for v in hits:
        # Matrix determinant lemma and the actual retained quadratic form.
        score = det(matrix(lambda i, j: uniform[i][j]+v[i]*v[j]))/det(uniform)-1
        assert 0 < score < 8*l-1
        assert det(matrix(lambda i, j: 8*l*uniform[i][j]-v[i]*v[j])) > 0
        counts["surviving violations"] += 1
    # Sharp endpoints for the one-unit score accuracy.
    for score in (-1, 8*l-1):
        actual = score+1
        assert 0 <= actual <= 8*l
        assert score >= -1
        counts["threshold ties"] += 1


def characters():
    # A linear combination of low-degree characters, its tensor evaluation
    # against mask directions, and the exact uniform norm of the test vector.
    for k in (6, 9):
        l, r = k+1, k//3
        basis = [s for s in range(1 << k) if s.bit_count() <= 2]
        for direction in (2**r-1, sum(1 << (3*i) for i in range(r))):
            a = [Q(-3, 2)] + [(direction >> i) & 1 for i in range(k)]
            assert sum(i*i for i in a) <= 2*l
            coeff = [(s % 5)-2 for s in basis]
            norm = sum(c*c for c in coeff)
            sampled = 0
            for x in range(1 << k):
                f = sum(c*(-1)**((s & x).bit_count()) for c, s in zip(coeff, basis))
                sampled += f*f
                v = [1]+[(x >> i) & 1 for i in range(k)]
                u = (x & direction).bit_count()-Q(3, 2)
                assert sum(ai*vi for ai, vi in zip(a, v))*f == u*f
                counts["tensor evaluations"] += 1
            assert sampled == norm*(1 << k)
            counts["Walsh norms"] += 1


def caps():
    # Check the implication on perturbed scalar moments, including actual
    # negative slack at the linear cap. No feasibility claim for these triples.
    for k in (24, 108, 501):
        l = k+1
        s = 3+isqrt(16*l-1)
        m = max(8, isqrt(16*s-1)+1)
        assert m < s
        c = s-Q(3, 2)
        assert c*c >= 8*l
        budget = (m+1)**2*(s+1)**2*s*s*k**(2*m)
        delta = Q(1, 2**(k+3))
        eps = delta/(64*l*(1+budget))
        assert budget*l*eps < delta/64
        for b in (eps, eps/8):
            err = l*b
            p = err/(c+1)**2
            u, v = p*(c+1), p*(c+1)**2
            assert c*c*p-2*c*u+v >= 0 and v <= 8*l*p+2*err
            assert -err <= c*p-u < 0
            counts["perturbed caps"] += 1
        # Bound the interpolation map using every column, including at
        # integer arguments beyond the nominal cap.
        for x in sorted({*range(m+1), s, s+1, k//2, k}):
            coeff = [prod(Q(x-j, i-j) for j in range(m+1) if j != i)
                     for i in range(m+1)]
            assert max(map(abs, coeff)) <= k**m
            assert sum(coeff[i]*i**m for i in range(m+1)) == x**m
            assert sum(coeff) == 1
            assert (sum(map(abs, coeff))*(s+1))**2 <= budget
            counts["interpolations"] += 1


def tails():
    for step in (1, 2, 17, 154):
        delta = Q(1, 2**step)
        T = step+2
        for frac in (Q(1, 10000), Q(1, 3), Q(499, 1000)):
            mass = Q(1)
            for _ in range(T):
                # Almost half the mass can lie just above the charging cutoff.
                ws = (mass*(1-frac), mass*frac)
                quadratic = Q(501, 1000)*ws[1]
                assert quadratic < mass/4
                assert ws[1] < mass/2
                mass = ws[1]
                counts["residual steps"] += 1
            assert mass <= delta/4
            assert -delta/64-mass/8 > -delta/2
            counts["terminal tails"] += 1


if __name__ == "__main__":
    verify_matrices(grid())
    characters()
    caps()
    tails()
    print(dict(sorted(counts.items())))
