"""Small exact checks of the perfect matching face and the neutral chain."""

from itertools import combinations, permutations

from penalty import matchings
from switches import rank


def block():
    edges = [(i, j) for i in range(3) for j in range(3)]
    vertices = [[int(p[i] == j) for i, j in edges] for p in permutations(range(3))]
    assert rank(vertices) == 5
    facets = set()
    for c in range(9):
        face = tuple(i for i, v in enumerate(vertices) if not v[c])
        facets.add(face)
        assert rank([vertices[i] for i in face]) == 4
    assert len(facets) == 9


def check(n, length):
    v = tuple(range(n))
    edges = list(combinations(v, 2))
    fixed = edges[0]
    cols = list(matchings(v))
    slopes = []
    for m in cols:
        # Translate the score favoring m along the all-ones direction.
        def score(sign, a):
            return sum(2*n*(e in m) + offset[sign] for e in a)
        # x(preference + t*1) = n/2 - n*indicator - n*t/2.
        # Scale by 2n so all prices and x values are integral.
        offset = {sgn: 2*n*(1-2*int(fixed in m))-4*sgn for sgn in (-1, 1)}
        for sign in (-1, 1):
            assert all(score(sign, a) < score(sign, m) for a in cols if a != m)
            x = score(sign, m)-n*(2*n*(fixed in m)+offset[sign])
            assert x == 2*n*sign
            rs = [max(x, 0)]
            for _ in range(1, length):
                z = x+rs[-1]
                assert z*sign > 0
                rs.append(max(z, 0))
            assert sum(rs[1:]) == sum(range(2, length+1))*rs[0]
        slopes.append([int(e in m)-n*int(e == fixed) for e in edges])
    assert rank(slopes) >= len(edges)-n
    # Backward recurrence at the positive source.
    lam = 0
    for j in reversed(range(2, length+1)):
        lam = -1+lam
        assert lam == -(length-j+1)
    return len(cols)


if __name__ == "__main__":
    block()
    print("K3,3 checked, chain length 20, matching counts", [check(n, 20) for n in (4, 6, 8)])
