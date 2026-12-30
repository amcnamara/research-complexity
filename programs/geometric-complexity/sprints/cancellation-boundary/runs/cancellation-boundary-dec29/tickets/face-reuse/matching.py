"""Exhaustive one-block checks and product tie counts for the matching controls."""
from itertools import product


def add(a, b):
    return tuple(x+y for x,y in zip(a,b))


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def winners(points, price):
    points = list(points)
    top = max(dot(p,price) for p in points)
    return {p for p in points if dot(p,price) == top}


square = list(product((0,1),repeat=2))
P = [(x,y,x*y) for x,y in square]
Q = [(x,y,x+y-w) for x,y,w in P]


def mirror():
    R = {add(p,q) for p,q in product(P,Q)}
    diamond = {(u+v,1+u-v) for u,v in square}
    for sign in (-1,1):
        a = (-sign,-sign,2*sign)
        pwin,qwin = winners(P,a),winners(Q,a)
        full = {(u+v,1+u-v,u+int(sign == 1)) for u,v in square}
        assert winners(R,a) == full
        assert {w[:2] for w in full} == diamond
        pairs = {}
        for p,q in product(pwin,qwin):
            x,y,w = add(p,q)
            u,v = (x+y-1)/2, (x-y+1)/2
            assert (u,v) in square
            assert (p[0],q[0]) == ((u,v) if sign == 1 else (v,u))
            assert w == u+int(sign == 1)
            pairs[x,y] = (p,q)
        assert len(pairs) == 4
    print("diamond",sorted(diamond),"pairs per sign",len(pairs))
    for r in (1,2,4,8):
        print("blocks",r,"signs",2**r,"tied pairs per sign",4**r,
              "distinct projected tied faces",1)


def reserve():
    # Active block, pinned storage block and a pinned block with a summand.
    T = [(0,0,0),(1,-1,0)]
    old = {(x+t[0],y+t[1]) for x,y in square for t in T}
    assert {x for x,y in old} == {0,1,2}
    count = 0
    for mask in range(1,16):
        a,b,c,d = [int(bool(mask & (1 << j))) for j in range(4)]
        price = (c-a,b-a,d+a-b-c)
        for i,j in ((1,2),(1,1),(2,1)):
            price3 = (-i,-j,0)
            assert winners(P,price3) == {(0,0,0)}
            actual = set(product(winners(P,price),winners(P,(-1,-1,0)),
                                 winners(T,price3)))
            images = set()
            # Binary masses at simplex vertices, and both segment endpoints.
            for A,B,C,D in product((0,1),repeat=4):
                if A+B+C+D != 1 or A*a+B*b+C*c+D*d != 1:
                    continue
                for t in (0,1):
                    if (j-i)*t != max(0,j-i):
                        continue
                    assert any(x == 2*t for x,y in old)
                    images.add(((C+D,B+D,D),(0,0,0),(t,-t,0)))
            assert images == actual
            count += 1
    print("reserve tests",count)


if __name__ == "__main__":
    mirror()
    reserve()
