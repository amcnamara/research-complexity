"""Exact controls for leaf changes. The first two stages are sufficient."""
from fractions import Fraction
from itertools import combinations, product

def table_checks():
    for n in range(1, 10):
        for off in (0, 1, Fraction(1, n)):
            def entry(i, j):
                return 1 if i == j else off
            energy = sum(min(1, entry(i, j)*entry(j, i))
                         for i, j in product(range(n), repeat=2)) * Fraction(1, n*n)
            if off == 0:
                assert 1/energy == n
            if off == 1:
                assert 1/energy == 1
            if off == Fraction(1, n):
                assert 1/energy >= Fraction(n, 2)
    eps = Fraction(1, 5)
    cycle = [[(1, eps, 1/eps)[(j-i) % 3] for j in range(3)] for i in range(3)]
    assert all(cycle[i][j]*cycle[j][i] == 1 for i, j in product(range(3), repeat=2))
    assert cycle[0][1]*cycle[1][2]*cycle[2][0] == eps**3

def placement():
    # Enumerate signed evaluations by bit type on an exact n=24 layout.
    n = 24
    d, m = 2*(n//6), n//3
    r = d.bit_length()
    assert n//(3*r) == 2
    # A coordinate tuple (singleton or pair) indexes a displayed variable.
    data, payload, bank = range(d), range(d, d+m), d+m
    def word(q, mask, h, j):
        # q has ones on its given set, zero elsewhere.
        x = sum(i in q for i in data if mask >> i & 1)
        u = sum((1 << s) for s in range(r) if bank+h*r+s in q)
        part = x-u
        if j == m:
            return part**2
        return part*(part+1)//2 - part*(payload[j] in q)
    cases = 0
    for mask, h, j, i in product(range(1 << d), range(2), range(m+1), data):
        b = bank+1
        phi = lambda q: word(q, mask, h, j)
        # g = E_b + 2 E_bi.
        main = phi({b}) + 2*(phi({i,b}) - phi({i}) - phi({b}))
        bit = mask >> i & 1
        expect = 1-4*bit if j < m else 4-8*bit
        assert main == (0 if h else expect)
        cases += 1
    print(cases, "single and pair evaluations")

def exhaustive():
    # Smaller test of the two-stage coefficient and witness identities.
    # The formulas for the selected bits do not depend on unused labels.
    d, m = 3, 2
    M, J = 3*d, (3*d+1)**2
    L = 2*J + 1
    C = L*L*sum(L**i for i in range(m))
    G = L
    assert C+4*G > J
    masks = range(1 << d)
    def loss(x, y, c=1, g=0):
        return M*((3*c+4*g)*(x & ~y).bit_count() + (c+4*g)*(y & ~x).bit_count())
    def hit(x, y):
        # B contains one label of the start outside the end.
        B = (x & ~y) & -(x & ~y)
        assert (x & B).bit_count() == 1 and not y & B
        return B
    def F(mask, B):
        a = (mask & B).bit_count()-1
        return a*(a+1)//2-a
    def witness(marks, own, B):
        gaps = [loss(mask, own) + F(mask, B) for mask in marks]
        v = min(gaps)
        assert v == 1 and all(v + (g-v) == g and g >= v for g in gaps)
    def pricing(p, start):
        # Coefficients of g_hi at both stages for the later start price.
        return [(1-4*(p >> i & 1))*C + (4-8*(p >> i & 1))*G for i in range(d)] + [
            1-4*(start >> i & 1) for i in range(d)]
    def column(y, w):
        return [(s >> i & 1) for s in (y, w) for i in range(d)]
    def distance(row, q):
        return M * sum(a*b-min(a, 0) for a, b in zip(row, q, strict=True))
    switches = [(x, y) for x, y in product(masks, repeat=2) if x & ~y]
    cases = dense = 0
    for p, (x, y), (u, v) in product(masks, switches, switches):
        witness({p,x,y}, p, 0)
        witness({p,x,y}, x, 0)
        witness({p,x,y}, y, hit(x, y))
        witness({u,v}, u, 0)
        witness({u,v}, v, hit(u, v))
        e = [1-4*(x >> i & 1) for i in range(d)] + [0]*d
        f = pricing(p, u)
        qf = column(p, v)
        ff, ef = distance(f, qf), distance(e, qf)
        assert ff == loss(u, v) and ef == loss(x, p)
        for w in masks:
            qe = column(y, w)
            ee, fe = distance(e, qe), distance(f, qe)
            assert ee == loss(x, y) and fe == loss(p, y, C, G) + loss(u, w)
            assert (ef == 0) == (x == p)
            assert (fe == 0) == (y == p and w == u)
            if p not in {x,y}:
                assert ef*fe > ee*ff
                dense += 1
            if y == p and w == v:
                assert fe == ff and ef == ee
            cases += 1
    print(cases, "two-switch tables,", dense, "neither earlier endpoint on path")
    # Stress all disjoint families on a seven-position list.
    intervals = list(combinations(range(7), 2))
    lists = 0
    for length in range(7):
        for family in combinations(intervals, length):
            if all(i[1] <= j[0] for i, j in zip(family, family[1:])):
                for p in range(7):
                    assert sum(p in pair for pair in family) <= 2
                lists += 1
    print(lists, "disjoint lists")

if __name__ == "__main__":
    table_checks()
    placement()
    exhaustive()
