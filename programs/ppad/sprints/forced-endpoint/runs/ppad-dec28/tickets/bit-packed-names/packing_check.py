"""Check the effect of reverse observations with freely chosen truth data."""
from itertools import product

TABLES = tuple(product((0, 1), repeat=4))
BITS = tuple(product((0, 1), repeat=6))
# The first two coordinates are the paid outputs. The last two are
# originally unread. An extra name can point to any of them or elsewhere.
REVERSE = tuple(product(range(5), repeat=2))


def table(h, x, y):
    return h[2*x+y]


def replay():
    images = set()
    for left, right in product(TABLES, repeat=2):
        outputs = {(table(left, a, b), table(right, c, d), u, v, 0)
                   for a, b, c, d, u, v in BITS}
        images.add(frozenset(outputs))
    cases = reduced = lost = 0
    for outputs, parent, extra in product(images, TABLES, REVERSE):
        full = all(i in extra for i in (2, 3))
        fold = all(i not in extra for i in (0, 1))
        seen = {}
        before = {}
        for old in outputs:
            x, y = old[:2]
            output = table(parent, x, y)
            # Preserve every read outside the eliminated coordinates.
            # A missed unpaid coordinate can be changed arbitrarily.
            signature = (output,) if fold else (x, y)
            signature += tuple(old[i] for i in (2, 3) if i in extra)
            observed = (output, old[extra[0]], old[extra[1]])
            assert seen.setdefault(signature, observed) == observed
            before.setdefault(signature, set()).add(old)
        assert not full or fold
        assert len(signature) <= 3 and len(seen) <= 8
        cases += 1
        reduced += fold
        lost += any(len(x) > 1 for x in before.values())
    print("256 child table pairs,", len(images), "distinct output sets")
    print(cases, "reverse and parent cases,", reduced, "foldable,", lost, "with collisions")
    # A third reverse read can undo the argument for the two paid bits.
    four = list(product((0, 1), repeat=4))
    assert len({(x ^ y, u, v, x) for x, y, u, v in four}) == 16


def source_switch():
    # The two source gate polarities and two components of the chosen
    # role are independent, including a coincidence with a fixed operand.
    trials = 0
    for x, y, z, w, a, b, p, q in product((0, 1), repeat=8):
        val = (x ^ z ^ p, y ^ w ^ q)
        requested = (a ^ z ^ p, b ^ w ^ q)
        assert (val == requested) == ((x, y) == (a, b))
        trials += 1
    print(trials, "paired source comparisons")


if __name__ == "__main__":
    replay()
    source_switch()
