"""Exact arithmetic on matched centers, trace sections and inserted columns."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def centers():
    # Two-point rounding of r/3 retains every singleton.
    for r in range(300, 1001):
        p = F(r, 3)
        q = int(p)
        frac = p-q
        expect = lambda fn: (1-frac)*fn(q) + frac*fn(q+1)
        assert expect(lambda i: i) == expect(lambda i: r-2*i) == p
        moments = [expect(lambda i: F(i*(i-1), r*(r-1))),
                   expect(lambda i: F((r-2*i)*(r-2*i-1), r*(r-1))),
                   expect(lambda i: F(i*(r-2*i), r*r)), F(1, 3)]
        assert min(moments) > F(21, 200)
        assert max(moments) == F(1, 3)
        assert sum(a*b for a, b in zip(moments,
            [4*comb(r, 2), comb(r, 2), 2*r*r, r])) == comb(r, 2)
    return 701


def rays(r=6):
    # Small instance uses a balanced center only for trace projection.
    # The macroscopically large insertion is tested separately above.
    edges = tuple(combinations(range(3*r), 2))
    def law(masks):
        return {e: F(sum(i in a and j in a for a in masks), len(masks))
                for e in edges for i, j in [e]}

    def project(w):
        y = [[F(0)]*(3*r) for _ in range(3*r)]
        for (i, j), value in w.items():
            y[i][j] = y[j][i] = value
            y[i][i] += value/(r-1)
            y[j][j] += value/(r-1)
        assert all(y[i][i] == F(1, 3) for i in range(3*r))
        return [[y[2*i][2*j]+y[2*i+1][2*j+1]-y[2*i][2*j+1]-y[2*i+1][2*j]
                 for j in range(r)] for i in range(r)]

    spare = tuple(range(2*r, 3*r))
    centers = [set(c) | {2*i+u for i in b for u in (0, 1)}
               for b in combinations(range(r), r//3)
               for c in combinations(spare, r//3)]
    z = law(centers)
    assert all(x == 0 for row in project(z) for x in row)
    subsets = list(product((0, 1), repeat=r-1))
    t = F(1, 1000)
    seen = set()
    for I in subsets:
        s = (1,) + tuple(2*i-1 for i in I)
        y = law([set(spare)] + [
            {2*i+(v == h) for i, v in enumerate(s)} for h in (1, -1)])
        h = project({e: (1-t)*z[e]+t*y[e] for e in edges})
        trace = sum(h[i][i] for i in range(r))
        assert trace == 2*t*r/3
        normalized = tuple(r*h[i][j]/trace for i in range(r) for j in range(r))
        assert normalized == tuple(a*b for a in s for b in s)
        seen.add(normalized)
        for J in subsets:
            v = (1-F(sum(J), 2),) + tuple(-F(j, 2) for j in J)
            val = sum(a*b*c for a, row in zip(v, h) for b, c in zip(v, row))
            assert val == F(2, 3)*t*(1-sum(i*j for i, j in zip(I, J)))**2
    assert len(seen) == len(subsets)
    return len(centers), len(seen), len(subsets)**2


def insertion():
    # Inherited or new vertex wins, ties and negative affine generators.
    count = ties = 0
    for n in range(250):
        p = comb(n, 2)
        base = 1-F(17, 50)*n+F(1, 10)*p
        assert base >= F(1+n*n, 100)
        coeff = (base, n, p)
        L = 2*sum(coeff)
        for y, s, h0 in product([F(1, 12), F(1, 10), F(1, 9), F(1, 7)],
                                [F(1, 3), F(17, 50), F(7, 20)], (0, F(1, 150), 1)):
            g = (1, F(17, 50)-s, y-F(1, 10))
            m = 1-s*n+y*p
            h = L*h0
            phi = -L*min(g)
            total = max(0, h+phi)
            delta = total-h-phi
            assert delta >= 0 and all(phi+L*x >= 0 for x in g)
            ties += h+phi == 0
            w = sum(a/L*(delta+h+(phi+L*x)) for a, x in zip(coeff, g))
            assert w+(1-sum(coeff)/L)*total == m+total
            count += 1
    return count, ties


if __name__ == "__main__":
    print("center sizes", centers())
    print("center masks, trace rays, square tests", *rays())
    print("column identities, tied cases", *insertion())
