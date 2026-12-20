"""Direct lower-rounded recursion and seam reconstruction with exact integers."""
from collections import defaultdict
from functools import cache
from itertools import product
from math import isqrt

UNIT = 2**128


def parity(*sizes):
    n = sum(sizes)
    checks, start = [], 0
    for b in sizes:
        checks.append(((1 << b)-1) << start)
        start += b
    cube = range(1 << n)
    legal = [x for x in cube if all((x & a).bit_count() % 2 == 0 for a in checks)]

    @cache
    def lower(k, A):
        masks = [s for s in legal if s & A == s]
        if k == 0:
            return len(masks)*UNIT
        return isqrt(sum(lower(k-1, s)*lower(k-1, A ^ s) for s in masks))

    def score(x):
        spins = [1-2*((x >> i) & 1) for i in range(n)]
        return sum((-1)**(i+2*j)*spins[i]*spins[j] for i in range(n)
                   for j in range(i))+sum(spins)

    tested = 0
    for k in range(1, 5):
        d = 2**k
        for mode in (0, 1, 2):
            e = [score(x)-mode*45*(x^1).bit_count() if mode else 0 for x in cube]
            low = min(e)
            w = [1 << (s-low) for s in e]
            # q is proportional to w^d, hence log q is quadratic.
            lhs = sum(w[x]**(d-1) for x in legal)**d
            rhs = sum(v**d for v in w)**(d-1)
            assert lhs*UNIT <= lower(k, (1 << n)-1)*rhs
            tested += 1
    if sizes == (10,):
        assert len(legal)**2 == 256 * len(cube) > 252 * len(cube)
    return tested


def seams():
    # Four incidence bits in order left, right, up, down. 1 means incoming.
    letters = [x for x in product(range(2), repeat=4) if sum(x) == 2]
    by_boundary = defaultdict(list)
    for sq in product(letters, repeat=4):
        if any(sq[i][1] == sq[i+1][0] for i in (0, 2)):
            continue
        if any(sq[i][3] == sq[i+2][2] for i in (0, 1)):
            continue
        by_boundary[tuple((x[i%2], x[2+i//2]) for i, x in enumerate(sq))].append(sq)

    glued = set()
    for group in by_boundary.values():
        for quad in product(group, repeat=4):
            tile = {}
            for j, sq in enumerate(quad):
                h, v = j%2, j//2
                for i, x in enumerate(sq):
                    tile[3*h+(1-2*h)*(i%2), 3*v+(1-2*v)*(i//2)] = tuple(
                        x[d ^ (h if d < 2 else v)] ^ h ^ v for d in range(4))
            for (u, v), x in tile.items():
                assert x[1] != tile[(u+1)%4, v][0]
                assert x[3] != tile[u, (v+1)%4][2]
            glued.add(tuple(sorted(tile.items())))
    assert len(glued) == sum(len(g)**4 for g in by_boundary.values())
    return len(glued)


if __name__ == "__main__":
    print(parity(10)+parity(3, 4)+parity(3, 3, 3), "dyadic checks,", seams(), "periodic seams")
