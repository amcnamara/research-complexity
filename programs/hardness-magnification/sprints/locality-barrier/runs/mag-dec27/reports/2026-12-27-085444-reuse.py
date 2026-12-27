"""Finite checks of the supervisor's bounded raw ancestor argument."""

from collections import Counter
from itertools import product


def gate(table, left, right):
    return (table >> (2 * left + right)) & 1


def reversible_owners():
    # Four two-exit owners. The first two are raw. The others
    # have private inputs x2, x3 and arbitrary predecessor functions.
    # The external signals are v, w, z, z. Keep z fixed.
    tested = blocked = 0
    for f, g in product(range(16), repeat=2):
        raw_words = set()
        images = set()
        w0 = gate(f, 0, 0)
        z0 = gate(g, w0, 0)
        for du, dv, dw in product(range(2), repeat=3):
            u, v, w = du, dv, w0 ^ dw
            x = (u, v, w ^ gate(f, u, v), z0 ^ gate(g, w, u))
            w1 = x[2] ^ gate(f, x[0], x[1])
            z1 = x[3] ^ gate(g, w1, x[0])
            assert (x[0], x[1], w1, z1) == (u, v, w, z0)
            allowed = set()
            for flip, support in zip((du, dv, dw), ({0, 2, 3}, {1, 2}, {2, 3})):
                if flip:
                    allowed.update(support)
            assert all(not value or i in allowed for i, value in enumerate(x))
            raw_words.add(x)
            images.add((v, w1, z1, z1))
            tested += 1
        assert len(raw_words) == 8 and len(images) == 4
    # Enumerate all binary functions with one private input.
    # A nonconstant dependence on the private bit in both contexts
    # guarantees reset. Count tables where even the baseline
    # cannot be restored after the context changes.
    for table in range(16):
        reversible = all(gate(table, y, 0) != gate(table, y, 1) for y in (0, 1))
        can_reset = any(gate(table, 1, x) == gate(table, 0, 0) for x in (0, 1))
        assert not reversible or can_reset
        blocked += int(not can_reset)
    assert blocked == 4
    return tested, blocked


def crossed_owners():
    # Exhaust all causal owners of two disjoint pairs, the second
    # owner depending on the first bit as well as its two raw pins.
    words = [x for x in product(range(2), repeat=4) if x[1] + x[3] <= 1]
    smallest = len(words)
    for first, low, high in product(range(16), repeat=3):
        replies = Counter()
        for a, b, c, d in words:
            y = gate(first, a, b)
            replies[y, gate(high if y else low, c, d)] += 1
        assert len(replies) <= 4
        smallest = min(smallest, max(replies.values()))
    assert smallest == 3
    return len(words), smallest


if __name__ == "__main__":
    print("reversible settings and failed reset controls", reversible_owners())
    print("crossed inputs and minimum largest fiber", crossed_owners())
