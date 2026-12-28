"""Check the long-strip certificate. These are partial maps and integer residues."""
from itertools import combinations, permutations, product


def levels(a, b):
    # All partial injections fixing a distinguished unbroken column.
    for count in range(min(a, b)):
        for dom in combinations(range(1, a), count):
            for img in permutations(range(1, b), count):
                yield {0: 0, **dict(zip(dom, img))}


def inverse_test(widths, fix_bottom=False):
    # Consecutive rows of *different* widths. Only the partial injection
    # and comparison hypotheses used for the broken-strip charge are tested.
    maps = [list(levels(a, b)) for a, b in zip(widths, widths[1:])]
    if fix_bottom:
        maps[0] = [{i: i for i in range(widths[0])}]
    cases = deep = multiple = missing = 0
    for vertical in product(*maps):
        reverse = [{y: x for x, y in arrows.items()} for arrows in vertical]
        for final in ((0,), (0, 1), (0, 1, 2)):
            good = (*vertical, final)
            bad = {(i, x) for i, w in enumerate(widths) for x in range(w)
                   if x not in good[i]}
            broken = {}
            for x in range(widths[0]):
                y = x
                for i in range(len(widths)):
                    if (i, y) in bad:
                        broken[x] = (i, y)
                        break
                    if i < len(vertical):
                        y = vertical[i][y]
            intact = set(range(widths[0])) - broken.keys()
            for targets in permutations(range(widths[0]), len(good[0])):
                h = dict(zip(sorted(good[0]), targets))
                forward = {z: broken[x] for x, z in h.items()
                           if z != 0 and z in intact and x in broken}
                recovered = {}
                for i, z in bad:
                    if i == 0:
                        continue
                    x = z
                    for j in reversed(range(i)):
                        x = reverse[j].get(x)
                        if x is None:
                            missing += 1
                            break
                    if x is not None and h[x] in intact and h[x] != 0:
                        recovered[i, z] = h[x]
                assert len(forward) == len(set(forward.values()))
                assert {y: x for x, y in forward.items()} == recovered
                cases += 1
                deep += any(i == 3 for i, _ in recovered)
                multiple += len(recovered) > 1
    assert deep and missing
    assert multiple > 0 if fix_bottom else multiple == 0
    return cases, deep, multiple, missing


def ramp(m, u, i):
    return max(0, min(m, 3*u - i*m))


def endpoints():
    # All values multiplied by m. Include equality at each of the three
    # breakpoints and the interval ending just before the anchor.
    cases = exact = wraps = 0
    for m in range(7, 193):
        for u, d in product(range(m), range(1, 7)):
            v = (u - d) % m
            hit = 0 in {(j-u) % m for j in range(d)}
            assert hit == (u < d)
            if ramp(m, u, 1):
                assert ramp(m, u, 0) == m
            if m - ramp(m, v, 1):
                assert m - ramp(m, v, 2) == m
            for i in range(3):
                z = ramp(m, u, i) - ramp(m, v, i) + m*hit
                assert 0 <= z <= 3*d
                assert ramp(m, u, i) + (m-ramp(m, v, i)) + m*hit - z == m
            exact += u == d
            wraps += hit
            cases += 1
    return cases, exact, wraps


def strings():
    # Concatenated intervals with a distinguished first interval at 0.
    # Erase any internal joins. Only remaining ends and starts are charged.
    cases = 0
    for m, digits, mask in product((7, 8, 9, 19, 151), product((1, 3, 6), repeat=5), range(16)):
        cuts = {i+1 for i in range(4) if mask >> i & 1}
        starts = cuts | {0}
        ends = cuts | {len(digits)}
        pos = [0]
        for d in digits:
            pos.append((pos[-1]-d) % m)
        hits = sum(u < d for u, d in zip(pos, digits))
        for i in range(3):
            values = [ramp(m, u, i) for u in pos]
            z = sum(a-b for a, b in zip(values, values[1:])) + m*hits
            r = (sum(values[t] for t in starts) +
                 sum(m-values[t] for t in ends) + m*(hits-1))
            assert r - z == m*(len(starts)-1)
        cases += 1
    return cases


if __name__ == "__main__":
    print("partial maps, deepest, multiple, missing inverse attempts")
    print("vary bottom map", inverse_test((4, 3, 4, 3)))
    print("fixed wide bottom", inverse_test((5, 5, 3, 4), True))
    print("intervals, right endpoint at anchor, covering anchor", endpoints())
    print("concatenations with erased joins", strings())
