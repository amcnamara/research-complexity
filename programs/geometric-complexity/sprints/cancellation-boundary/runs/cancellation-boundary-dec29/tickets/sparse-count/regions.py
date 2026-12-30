"""Finite examples for simple refinements and the integer price slice."""
from itertools import product
from math import comb
from random import Random

from mask import placements
from prices import U, chart, dot, primary, probes, record, STATES


def pyramid():
    # A square pyramid. Increase both y bounds by 1/7. Work at scale seven.
    # The original lift may also carry a free coordinate and a nonnegative
    # ray at zero price. Its slack cap restricts the ray to [0, 1+3h].
    all_ties = count = 0
    for a, b, d in product(range(-5, 6), repeat=3):
        # Original coordinates (7x,7y,7h) and their refined images.
        region = []
        for x, y in product((-1, 1), repeat=2):
            region.append(((7*x, 8*y, 0), (7*x, 7*y, 0),
                           min(x*a, y*b, x*a+y*b-d) >= 0))
        for y in (-1, 1):
            region.append(((0, y, 7), (0, 0, 7), min(y*b, d-y*b-a, d-y*b+a) >= 0))

        def value(v):
            return a*v[0]+b*v[1]+d*v[2]
        new = max(value(v) for v, _, _ in region)
        old = max(value(v) for _, v, _ in region)
        assert new == old+abs(b)
        images = {u for _, u, ok in region if ok}
        assert images == {u for _, u, _ in region if value(u) == old}
        assert all(ok == (value(v) == new) for v, _, ok in region)
        count += 1
        all_ties += int(len(images) > 1)
    print("pyramid triples, multiple original winners", count, all_ties)


def bounds():
    tests = 0
    for f in range(3, 161):
        for j in range(2, f):
            lhs = comb(f-(j+1)//2, f-j)+comb(f-(j+2)//2, f-j)
            upper = 2*comb(f-j//2, j//2)
            assert lhs <= upper
            tests += 1
    print("upper bound formula checks", tests)


def finite(n, t, rng):
    plan = placements(n)
    m = n-t
    p = m*m+1
    dim = t*m
    h = 2048*dim**4*m*m
    scale = 16*dim*m*h
    w = 2*m*scale
    zero_price, top = probes(plan, [tuple(range(m))]*t)
    slots = {(i, j-t): ('z', v) for _, v, edge in plan[1] if edge is not None
             for i, j in [edge] if i < t <= j}
    assert len(slots) == dim
    base = primary(*plan)
    size = sum(map(len, plan[0]))
    charts = {x: chart(plan, x) for x in product((0, 1), repeat=n)}
    for trial in range(20):
        z = {e: (0 if trial == 0 else w if trial == 1 else rng.randrange(w+1))
             for e in slots}
        price = {k: val*scale for k, val in zero_price.items()}
        for e, key in slots.items():
            price[key] = -z[e]
        assert max(map(abs, price.values())) <= 3*scale*(p+1)
        assert price[U] == 2*scale*(p+1)
        # Check every binary input of these small fixed examples, with
        # the secondary price expanded independently of the sparse chart.
        gains = {}
        for x, a in charts.items():
            term = scale*(sum(x[t:])**2-p*(sum(x[:t])-1)**2)
            term -= sum(z[i, j]*x[i]*x[t+j] for i, j in z)
            gains[x] = term
            assert dot(price, a) == scale*top+term
        excess = max(gains.values())
        assert excess >= 0
        assert all(sum(x[:t]) == 1 for x in gains if gains[x] == excess)
        for _ in range(6):
            a = record([rng.randrange(2) for _ in range(size)], plan[1],
                       [rng.choice(STATES) for _ in plan[1]])
            assert scale*top+excess-dot(price, a) >= scale*(9*size//2-dot(base, a))
    print("n, price blocks, input checks, outside records", n, 20, 20*2**n, 120)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    pyramid()
    bounds()
    for n in range(4, 9):
        finite(n, n//2, Random(n))
