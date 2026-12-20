"""Even completion marks and exact product list deficits, standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod, isqrt

legal = [0, 3, 5, 6]
cube = list(product(range(8), repeat=2))
words = list(product(legal, repeat=2))


def amp(x, y, t):
    # Concentrate on the illegal pattern (1,1), with a dense coupling.
    z = (8*x+y) ^ 9
    a = [(z >> i) & 1 for i in range(6)]
    return 2**(6*t - t*sum(a)+sum(a[i]*a[j] for i in range(3) for j in range(3,6)))


def test_mark():
    rows = [[1, 4, 9, 16], [25, 25, 1, 16], [1, 1, 1, 1], [0, 0, 4, 9]]
    count = 0
    for t in (1, 5, 40):
        a = {u: amp(*u, t) for u in cube}
        norm = sum(x*x for x in a.values())
        if t == 40:
            assert sum(a[u]**2 for u in words)*2**100 < norm
        for left, right in product(rows, repeat=2):
            aff = sum(a[x,y]*isqrt(left[x//2]*right[y//2]) for x,y in words)
            assert aff**2 <= norm*(sum(left)-min(left))*(sum(right)-min(right))
            if min(left) == 0:
                continue
            g = [F(min(left), left[x//2]) for x in range(8)]
            assert prod(g[x] for x in legal) == prod(g[x^1] for x in legal)
            blank = sum(a[u]**2*g[u[0]] for u in cube)
            pinned = sum(a[x,y]**2*(1-g[x]) for x,y in cube if x in legal)
            assert blank+pinned <= norm
            if min(left) != max(left):
                assert blank+pinned < norm
            # Check the common-weight splitting at every legal word.
            for x,y in words:
                base = a[x,y]*isqrt(left[x//2]*right[y//2])
                assert base*g[x]+base*(1-g[x]) == base
                assert left[x//2]*g[x] == min(left)
                count += 1
    return count


def test_list():
    count = 0
    for d in [2, 3, 17, 2**24]:
        # Omit one of two light letters with probabilities 1/d and 1-1/d.
        w = [F(1,2), F(1,3), F(1,6), F(1,6)]
        inc = [F(1), F(1), F(1)-F(1,d), F(1,d)]
        for L in [1, 2, 5, 64]:
            # Use a product of this row with a degenerate legal row.
            for j in range(4):
                s, p = inc[j], w[j]*inc[j]
                deficit = sum(comb(L,h)*s**h*(1-s)**(L-h)*max(F(0), p-w[j]*h/L)
                              for h in range(L+1))
                assert 4*L*deficit**2 <= p*(w[j]-p)
                if s == 1:
                    assert deficit == 0
                count += 1
    return count


print("positive-left mark splits:", test_mark())
print("exact binomial bounds:", test_list())
