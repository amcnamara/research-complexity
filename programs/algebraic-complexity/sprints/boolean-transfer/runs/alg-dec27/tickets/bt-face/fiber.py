"""Test projected images of faces, including faces hidden by the projection."""
from itertools import combinations, product

from cube import BOX, incident


BITS = tuple(product((0, 1), repeat=2))
SQUARE = frozenset(BITS)
SLICES = {frozenset(w for w in BITS if all(a == b or a == 2 for a, b in zip(pin, w)))
          for pin in product((0, 1, 2), repeat=2)}


def in_hull(p, corners):
    """Check a projected point in the hull of a nonempty subset of the four corners."""
    x, y, _, d = p
    if len(corners) == 1:
        a, b = next(iter(corners))
        return (x, y) == (d*a, d*b)
    if len(corners) == 2:
        (a, b), (c, e) = corners
        # The whole intersection of this line with the box is the segment.
        return (x - a*d)*(e - b) == (y - b*d)*(c - a)
    if len(corners) == 3:
        a, b = next(iter(SQUARE - corners))
        return abs(x - a*d) + abs(y - b*d) >= d
    return True


def images(yes, common):
    # Lift K_1 by imposing 0 <= u <= d_y(z) - 1 for every reject y.
    # Relax the lower bound by 1/8, and upper bounds by 1/8 or distinct powers.
    planes = BOX[:4] + [((0, 0, 8), -1)]
    for j, (a, b) in enumerate(sorted(SQUARE - yes), 2):
        m = 8 if common else 8**j
        planes.append((((1-2*a)*m, (1-2*b)*m, -m), (1-a-b)*m - 1))
    vertices = incident(combinations(planes, 3), planes)
    faces = {frozenset(vertices)}
    for i in range(len(planes)):
        on = {p for p, tight in vertices.items() if i in tight}
        faces.update({f & on for f in faces})
    for x, y, _, d in vertices:
        assert all(2*(abs(x - a*d) + abs(y - b*d)) >= d for a, b in SQUARE - yes)
    result = set()
    for f in faces:
        projected = frozenset((x // d, y // d) for x, y, _, d in f if x % d == y % d == 0)
        assert projected <= yes
        # Some projected vertices can be fractional and redundant.
        if projected and all(in_hull(p, projected) for p in f):
            result.add(projected)
    return result


if __name__ == "__main__":
    hidden = []
    for mask in range(1, 15):
        yes = frozenset(w for i, w in enumerate(BITS) if mask >> i & 1)
        predicted = {c for c in SLICES if c <= yes}
        assert images(yes, False) == predicted
        extra = images(yes, True) - predicted
        if extra:
            hidden.append((mask, extra))
    assert {mask for mask, _ in hidden} == {6, 9}
    print("14 two-bit lifts: distinct perturbations retain precisely the accepted cube faces")
    print("Common perturbation also retains a lifted diagonal in both diagonal cases")
