"""Finite exact checks of the shared-pool claim. Uses the standard library."""
from collections import Counter
from itertools import combinations_with_replacement, product

BITS = (0, 1)


def literals(cube, wires):
    return frozenset(side for cut in wires for side in (cut, cube - cut))


def intersections(cube, tests):
    terms = {cube}
    for side in tests:
        terms |= {value & side for value in terms}
    return terms


def phases(cube):
    return tuple(frozenset(x for x in cube if sum(x) % 2 == b) for b in BITS)


def check_three():
    cube = frozenset(product(BITS, repeat=3))
    targets = phases(cube)
    inputs = [frozenset(x for x in cube if x[i]) for i in range(3)]
    seed = literals(cube, inputs + [cube])
    pools = {seed}
    for _ in range(2):
        # Include constants, repeated pins and every intermediate output.
        enlarged = set()
        for pool in pools:
            for a, b in combinations_with_replacement(pool, 2):
                enlarged.update(pool | literals(cube, [wire]) for wire in (a & b, a | b))
        pools = enlarged

    # Test a small catalogue of signed weights, without assuming any pair
    # structure. Denominator 2. One certificate must work for both targets.
    rows = sorted(cube)
    certificates = []
    for values in product((2, 1), repeat=8):
        weights = {x: k * (-1)**sum(x) for x, k in zip(rows, values)}
        scores = tuple(abs(sum(weights[x] for x in t)) for t in targets)
        certificates.append((scores, weights))

    counts = Counter()
    diagonals = [frozenset(x for x in cube if x[i] ^ x[j] == b)
                 for i, j in ((0, 1), (0, 2), (1, 2)) for b in BITS]
    for pool in pools:
        terms = intersections(cube, pool)
        assert cube in terms and frozenset() in terms
        # Exhibit disjoint covers using one largest pure term and singletons.
        upper = []
        for target in targets:
            large = max((h for h in terms if h <= target), key=len)
            cover = [large] + [frozenset([x]) for x in target - large]
            assert all(h in terms for h in cover)
            assert all(sum(x in h for h in cover) == (x in target) for x in cube)
            upper.append(len(cover))
        assert any(scores == tuple(2*v for v in upper) and
                   all(abs(sum(w[x] for x in h)) <= 2 for h in terms)
                   for scores, w in certificates)
        assert (upper == [3, 3]) == any(diagonal in terms for diagonal in diagonals)
        counts[(len(pool) - len(seed)) // 2, *upper] += 1
    assert counts == {(0,4,4): 1, (1,4,4): 12, (2,4,4): 108, (2,3,3): 6}
    print("pools by (new cuts, even mass, odd mass):", sorted(counts.items()))


def square():
    cube = frozenset(product(BITS, repeat=2))
    axes = [frozenset(x for x in cube if x[i]) for i in range(2)]
    even, odd = phases(cube)
    for i, j in product(cube, repeat=2):
        # Both signs of both corner gates, allowing duplicate corners.
        tests = literals(cube, axes + [frozenset([i]), frozenset([j])])
        terms = intersections(cube, tests)
        assert all(frozenset([x]) in terms for x in cube)
        diagonals = terms & {even, odd}
        assert len(diagonals) <= 1
        light = next(iter(diagonals), frozenset())
        w = {x: (-1)**sum(x) * (1 if x in light else 2) for x in cube}
        assert all(abs(sum(w[x] for x in h)) <= 2 for h in terms)
        if light:
            assert all(not (cube - light <= h) or h == cube for h in terms)
        yield terms, w, (1 if even in terms else 2, 1 if odd in terms else 2)


def check_two_pairs():
    counts = Counter()
    # Exact objective on every ordered pair of terminal squares. Tensor
    # the local covers and compare with a single denominator-four test.
    for (p, w, a), (q, v, b) in product(square(), repeat=2):
        mu = {x+y: w[x]*v[y] for x in w for y in v}
        for h, k in product(p, q):
            assert abs(sum(mu[x+y] for x in h for y in k)) <= 4
        upper = tuple(a[0]*b[t] + a[1]*b[1-t] for t in BITS)
        assert tuple(abs(sum(mu[x] for x in h)) for h in phases(mu)) == tuple(4*u for u in upper)
        assert min(upper) >= 4
        counts[upper] += 1
    print("two squares by (even mass, odd mass):", sorted(counts.items()))


def observed(y, w, v, p, q, t, u):
    # p feeds both branches and meets them again. w and v each feed two
    # terminal gates. Keep every non-eliminated input and every gate visible.
    join = q & (1-t)
    again = p & join
    return y, w, v, p, q, t, u, join, again, v & again, v & w


def check_private():
    cases = 0
    for signs in product(BITS, repeat=4):
        for sibling in BITS:
            for pins in product((None, 0, 1), repeat=4):
                old, new = Counter(), Counter()
                # Sum on the original cube with direct pins in raw polarity.
                choices = [BITS if pin is None else (pin,) for pin in pins]
                for x in product(*choices):
                    a, b, c, d = [k ^ s for k, s in zip(x, signs)]
                    for y, w, v in product(BITS, repeat=3):
                        p = a & y
                        q, t, u = b & (p ^ sibling), c & p, d & w
                        old[observed(y, w, v, p, q, t, u)] += (-1)**(sum(x)+y+w+v)

                # One free replacement per unpinned private parent. The
                # sibling y is forced when a is free, so at most four
                # non-shared bits survive. Pinned inputs contribute signs.
                free = [i for i, pin in enumerate(pins) if pin is None]
                assert len(free) + (0 not in free) <= 4
                base = sum(s if pin is None else pin for pin, s in zip(pins, signs))
                for replacements in product(BITS, repeat=len(free)):
                    z = dict(zip(free, replacements))
                    for y, w, v in product((1,) if 0 in free else BITS, BITS, BITS):
                        outputs = []
                        for i in range(4):
                            parent = y if i == 0 else (outputs[0] ^ sibling, outputs[0], w)[i-1]
                            if i in z:
                                if not parent:
                                    break
                                outputs.append(z[i])
                            else:
                                outputs.append((pins[i] ^ signs[i]) & parent)
                        else:
                            exponent = base + sum(replacements) + y + w + v
                            new[observed(y, w, v, *outputs)] += (-1)**exponent
                # Equality at every observation implies equality for every
                # conjunction of remaining literals, including contradictions.
                assert old == new, (signs, sibling, pins)
                cases += 1
    print("private-input signed distributions:", cases)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check_three()
    check_two_pairs()
    check_private()
