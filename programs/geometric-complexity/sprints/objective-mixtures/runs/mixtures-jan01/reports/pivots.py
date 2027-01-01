"""Exact local checks for the pivot argument on fixed-winner mixtures."""
from itertools import combinations, product
from fractions import Fraction


def loss(hits):
    return (hits - 1) * (hits - 2) // 2


def check_masks(u, length):
    ties = contrasts = 0
    for entries in product((0, 1), repeat=u * u):
        for i in range(u):
            col = entries[i::u]
            for z in (0, 1):
                anchors = [1 - s * z for s in col]
                for ys in product((0, 1), repeat=length):
                    for a, j in product(range(u), range(length)):
                        hits = anchors[a] + col[a] * z + ys[j]
                        assert hits == 1 + ys[j] and loss(hits) == 0
                        ties += 1
            # All incidences of anchors, item, measured Y, pin and spare.
            for mask in product((0, 1), repeat=u + 4):
                x, y, pin, spare = mask[u:]
                def f(z, w):
                    hits = pin + x*z + y*w + spare*(1-z)
                    hits += sum(mask[a] * (1-col[a]*z) for a in range(u))
                    return loss(hits)
                expected = y * (x - spare - sum(s * t for s,t in zip(col, mask)))
                assert f(1,1) - f(1,0) - f(0,1) + f(0,0) == expected
                contrasts += 1
    return ties, contrasts


def check_rows():
    # Coordinate subspaces missing at most one entry in 3 by 4.
    counts = 0
    for missing in combinations(tuple(product(range(3), range(4))), 1):
        for delta in product((-1, 0, 1), repeat=3):
            if not any(delta):
                continue
            columns = {j for i, j in product(range(3), range(4))
                       if delta[i] and (i,j) not in missing}
            assert len(columns) > 2
            counts += 1
    # Two pivots and two signed coordinates with rational restrictions.
    ratios = [(1, 0), (0, 1), (Fraction(2,3), -3), (-1, Fraction(4,5))]
    cancellations = 0
    for x in product((-1,0,1), repeat=4):
        corr = [t - a*x[0] - b*x[1] for t, (a,b) in zip(x, ratios)]
        for p,q in product(range(-2,3), repeat=2):
            coeff = [-p*ratios[2][j]-q*ratios[3][j] for j in (0,1)] + [p,q]
            assert sum(a*b for a,b in zip(coeff,x)) == sum(a*b for a,b in zip(coeff,corr))
            cancellations += 1
    return counts, cancellations


if __name__ == "__main__":
    print("ties and rectangles", check_masks(2,4), check_masks(3,1))
    print("column distinctions and cancellations", check_rows())
