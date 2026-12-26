"""Finite checks for the anchor, order of flags and activated arc slots."""

from itertools import product

# Two size-two matchings on the same two three-position shores.
panels = (((0, 0), (1, 1)), ((1, 2), (2, 0)))
# Network nodes 0,1,2 are inputs, 3,4 internal and 5,6 outputs.
arcs = ((0, 3), (1, 4), (1, 3), (2, 4), (3, 6), (4, 5))
enabled = ({0, 1, 4, 5}, {2, 3, 4, 5})
# First listed pair goes to output 1 and the second to output 0.
bits = tuple(product((0, 1), repeat=2))


def display(panel, x, y, fault):
    """Count internal choices consistent with the actual arc truth tables."""
    result = 0
    for spare, a, b in product((0, 1), repeat=3):
        inputs = [spare] * 3
        for value, (i, _) in zip(x, panels[panel]):
            inputs[i] = value
        values = inputs + [a, b, *y]
        count = 1
        for e, (u, v) in enumerate(arcs):
            count *= sum(
                ((z is not None) == (e in enabled[panel])
                 or (fault and e == 5))
                and (z is None or values[u] == z == values[v])
                for z in (None, 0, 1)
            )
        result += count
    return result


def main():
    labels = {(i, j): (p, 1 - pos) for p, pairs in enumerate(panels)
              for pos, (i, j) in enumerate(pairs)}
    assert len(labels) == 4
    for p, pairs in enumerate(panels):
        for a, (i, _) in enumerate(pairs):
            for b, (_, j) in enumerate(pairs):
                assert labels.get((i, j)) == ((p, 1 - a) if a == b else None)

    trials = failures = 0
    for p, x, y in product(range(2), bits, bits):
        count = display(p, x, y, False)
        assert count == (2 if x[::-1] == y else 0)
        trials += 1
        failures += bool(display(p, x, y, True)) and x[::-1] != y
    assert display(0, (0, 0), (1, 0), True) > 0

    # Test all nonconstant monotone functions on two bits for a single
    # group per side. The two projections distinguish the output order.
    checks = bad_order = missing_arc = 0
    for f in (lambda y: y[0], lambda y: y[1], all, any):
        for flags in product(bits, repeat=2):
            want = any(f(block) for block in flags)
            exists = [False, False]
            for p, x, y in product(range(2), bits, bits):
                if not f(y):
                    continue
                pairs = panels[p]
                # Directly use every active left versus every active right.
                if any(x[pos] and (i, j) in labels and
                       not flags[labels[i, j][0]][labels[i, j][1]]
                       for pos, (i, _) in enumerate(pairs) for _, j in pairs):
                    continue
                for fault in (False, True):
                    exists[fault] |= bool(display(p, x, y, fault))
            assert exists[0] == want
            bad_order += want != any(f(z[::-1]) for z in flags)
            missing_arc += exists[1] != want
            checks += 1
    assert bad_order and missing_arc
    print("displays", trials, "spurious displays after release", failures)
    print("OR rows", checks, "order failures", bad_order,
          "missing arc failures", missing_arc)


if __name__ == "__main__":
    main()
