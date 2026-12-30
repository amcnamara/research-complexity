"""Exact fixed slope and margin checks for sparse prefix probes."""
from itertools import permutations, product
from mask import placements
from prices import chart, dot, probes


def prefix_slopes(orders):
    t, m = len(orders), len(orders[0])
    slopes = [()]
    for i, order in enumerate(orders):
        current = ()
        for j in order:
            current = current+(m*i+j,)
            slopes.append(current)
    assert len(slopes) == t*m+1 and len(set(slopes)) == t*m+1
    # Row differences give all standard units.
    differences = set()
    for i in range(t):
        prev = set()
        for j in range(m):
            end = set(slopes[1+i*m+j])
            assert prev <= end and len(end-prev) == 1
            differences.update(end-prev)
            prev = end
    assert differences == set(range(t*m))
    return slopes


def check(t, m, all_lists):
    k = t*m
    plan = placements(t+m)
    empty = chart(plan, (1,)+(0,)*(t+m-1))
    coords = {i*m+j-t: ('z', v) for _, v, e in plan[1] if e is not None
              for i, j in [e] if i < t <= j}
    assert set(coords) == set(range(k))
    tests = sharp = 0
    centers = set()
    fixed = None
    for orders in product(permutations(range(m)), repeat=t):
        c, maximum = probes(plan, orders)
        assert dot(c, empty) == maximum
        center = tuple(c[coords[i]] for i in range(k))
        assert center not in centers and all(x % 2 for x in center)
        centers.add(center)
        rest = {a: value for a, value in c.items() if a not in coords.values()}
        if fixed is not None:
            assert fixed == rest
        fixed = rest
        slopes = prefix_slopes(orders)
        for d in product((-1, 0, 1), repeat=k):
            if not any(d):
                continue
            vals = [sum(d[j] for j in selected) for selected in slopes]
            width = (k+1)*max(vals)-sum(vals)
            assert width >= 1
            # Shell radius 3*(k+1), unit error at each endpoint.
            assert 3*width > 2
            sharp += int(width == 1)
            tests += 1
        if not all_lists:
            break
    assert sharp > 0
    print("t m centers, shell tests, sharp widths", t, m, len(centers), tests, sharp)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    check(2, 2, True)
    check(2, 3, True)
    check(3, 3, False)
