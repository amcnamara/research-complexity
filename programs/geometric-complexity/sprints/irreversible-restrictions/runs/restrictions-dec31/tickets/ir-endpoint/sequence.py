"""Two endpoints using a nonconstant hinge, on all facet and vertex pairs."""

from fractions import Fraction as F
from itertools import product

from checks import candidate_normals, dot, eliminate, gaps, sub, support


def check():
    c = [(i, j, k, i*j, i*k, j*k) for i, j, k in product(range(2), repeat=3)]
    # Project (t, u, v) in a tetrahedron and 0 <= p <= 1+t to (t+p,u,v).
    # The missing corner (1,0,0) lies inside the segment from 0 to (3,0,0).
    lifts = [(0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0),
             (0, 1, 0, 1), (0, 0, 1, 1), (1, 0, 0, 2)]
    added = [(0, 0, 0, t+p, u, v) for t, u, v, p in lifts]
    cols = list(product(range(8), range(6)))
    prices = sorted(set(candidate_normals(c, added)))
    half = F(1, 2)
    for rho in (1, half):
        image = [sub(c[i], added[j], -rho) for i, j in cols]
        for v in image:
            assert len(eliminate(w for w in prices if dot(w, v) == support(image, w))) == 6
        for w in prices:
            face = [v for v in image if dot(v, w) == support(image, w)]
            assert len(eliminate(sub(v, face[0]) for v in face)) == 5

    used_star = 0
    new_support = 0
    for i, j in cols:
        t, u, v, p = lifts[j]
        slack = [F(k == i, 16) for k in range(8)] + [F(p, 16), F(1+t-p, 16)]
        star = half * (1 - sum(slack[8:]))
        slack.extend((star, 1 - sum(slack) - star))
        assert min(slack) >= 0 and min(slack[-2:]) > 0 and sum(slack) == 1
        gamma_slack = (1-t-u-v, u, v)
        # 0..7 word slots, 8..9 hinge slots, 10..11 complementary slots.
        alpha = [t*s for s in slack]
        beta = [(1-t)*s for s in slack]
        drop = [1]*8 + [half, half, 0, 1]
        first_a = [x*m for x, m in zip(alpha, drop, strict=True)]
        first_b = [x*m for x, m in zip(beta, drop[:10]+[0, 0], strict=True)]
        next_a = [0]*11 + [half*t]
        next_b = slack[:8] + [half*x for x in slack[8:10]] + [0, 0]
        if t:
            assert beta[i] == 0 and next_b[i] > 0
            new_support += 1
        for w in prices:
            x, y, z = w[3:]
            h = max(x, 0)
            base = max(0, x+h, y, z)
            nu = base - (x+h)
            gamma = (base, base-y, base-z)
            a = gaps(c, w)
            g = [16*k for k in (*a, max(-x, 0), h)] + [0, 0]
            mu = [k+nu for k in g]
            assert min(mu+g) >= 0 and min(gamma) >= 0
            polygon = dot(gamma, gamma_slack)
            neg = gaps(added, w)[j]
            assert support(added, w) == h + base
            assert dot(g[8:10], slack[8:10]) + nu*t + polygon == neg
            assert dot(mu, alpha) + dot(g, beta) + polygon == a[i] + neg
            used_star += int(mu[10] * alpha[10] > 0)
            after = a[i] + half*neg
            assert dot(mu, first_a) + dot(g, first_b) + half*polygon == after
            assert dot(mu, next_a) + dot(g, next_b) + half*polygon == after
            assert dot(g[:8], next_b[:8]) == a[i]
    assert used_star and new_support == 8
    print(f"{len(cols)} columns and {len(prices)} facets at both scales")
    print(f"{used_star} nonzero entries in deleted product, {new_support} changed apex supports")
    print("33 rows initially, 30 after halving, 8 after the second endpoint")


if __name__ == "__main__":
    check()
