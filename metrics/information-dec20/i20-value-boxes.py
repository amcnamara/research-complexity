"""Small exact checks for product support tests."""
from fractions import Fraction as F
from itertools import product


def hit_boxes():
    # In each factor the fixed tested support has letters 0 and 1.
    # Masks 1,2,3 encode each possible nonempty box intersection.
    boxes = list(product((1, 2, 3), repeat=4))
    retained = list(product(range(4), repeat=4))
    hits = {a: {t for t in retained if all(i & j for i, j in zip(t, a))}
            for a in boxes}
    pairs = 0
    for a, b in product(boxes, repeat=2):
        skip = [x == 3 or y == 3 for x, y in zip(a, b)]
        share = sum(x == y and x != 3 for x, y in zip(a, b))
        projected = {t for t in retained if all(
            cut or (i & x and i & y) for i, x, y, cut in zip(t, a, b, skip))}
        assert hits[a] & hits[b] <= projected
        assert F(len(projected), len(retained)) == F(1, 2)**(8-2*sum(skip)-share)
        pairs += 1
    return pairs


def pin_checks():
    # The ambient local alphabet has size 3. Each box omits one letter
    # per axis. The two pins may disagree on their common axis.
    count = conflicts = 0
    for missing in product(range(3), repeat=4):
        allowed = [set(range(3))-{m} for m in missing]
        box = set(product(*allowed))
        for a, b, c, d in product(allowed[0], allowed[1], allowed[1], allowed[2]):
            joined = {v for v in box if v[:3] == (a, b, d)}
            assert len(joined) == 2
            for removed in box:
                assert len(joined-{removed}) >= 1
            conflicts += int(b != c)
            count += 1
    return count, conflicts


if __name__ == "__main__":
    print(hit_boxes(), "projected double-hit laws")
    print(pin_checks(), "pin pairs and conflicts")
