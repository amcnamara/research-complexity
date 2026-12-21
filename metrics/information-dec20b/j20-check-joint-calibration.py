"""Integer checks of a confluent matrix and the block minimizer argument."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd


def rank(rows):
    pivots = {}
    for r in rows:
        row = r[:]
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in pivots:
                pivots[j] = row
                break
            a = pivots[j]
            row = [a[j]*x-row[j]*y for x,y in zip(row,a)]
            d = gcd(*row)
            if not d:
                break
            row = [x//d for x in row]
    return len(pivots)


def ranks(e, h, gap):
    # Evaluate at X rescaled by 2^81. Remainders scale by row and column units.
    poly = [1]
    for i in range(e):
        x = 2**80+i*gap
        poly = [a-b*x for a,b in zip([0]+poly,poly+[0])]
    highest, full = [], []
    coeff = [1]+[0]*(e-1)
    order = e*h+h
    for k in range(1, h+e*h*h):
        if k >= h:
            highest.append([a*comb(k,j) for a in coeff for j in range(h)])
            # Homogeneous monomial representation [b/k] -> (b/k)^order.
            # Clear k^order from the denominator in this row.
            steps = [sum((-1)**b*comb(k,b)*comb(b,j)*b**order
                         for b in range(1,k+1)) for j in range(h)]
            full.append([a*s for a in coeff for s in steps])
        coeff = [b-coeff[-1]*p for b,p in zip([0]+coeff[:-1],poly)]
    lead, all_terms = rank(highest), rank(full)
    if not gap:
        assert lead == e+h-1 < e*h
    assert all_terms == e*h
    return lead, all_terms


def tie_test(h,d,weights):
    # In the real logarithmic valuation minimize -log(weight*(k-l)/k).
    last, singleton = 0, False
    for start in range(h, h+h*d, d):
        indices = set()
        for k in range(start, start+d):
            values = [w*(k-l) for l,w in enumerate(weights)]
            winners = {l for l,v in enumerate(values) if v == max(values)}
            assert last <= min(winners)
            last = max(winners)
            indices |= winners
        singleton |= len(indices) == 1
    assert singleton


if __name__ == "__main__":
    tests = 0
    for e,h in product((2,4),repeat=2):
        print(e, h, "exact and near collision ranks", ranks(e,h,0), ranks(e,h,1))
        d = e*h
        for weights in product((1,2,3,4),repeat=h):
            tie_test(h,d,weights)
            tests += 1
        for row in range(h,h+h*d):
            tie_test(h,d,[F(row,row-l) for l in range(h)])
            tests += 1
    print("block tests", tests)
