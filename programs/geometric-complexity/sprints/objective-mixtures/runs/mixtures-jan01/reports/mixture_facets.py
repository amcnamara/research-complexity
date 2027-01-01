"""All checks use the r=2 common-zero layer with six labels."""
from fractions import Fraction as F
from itertools import combinations, product

pairs = list(combinations(range(6), 2))
d = len(pairs)
z0 = (0,)*d
z1 = (1, -1)+(0,)*(d-2)
# P = [0,z1] + [-1,0]^d. Use upper and lower bounds on each
# coordinate, and on the sum of the first two coordinates.
subsets = [(i,) for i in range(d)] + [(0, 1)]
words = []
for s, t, *word in product(range(2), repeat=8):
    losses = []
    for i, j in pairs:
        k = word[i]+word[j]
        losses.append(t*(1-s)+(s-t)*k+k*(k-1)//2)
    words.append(losses)


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def split(u, v, a, b, t):
    left = [x-t*y for x, y in zip(u, a)]
    right = [x-t*y for x, y in zip(v, b)]
    assert min(left+right) >= 0
    assert dot(u, v)-t*t*dot(a, b) == dot(left, v)+t*dot(a, right)


def main():
    # P lift preimages s = (v_i,1-v_i,theta,1-theta)
    # for theta*z1 - v. Selectively rescale lift and facet slacks.
    scales = [F(i+1, 3) for i in range(2*d+2)]
    marked = controls = splits = 0
    for j, (subset, sign) in enumerate(product(subsets, (1, -1))):
        a = tuple(sign*int(i in subset) for i in range(d))
        bad = any(dot(a, g) < 0 for g in words)
        assert bad == (sign < 0)
        marked += bad
        theta = dot(a, z1)
        rhs = max(0, theta) + len(subset)*int(bad)
        coeff = [max(0, v) for v in a]+[max(0, -v) for v in a]
        coeff += [max(0, -theta), max(0, theta)]
        rescale = F(j+2, 5)
        u = [rescale*c/w for c, w in zip(coeff, scales)]
        for h, vertex in enumerate((z0, z1)):
            raw = [0]*d+[1]*d+[h, 1-h]
            v = [x*y for x, y in zip(raw, scales)]
            slack = rhs-dot(a, vertex)
            assert dot(u, v) == rescale*slack
            assert slack >= F(1, 2)*bad
            m, n = [[int(x > 0) for x in arr] for arr in (u, v)]
            if bad:
                assert dot(m, n) >= 1
                split(u, v, m, n, F(1, 128))
                split(m, n, u, v, F(1, 128))
                splits += 2
            # Q = [0,z1]+[-1/2,0]^d includes extra vertices.
            # Its maximum in this direction is explicit by coordinates.
            qmax = max(0, theta)+F(len(subset)*int(bad), 2)
            assert qmax <= rhs-F(1, 2)*bad
            for g in words:
                assert 6*qmax-dot(a, g) <= 6*rhs
                controls += 1
    # A zero at a marked facet prevents every positive shift and scale.
    assert words[0] == [0]*d
    g3 = next(g for g in words if g[2] == 1)
    for scale in [1, 10, 10**60]:
        assert -scale-g3[2] < -scale
    # Marking all facets would exclude even the retained points.
    assert max(z0[2], z1[2]) == 0
    print(2*len(subsets), "facets,", marked, "marked,", controls,
          "scaled checks,", splits, "support decompositions")


if __name__ == "__main__":
    main()
