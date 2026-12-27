"""Small checks of the endpoint and weight-shift arguments. Pure Python."""
from itertools import combinations, product


def cycle():
    # At vertex i, high tuple bit is edge i-1, low tuple bit is edge i.
    # Enumerate every subrelation of the four tuples at each vertex.
    def arc(left, middle, right):
        return sum(1 << t for t in range(4) if middle >> t & 1
                   and left & (10 if t & 2 else 5)
                   and right & (12 if t & 1 else 3))

    table = {(a, b, c): arc(a, b, c)
             for a, b, c in product(range(16), repeat=3)}

    def stable(rows):
        for _ in range(17):
            updated = tuple(table[rows[i - 1], rows[i], rows[(i + 1) % 4]]
                            for i in range(4))
            if 0 in updated:
                return False
            if updated == rows:
                return True
            rows = updated
        raise AssertionError("iteration bound")

    witnesses = [tuple(1 << (2 * bits[i - 1] + bits[i]) for i in range(4))
                 for bits in product(range(2), repeat=4)]
    possible = failures = checked = 0
    for rows in product(range(16), repeat=4):
        yes = any(all(x & y for x, y in zip(rows, w)) for w in witnesses)
        ok = stable(rows)
        assert ok or not yes
        possible += yes
        failures += ok and not yes
        # All four rotations are included, so it suffices to mark vertex 0.
        # A full row stays full, all others get restricted to one tuple.
        marked = any(stable((15 if rows[0] == 15 else rows[0] & (1 << t),)
                            + rows[1:]) for t in range(4))
        assert marked == yes
        checked += 1
    assert failures > 0
    print(f"{checked} cycle words, {possible} feasible, "
          f"{failures} false acceptances before marking, none after")


def offsets():
    # Exhaust all placements of global cuts up to weight 12. Try every
    # source width and every offset with the stated strict budget.
    strict = equal = scattered = 0
    for bits in range(1 << 12):
        cuts = [i + 1 for i in range(12) if bits >> i & 1]
        for d in range(1, 13):
            for v in range(13 - d + 1):
                # At most v+d-1 <= 12.
                gaps = [u for u in range(v + 1)
                        if all(not (u < x <= u + d - 1) for x in cuts)]
                prod = len(cuts) * (d - 1)
                if prod < v + 1:
                    assert gaps
                    strict += 1
                elif prod == v + 1 and not gaps:
                    equal += 1
    assert equal
    for m in range(1, 11):
        for layers in combinations(range(13), m + 1):
            p = [x - i for i, x in enumerate(layers)]
            assert p == sorted(p) and 0 <= p[0] and p[-1] <= 12 - m
            # Assign each optional position a single threshold, possibly
            # identically off or on, and test the resulting weight exactly.
            triggers = [next((j for j, a in enumerate(p) if a >= i), m + 1)
                        for i in range(1, 13 - m)]
            assert all(j + sum(j >= h for h in triggers) == w
                       for j, w in enumerate(layers))
            scattered += 1
    print(f"{strict} strict offset bounds, {equal} sharp equality failures, "
          f"{scattered} scattered padding patterns")


if __name__ == "__main__":
    cycle()
    offsets()
