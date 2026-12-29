"""Small controls for exterior certificates, cancellation and low drift."""

from fractions import Fraction
from itertools import product


def faces():
    passed = 0
    for d in range(4):
        space = set(range(1 << d))
        for mask in range(1 << len(space)):
            stars = {v for v in space if mask >> v & 1}
            ok = stars == space or any(
                {v for v in space if v >> i & 1 == b} <= stars
                for i in range(d) for b in (0, 1))
            if not ok:
                continue
            hull = stars.copy()
            while True:
                more = {x ^ y ^ z for x in hull for y in hull for z in hull}
                if more <= hull:
                    break
                hull |= more
            assert hull == {x for x in space if all(
                any((x ^ v) >> i & 1 == 0 for v in stars) for i in range(d))}
            passed += 1
    return passed


def routes():
    layers = [[0], [1, 2], [3, 4], [5, 6], [7]]
    arcs = [(a, b) for L, R in zip(layers, layers[1:]) for a in L for b in R]
    assert len(arcs) == 12
    selections = []
    for mask in range(1 << len(arcs)):
        odd = 0
        for i, (a, b) in enumerate(arcs):
            if mask >> i & 1:
                odd ^= (1 << a) | (1 << b)
        if odd == 129:
            selections.append(mask)
    missed = accepted = 0
    for mask in range(1 << len(arcs)):
        expected = any((s & mask) == s for s in selections)
        enabled = {e for i, e in enumerate(arcs) if mask >> i & 1}
        seen = {0}
        rel = {(0, 0)}
        for L, R in zip(layers, layers[1:]):
            seen = {b for a, b in enabled if a in seen}
            active = {0, *L, *R}
            rel |= {(i, i) for i in active}
            for a, b in enabled:
                if a in L:
                    rel |= {(a, b), (b, a)}
            for k in active:
                rel |= {(i, j) for i in active for j in active
                        if (i, k) in rel and (k, j) in rel}
            remain = {0, *R}
            rel = {(a, b) for a, b in rel if a in remain and b in remain}
        assert ((0, 7) in rel) == expected
        assert 7 not in seen or expected
        missed += int(expected and 7 not in seen)
        accepted += int(expected)
    assert missed
    return len(selections), accepted, missed


def tilts():
    tested = 0
    for p in (8, 12, 16, 20):
        for h in (1, 2, 3):
            for dist in (1, 2, 3):
                weights = [10*p - (j*h + j//2) for j in range(p)]
                scale = p//4
                diff = sum(weights[:scale]) - sum(weights[-scale:])
                theta = Fraction(dist * scale, diff)
                if theta > Fraction(1, 4):
                    continue
                change = [-theta/scale]*scale + [0]*(2*scale) + [theta/scale]*scale
                assert sum(change) == 0
                assert sum(x*d for x, d in zip(weights, change)) == -dist
                assert -sum(change[:scale]) == theta
                tested += 1
    return tested


if __name__ == "__main__":
    print("face certificates", faces())
    print("selections, undirected, missed forward", routes())
    print("equalized means", tilts())
