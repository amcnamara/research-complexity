"""Matching, independent name, and context checks for edge.md."""
from itertools import combinations, product
from math import comb


def route(r, i, j):
    # The endpoint types are literal indices and constant zero/one.
    for a, b, z in ((-1,-1,2), (i,-1,-r), (j,-1,-r),
                    (i,j,r*r), (i,j,-r)):
        yield (a,b,z)
        yield (a,-2,-z)
        yield (-2,b,-z)
        yield (-2,-2,z)


def forward():
    r = 4
    edges = list(combinations(range(3*r), 2))
    h = 20*len(edges)
    R = 4*h
    # Distinct physical endpoints per term, even at repeated types.
    physical = []
    for old, (i,j) in enumerate(edges):
        for a,b,z in route(r,i,j):
            physical.append((old,a,b,z))
    assert len(physical) == h and sum(z for _,_,_,z in physical) == 0
    tests = 0
    for x in product((0,1), repeat=3*r):
        bits = x+(0,1)
        values = [0]*len(edges)
        for old,a,b,z in physical:
            s,t = bits[a],bits[b]
            values[old] += z*(2-R*(s+t)+R*(R-1)*s*t)
        assert all(vals == R*(R-1)*(2-r*(x[i]+x[j])+r*(r-1)*x[i]*x[j])
                   for (i,j),vals in zip(edges,values))
        J = sum(x[:r])
        mass = sum(z for (i,j),z in zip(edges,values) if j < r)
        assert mass == R*(R-1)*r*(r-1)*(J-1)*(J-2)//2
        tests += 1
    return tests


def independent():
    # Vary two copies of a field independently including the reversed one.
    counts = 0
    for T in (2,4,8,16):
        for v in range(T+1):
            for q1,q2 in product(range(T), repeat=2):
                low = 1
                scale = 4
                pos = low+scale*(v+q1)
                neg = scale*q1
                assert pos-neg == low+scale*v
                top = 1 << 25
                x, y = top + (scale*q2 << 3), (low+scale*(v+q2)) << 3
                assert x-y == top - 8*(pos-neg)
                counts += 1
    return counts


def contextual():
    # Two edges. The intercept for one edge depends on every orientation
    # at the other edge. Count failures after fixing that entire exterior.
    signs = list(product((-1, 1), repeat=8))
    n = 0
    for exterior in signs:
        for context in range(7):
            levels = [3*a+exterior[(j+context)%8]+context*(j%3)
                      for j,a in enumerate(exterior)]
            def bad(bits):
                for i in range(0,8,2):
                    u, v = (i,i+1) if levels[i] >= levels[i+1] else (i+1,i)
                    if bits[u] == 1 and bits[v] == -1:
                        return False
                return True
            assert sum(map(bad, signs)) == 3**4
            n += 1
    return n


def budgets():
    for m in (4, 8, 16, 32, 256, 4096):
        h = 20*comb(3*m,2)
        R = 4*h
        d = comb(3*R,2)
        W = d*d*(3*R)*(d-1)
        g = comb(4*m-1,2)
        b = (1000*(m+1)**2).bit_length()
        t = (4*(g+4)*100*m-1).bit_length()+b
        j = 2*(t-b)
        width = t+1+(2*m+2).bit_length()
        positions = (W//4)//width
        log_context = (8*h*j).bit_length()+m+h*(t-b)
        repeats = 8*log_context
        rounds = 8*j*repeats
        possible = positions//(2*rounds*h)
        assert possible > 0 and possible*h*rounds < positions
        assert 2*(W//4)+R**3+3*R+1 < W
        assert 2*m.bit_length()+W//4 < 2*(W//4)+R**3
    return 6


if __name__ == "__main__":
    print("Forward row checks", forward())
    print("Independent names", independent())
    print("Exterior contexts", contextual())
    print("Budgets", budgets())
