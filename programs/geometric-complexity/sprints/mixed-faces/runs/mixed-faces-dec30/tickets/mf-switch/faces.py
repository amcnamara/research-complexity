"""Exact replay for two selectors, one bit each, H4 and a mixed segment."""
from fractions import Fraction
from itertools import product

# Coordinates s1 s2 s1s2 X Y s1X s1Y s2X s2Y V.
def atom(a, b, x, y):
    return (a, b, a*b, x, y, a*x, a*y, b*x, b*y, x*y)


def plus(c, u):
    return tuple(i+j for i, j in zip(c, u, strict=True))


def minus(c, u):
    return tuple(i-j for i, j in zip(c, u, strict=True))


def midpoint(c, u):
    return tuple(Fraction(i, 2) for i in plus(c, u))


def face(points, values):
    h = max(values.values())
    return {x for x in points if values[x] == h}


def score(t, z):
    return z[0]+z[1]-2*z[2] + sum(
        (2*q-1)*z[5+2*j+side]-q*z[j] for j, (side, q) in enumerate(t))


def mixed(t, z):
    return z[-1] - sum(q*z[6+2*j-side] for j, (side, q) in enumerate(t))


def priority(z):
    return (32*(z[0]+z[1]-2*z[2]) + 2*(z[5]+z[7]-z[3]) + z[6]+z[8]-z[4])


def verify():
    states = list(product(range(2), repeat=2))
    P = {atom(*b) for b in product(range(2), repeat=4)}
    active = {z for z in P if sum(z[:2]) == 1}
    H = {(0,)*5 + tuple((2*q-1)*(i == side) for side, q in choices for i in range(2))
         + (k,) for choices in product(states, repeat=2) for k in (-1, 1)}
    # Add rational translations to test collisions, including a mixed zero.
    H |= {midpoint(u, v) for u in H for v in H}
    samples = P | {midpoint(c, d) for c in active for d in active}
    H.add((0,)*5 + (Fraction(1, 2), 0, Fraction(-1, 2), 0, 0))
    R = {}
    for a, v in product(sorted(samples), sorted(H)):
        R.setdefault(plus(a, v), (a, v))
    assert len(R) < len(samples)*len(H)
    B = face(H, {u: priority(u) for u in H})
    assert len(B) == 3
    assert active == face(P, {z: priority(z) for z in P})
    assert face(R, {s: priority(s) for s in R}) == {plus(c, u) for c in samples if c[0]+c[1] == 1 for u in B}
    # Finite sample of the translated intersection; no vertex enumeration claimed.
    base = {plus(c, u) for c in active for u in B}
    base |= {midpoint(c, d) for c in base for d in base}
    umin, umax = min(B), max(B)
    common = {minus(s, umin) for s in base} & {minus(s, umax) for s in base}
    assert active <= common
    old_changes = tested = 0
    for t in product(states, repeat=2):
        F = {z for z in P if score(t, z) == 1}
        assert len(F) == 4 and all(mixed(t, z) == 0 for z in F)
        if t == ((0, 0), (1, 1)):
            assert sorted(z[-1] for z in F) == [0, 0, 0, 1]
            fake = atom(1, 0, 0, 1)[:-1] + (1,)
            assert score(t, fake) == 1 and mixed(t, fake) != 0
        old = face(H, {u: score(t, u) for u in H})
        assert len(old) == 3
        for sign, new, other in ((1, umax, umin), (-1, umin, umax)):
            def shifted(z):
                return 64*priority(z)+8*score(t, z)+sign*mixed(t, z)
            assert face(P, {c: shifted(c) for c in P}) == F
            assert face(H, {v: shifted(v) for v in H}) == {new}
            values = {s: shifted(s) for s in R}
            assert face(R, values) == {plus(midpoint(c, d), new) for c in F for d in F}
            h = max(values.values())
            for c in F:
                assert h-values[plus(c, other)] == 2
                for v in old:
                    assert h-values[plus(c, v)] == shifted(new)-shifted(v)
                    old_changes += int(v != new)
            for s, (a, v) in R.items():
                assert h-values[s] == (shifted(next(iter(F)))-shifted(a)
                                       + shifted(new)-shifted(v))
                tested += 1
        expected = {midpoint(c, d) for c in F for d in F}
        assert face(common, {x: score(t, x) for x in common}) == expected
        for x in common:
            assert 8*score(t, x)+abs(mixed(t, x)) <= 8
    print(f"presentations={len(samples)*len(H)} sums={len(R)} slacks={tested}"
          f" old_changes={old_changes} intersection_samples={len(common)}")


if __name__ == "__main__":
    verify()
