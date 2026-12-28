"""Check (23)-(25) by conditioning a two-hint law at each actual record."""
from fractions import Fraction as F
from itertools import product
from collections import Counter


def prob(x, p):
    return p if x else 1-p


def test(a, b, c, d, h, k, e, delta):
    pair = {(0,0):1-e-delta/2, (0,1):delta/2, (1,0):delta/2, (1,1):e-delta/2}
    assert all(t >= 0 for t in pair.values()) and sum(pair.values()) == 1
    assert sum(pair[i,1] for i in range(2)) == sum(pair[1,i] for i in range(2)) == e
    flip = delta/(2*(1-e))
    # First votes give lesser probability 1/4. The selected list depends
    # on both observed hints and the first vote on the first group.
    place = h ^ k ^ int(a > F(1,2))
    actual = Counter()
    for i,j,l,r,y in product((0,1),repeat=5):
        if r != k:
            continue  # the revealed companion truth implies a correct companion hint
        pr = prob(i,a)*prob(j,b)*prob(l,c)*prob(r,d)
        pr *= pair[h^i^j^l,k^r] * prob(y^(i,j)[place], F(1,4))
        actual[l,i^j^l,y,i] += pr
    risk = sum(min(actual[l,total,y,0],actual[l,total,y,1])
               for l,total,y in product((0,1),repeat=3))

    # Product law with one hint likelihood removed. Keep the actual placement.
    w = prob(h,c)
    t = (1-flip)*w+flip*(1-w)
    odd = (1-(1-2*a)*(1-2*b)*(1-2*c))/2
    z = (1-flip)*prob(h,odd)+flip*prob(1-h,odd)
    factor = prob(k,d)*(1-e)
    weighted = base = 0
    for y in range(2):
        mass = []
        for j,p in enumerate((a,b)):
            row = [prob(i,p) for i in range(2)]
            if j == place:
                row = [v*prob(i^y,F(1,4)) for i,v in enumerate(row)]
            mass.append(row)
        (i0,i1),(j0,j1) = mass
        b0,b1 = min(i0*j0,i1*j1),min(i0*j1,i1*j0)
        # Match each revealed outside sign and exact parity separately.
        for l,total in product((0,1),repeat=2):
            likelihood = factor*prob(l,c)*prob(h^total,flip)
            direct = min(actual[l,total,y,0],actual[l,total,y,1])
            assert direct == likelihood*(b0,b1)[l^total]
        weighted += t*b0+(1-t)*b1
        base += b0+b1
    assert sum(actual.values()) == factor*z > 0
    assert risk == factor*weighted
    assert weighted/z >= max(min(w,1-w),flip)*base
    assert flip >= delta/2


if __name__ == "__main__":
    count = 0
    for e in (F(1,4),F(1,16)):
        for delta in (F(0),e,2*e*(1-e),2*e):
            for params in product((F(1,4),F(3,4)),repeat=4):
                for h,k in product((0,1),repeat=2):
                    test(*params,h,k,e,delta)
                    count += 1
    assert count == 512
    print(count,"conditional two-hint records and selected second lists,",8*count,"cells")
