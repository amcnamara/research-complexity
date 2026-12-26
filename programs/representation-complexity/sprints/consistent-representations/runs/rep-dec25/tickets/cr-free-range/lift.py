"""Exact small tests of the lifted product, with two coupled center states."""
from fractions import Fraction as F
from itertools import product
from math import prod, isqrt
from random import Random


def rule(k):
    # For these small k use square nodes, so even ordinary amplitudes
    # stay rational. Verify the sign bound on each resulting coefficient.
    t = [i*i for i in range(1, k+1)]
    for y in t:
        p = [F(1)]
        for z in t:
            if z == y:
                continue
            p = [(a-z*b)/(y-z) for a, b in zip([0]+p, p+[0])]
        d = sum(q*((-1)**j-sum(x**j for x in t)/F(k))/j
                for j, q in enumerate(p, 1))
        assert abs(d) <= 30*k*k
        yield isqrt(y), d


def pair(k, scale, z, positive):
    # scale is sqrt(Q b f), t is (h-f)/f.
    t = F(1, 16*k*k)
    r = 64*k**4
    c = (r-1)*t*t/4
    if not positive:
        scale = F(0)
    a, b = scale*(1+t*z/2), scale*t*z/2
    strong = [(1-t-c, scale), (t/2, scale*(1+z)),
              (t/2+c, scale*F(4, 5) if z == F(3, 5) else F(0))]
    # This test uses z in {3/5,1}, with complement 4/5 or 0.
    assert all(w >= 0 for w, _ in strong)
    assert sum(w*x*x for w, x in strong) == a*a-r*b*b
    exact = scale**2*(1+t*z)
    assert a*a-b*b == exact
    return a, b, strong, exact


def quat(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def run(rows):
    k = len(rows)
    r = 64*k**4
    target, total, slots = F(0), F(0), 0
    for center in (0, 1):
        blocks = []
        for exponent, z, switch in rows:
            here = []
            for sign in (0, 1):
                # Absorb the identity or the full-rank link
                # [[1,1],[1,4]] into the chosen alternative.
                link = (2 if sign == center == 1 else 1) if switch else int(sign == center)
                scale = link*F(2)**(exponent if sign else -exponent)
                here.append(pair(k, scale, z[sign], link > 0))
            blocks.append(here)
        target += prod(sum(p[3] for p in block) for block in blocks)
        for root, weight in rule(k):
            ordinary = [tuple(v for a, b, _, _ in block for v in (a, root*b))
                        for block in blocks]
            for j, block in enumerate(blocks):
                for sign, (_, b, strong, _) in enumerate(block):
                    special = [(w/F(k*k), a) for w, a in strong]
                    special += [(F(r+root*root, k*k)+weight, b)]
                    for w, a in special:
                        assert w >= 0
                        # Each coordinate is weighted by sqrt(w), charged
                        # by its exact squared contribution.
                        v = (1, 0, 0, 0)
                        for h, q in enumerate(ordinary):
                            if h == j:
                                q = tuple(a if l == 2*sign else 0 for l in range(4))
                            v = quat(v, q)
                        total += w*sum(y*y for y in v)
                        slots += len(v)
    assert slots == 64*k*k and total == target
    return slots


def main():
    rng = Random(412044)
    count = slots = 0
    def arm(b):
        return (rng.choice((-130, -1, 0, 1, 130)),
                [rng.choice((F(3, 5), F(1))) for _ in range(2)], b)
    for k in range(1, 7):
        patterns = (list(product(range(2), repeat=k)) if k <= 4
                    else [[b]*k for b in (0, 1)]+[[i % 2 for i in range(k)]])
        for bits in patterns:
            slots += run([arm(b) for b in bits])
            count += 1
    print("exact coupled products", count, "real coordinates", slots)


if __name__ == "__main__":
    main()
