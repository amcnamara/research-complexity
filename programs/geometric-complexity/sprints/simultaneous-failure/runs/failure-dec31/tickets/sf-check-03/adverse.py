"""Independent finite stress tests of the two places where dependence matters."""
from itertools import product


def span(directions):
    """In a real plane: 0, four distinct lines 1..4, and the plane 5."""
    value = 0
    for x in directions:
        if x:
            if value and value != x:
                return 5
            value = x
    return value


def nonpositive(a, b):
    """Test a + b sqrt(3/2) <= 0 exactly."""
    if b > 0:
        return a < 0 and 2*a*a >= 3*b*b
    return a <= 0 or 2*a*a <= 3*b*b


def outside(edges):
    tests = losses = 0
    for spaces in product(range(6), repeat=4):
        dim = 0 if not any(spaces) else (2 if span(spaces) == 5 else 1)
        # Count the uncontained edges with dimension measured at the final sum.
        # Both sides use the SAME four sampled bits, even on repeated lines.
        diff = [0, 0]
        for selected in range(16):
            hit = [(e & selected).bit_count() for e in edges]
            both = span(x for x, h in zip(spaces, hit) if h)
            single = span(x for x, h in zip(spaces, hit) if h == 1)
            # Omitting the two-hit spaces can destroy the containment used
            # to bound the false positives, even at an untouched edge.
            losses += any(h == 0 and span([x, both]) == both
                          and span([x, single]) != single
                          for x, h in zip(spaces, hit))
            g = sum(span([x, both]) != both for x in spaces)
            weight = 2**selected.bit_count()
            # Four times the numerator of E[(3/2)^(g/2)] - (3/2)^(dim/2).
            for power, sign in [(g, 1), (dim, -1)]:
                k = power // 2
                diff[power % 2] += sign * weight * 3**k * 2**(2-k)
        assert nonpositive(*diff)
        tests += 1
    assert losses > 0
    print("Plane arrays, selections, single-level containment failures",
          tests, 16*tests, losses)


def inside(edges):
    # Fix T to all four labels. A family of successful words is any 16-bit
    # mask. Precompute the completion classes for every hidden mask.
    words = range(16)
    containing = {e: sum(1 << x for x in words if x & e == e) for e in edges}
    classes = []
    for hidden in words:
        for visible in words:
            if visible & hidden:
                continue
            visible_union = visible | hidden
            changes = [e for e in edges if not e & visible_union]
            witnesses = [containing[e] & sum(1 << x for x in words
                         if not x & ~(visible_union | e)) for e in changes]
            forbidden_tests = [containing[e] for e in edges if e & hidden == e]
            completions = [x for x in words if x & ~hidden == visible]
            mask = sum(1 << x for x in completions)
            denom = 3**hidden.bit_count()
            values = {}
            sub = mask
            while sub:
                z = sum(not (sub & test) for test in forbidden_tests)
                mass = sum(2**((x & hidden).bit_count()) for x in completions
                           if sub & (1 << x))
                # P(success | visible,hidden) * (3/2)^(z/2) <= 1.
                assert 3**z * mass**2 <= 2**z * denom**2
                values[sub] = z, mass * 2**visible.bit_count()
                sub = (sub - 1) & mask
            classes.append((mask, witnesses, values))
    failures = strict = 0
    for family in range(1 << 16):
        difference = 0
        for mask, witnesses, values in classes:
            sub = family & mask
            if not sub:
                continue
            z, weight = values[sub]
            missed = sum(not (family & w) for w in witnesses)
            failures += missed > z
            difference += (missed - z) * weight
        # Success-weighted comparison after summing over masks.
        assert difference <= 0
        strict += difference < 0
    assert failures > 0 and strict > 0
    print("Families, classes per family, pointwise failures, strict mean comparisons",
          1 << 16, len(classes), failures, strict)


if __name__ == "__main__":
    edges = [(1 << i) | (1 << j) for i in (0, 1) for j in (2, 3)]
    outside(edges)
    inside(edges)
