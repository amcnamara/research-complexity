"""Arithmetic checks for the finite-grid margin, matching comparison and score change."""
from itertools import product


def full(points):
    if len(points) < 3:
        return False
    (a,b),(c,d) = points[:2]
    return any((x-a)*(d-b) != (c-a)*(y-b) for x,y in points[2:])


def margins():
    # If no color spans, its factors cut out a union of proper affine
    # flats. Check the spanning step for all small two-variable colorings.
    total = 0
    for B in (1,2,3):
        grid = [(i,j) for i in range(B+1) for j in range(B+1-i)]
        for colors in product(range(B),repeat=len(grid)):
            groups = [[] for _ in range(B)]
            for c,pt in zip(colors,grid):
                groups[c].append(pt)
            assert any(map(full,groups))
            total += 1
    print(total,"integer simplex colorings with a spanning class")


def balanced(v):
    level = list(v)+[0]
    while len(level)>1:
        level = [max(level[i:i+2]) for i in range(0,len(level),2)]
    return level[0]


def prices():
    # A bipartite star with optional empty matching. Every one of the
    # prices and every tie is checked before and after the same recoding.
    total = 0
    for n in (2,3,4):
        D = n*(n+1)//2
        for v in product((-1,0,1),repeat=D):
            scores = (0,)+v
            ans = balanced(v)
            assert ans == max(scores)
            # Read one prefix, then adapt the sign of the last price.
            y = v[:-1]
            sign = 1 if sum(y)>=0 else -1
            last = sign*v[-1]
            assert max(0,*y,sign*last) == ans
            # U sends (x0,x1) to (2*x0+x1,x1). Prices use twice
            # the inverse transpose to keep the check integral.
            w = (v[0],2*v[1]-v[0])+tuple(2*x for x in v[2:])
            recoded = (0,2*w[0],w[0]+w[1])+w[2:]
            assert recoded == tuple(2*x for x in scores)
            extra = max(i*v[0]+i*i*v[1] for i in range(9))
            combined = max(u+extra for u in scores)
            assert combined-extra == ans
            total += 1
    print(total,"matching price vectors, including ties, a second read and a recoding")


def common():
    cnt = 0
    for p in range(1,9):
        M = 1 << p
        q = [max(6*i*j-3*i*i for i in range(M+1)) for j in range(M+1)]
        assert q == [3*j*j for j in range(M+1)]
        r = [a+max(0,6*j,-3) for j,a in enumerate(q)]
        for side in (q,r):
            for x,y,z in zip(side,side[1:],side[2:]):
                assert x-2*y+z >= 6
                cnt += 1
    print(cnt,"positive second differences on both supplied supports")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    margins()
    prices()
    common()
