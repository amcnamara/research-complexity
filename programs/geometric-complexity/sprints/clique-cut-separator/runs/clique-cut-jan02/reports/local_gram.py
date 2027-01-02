"""Exact local checks of the repair, color condition and parity obstruction."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement


def folded(t, mesh, left):
    """Nonnegative factors for squared distance on the signed dyadic grid."""
    scale = F(1, mesh)
    assert -mesh <= t <= mesh
    factors = []
    while mesh:
        a, b = max(t, 0), max(-t, 0)
        factors.extend((4*a*scale*scale, 4*b*scale*scale) if left else (b, a))
        if mesh == 1:
            factors.append(abs(t) if left else 1-abs(t))
            factors.append(1-abs(t) if left else abs(t))
            # The final binary disagreement is still measured in mesh units.
            if left:
                factors[-2] *= scale**2
                factors[-1] *= scale**2
            return factors
        mesh //= 2
        t = abs(t)-mesh


def vector(v, mesh, left, delta):
    factors = []
    energy = 0
    for z in v:
        i = int((z * mesh).__floor__())
        p = z*mesh - i
        j = min(mesh, i+1)
        energy += ((1-p)*i*i + p*j*j) / (mesh*mesh)
        factors.extend(((1-p)*a+p*b) / (2 if left else 1)
                       for a,b in zip(folded(i, mesh, left), folded(j, mesh, left)))
    reserve = (1-delta/4-energy)/2
    factors.extend([reserve, 1] if left else [1, reserve])
    assert min(factors) >= 0
    return factors


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def repair():
    delta = F(1,4)
    points = [(F(i,7), F(j,7)) for i,j in product(range(-7,8),repeat=2)
              if F(i*i+j*j,49) <= 1-delta/2]
    for mesh in [4,8]:
        lhs = [vector(x,mesh,True,delta) for x in points]
        rhs = [vector(y,mesh,False,delta) for y in points]
        for i,j in product(range(len(points)),repeat=2):
            assert dot(lhs[i],rhs[j]) == 1-delta/4-dot(points[i],points[j])
        print("mesh, factors, paid entries",mesh,len(lhs[0]),len(points)**2)


def colors():
    good = bad = 0
    # Rank one. For a tag i the single row/column norms are represented by
    # a_i and b_i. A crossing test costs |a_i b_j|.
    for a,b,c,d in product(range(6),repeat=4):
        if max(a*d,c*b) <= 4:
            good += 1
            assert min(a*b,c*d) <= 4
            bad += int(max(a*b,c*d)>4)
    assert bad
    print("rank one, one internal failure",good,bad)


def walsh():
    # On m=4, all triples from a sublist of parity masks. Include their
    # complements as on the printed input with even multiplicity per variable.
    m = 4
    M = 2**m
    words = range(M*M)

    def sign(i):
        return 1-2*(i.bit_count() % 2)

    def label(x):
        return sign((x//M) & x)

    def character(i, x):
        return sign(i & x)

    tested = 0
    for j in range(M*M):
        assert sum(label(x)*character(j,x) for x in words) == M*label(j)
    for masks in combinations_with_replacement(range(0,M*M,11),3):
        # Complementing the subset of physical digits changes a constant
        # sign only on this even-repetition example.
        features = list(masks)*2
        diffs = {i^j for i in features for j in features}
        assert len(diffs) < M
        weights = [M*label(x)-sum(label(j)*character(j,x) for j in diffs)
                   for x in words]
        assert all(weights[x]*label(x)>0 for x in words)
        assert sum(weights)==0
        assert all(sum(weights[x]*character(j,x) for x in words)==0 for j in diffs)
        tested += 1
    print("Walsh coefficients, positive-weight comparisons", M*M, tested)


if __name__ == "__main__":
    repair()
    colors()
    walsh()
