"""13-letter controls with integer chronological products and rational endpoint tests."""
from fractions import Fraction as F
from itertools import product
from math import prod

# Every actual letter is this integer matrix divided by 1024.
maps = {"rest": ((156,0,352),(0,0,0),(478,0,180))}
for z, s in [("+",1),("-", -1)]:
    maps["I"+z] = ((16,0,0),(0,16*s,0),(0,0,16))
    maps["D"+z] = ((128,0,0),(0,16*s,0),(0,0,2))
    maps["B"+z] = ((2,0,0),(0,16*s,0),(0,0,128))
    maps["T"+z] = ((16,0,64),(0,20*s,0),(1,0,4))
    maps["R"+z] = ((8,0,8),(8*s,0,8*s),(8,0,8))
    maps["P"+z] = ((8,16*s,8),(0,0,0),(8,16*s,8))
start = (1,0,1)  # twice the initial matrix


def run(word, v=start):
    for a in word:
        v = tuple(sum(i*j for i,j in zip(row,v)) for row in maps[a])
    return v


def trace(word):
    x,_,z = run(word)
    return x+z


def stationary():
    assert len(maps) == 13
    for i,k in product(range(3), repeat=2):
        assert sum(M[i][k] for M in maps.values()) == 512*(i!=1)*(k!=1)
    for w in product(maps,repeat=3):
        x,y,z = run(w)
        assert min(x,z,x*z-y*y) >= 0
        assert sum(trace((a,)+w) for a in maps) == 1024*trace(w)
        assert sum(trace(w+(a,)) for a in maps) == 1024*trace(w)
    for a,b in product(maps,repeat=2):
        assert sum(trace((a,c,b)) for c in maps) == 512*trace((a,))*trace((b,))
    assert trace(("R+","P-")) == trace(("R-","P+")) == 0
    assert trace(("R+","P+")) == trace(("R-","P-")) > 0
    print("2197 triple states and both consistency checks, 169 one-site gaps")


def window(m,i,j,l,k):
    w = (["R+"] + ["D+"]*l + ["I+"]*(m-l) +
         ["B+"]*i + ["T+"] + ["D+"]*j + ["I+"]*(2*m-i-j) +
         ["B+"]*k + ["I+"]*(m-k) + ["P-"])
    assert len(w) == 4*m+3
    value = F(trace(w),16**len(w))  # twice the coefficient after removing common scaling
    u, v = F(8)**(l-i), F(8)**(k-j)
    assert value == (u/4+1/u)*(4/v+v/4)-F(5,2) >= F(5,8)
    return value


def interpolate(c):
    # Weight the Lagrange basis since t times an endpoint is quadratic.
    nodes = [1,8,64]
    a = [F(u,c)*prod(F(c-v,u-v) for v in nodes if v!=u) for u in nodes]
    assert sum(a) == 1 and sum(map(abs,a)) < 4 and a[-1] < 0
    assert sum(u*x for u,x in zip(nodes,a)) == c
    assert sum(x/u for u,x in zip(nodes,a)) == F(1,c)
    return a


def endpoint():
    m = 6
    a, b = interpolate(2), interpolate(4)
    for i,j in product(range(m),repeat=2):
        table = {(l,k):window(m,i,j,l,k) for l,k in product(range(m+1),repeat=2)}
        if i == m-1 or j == m-1:
            continue
        assert sum(x*y*table[i+l,j+k] for l,x in enumerate(a)
                   for k,y in enumerate(b)) == F(-1,2)
        # Singular complex endpoint example: both off-diagonals transformed
        # by the same phase i. The identity middle map preserves positivity.
        def good(l,k):
            t = F(8)**(i+l-j-k)
            return t+1/t-2
        t = F(8)**(i-j)/2
        assert sum(x*y*good(l,k) for l,x in enumerate(a)
                   for k,y in enumerate(b)) == t+1/t-2 >= 0
    # A single nonzero endpoint in the last slot defeats this *fixed* rule.
    assert sum(x*y for x,y in zip(a,[0,0,1])) < 0
    print("1764 chronological windows and 25 paired signed combinations")
    print("fixed interpolation fails on (0,0,one projector), weight", a[-1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    stationary()
    endpoint()
