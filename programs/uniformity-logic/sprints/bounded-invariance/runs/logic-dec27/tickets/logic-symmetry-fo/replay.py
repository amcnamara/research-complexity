"""Specified examples and deliberate corruptions for machine.py.

No search over machines, computation branches, graphs or orders.
"""

from copy import deepcopy

from geometry import check_text, model, swap
from machine import History, Machine, Step


def binary(x, width):
    assert 0 <= x < 2**width
    return [(x >> j) & 1 for j in range(width)]


zero = (0, 0)
outward = (-1, 1)
example = Machine(2, 3, 0, (2,), (
    Step(0, zero, (1, 2), outward, 1),
    Step(1, zero, (2, 1), (1, -1), 2),
    Step(0, zero, (1, 2), outward, 3),
    Step(3, zero, (2, 1), (1, 0), 2),
))


def supplied(other=False, radius=2):
    # Tape positions are relative to the origin. Each row gives the tag,
    # nonblank symbols on tapes A and B, then the two head positions.
    given = [
        (2 if other else 0, {}, {}, 0, 0),
        (3 if other else 1, {0: 1}, {0: 2}, -1, 1),
        (4, {-1: 2, 0: 1}, {0: 2, 1: 1}, 0, 1 if other else 0),
    ]
    words = []
    for i, (tag, a, b, x, y) in enumerate(given):
        words.append([
            [j == 0, j == -i, j == i] + binary(a.get(j, 0), 2) + [j == x]
            + binary(b.get(j, 0), 2) + [j == y] + binary(tag, 3)
            for j in range(-radius, radius+1)
        ])
    return words


def check():
    # One STOP and no transitions. Change only the state information.
    word = [[[1, 1, 1, 0, 1, 0]]]
    n, edges = model(word)
    for accept, expected in [((0,), set()), ((1,), {"initial state"}), ((), None)]:
        start = History(Machine(1, 1, 0, accept, ()))
        failed = start.violations(n, edges)
        assert n == start.size(0)
        if expected is None:
            assert "valid tag" in failed
        else:
            assert failed == expected
        assert start.violations(n, swap(edges))

    hist = History(example)

    def check_model(words, failure=None, wraps=None):
        n, e = model(words, wraps)
        failed = hist.violations(n, e)
        if failure is None:
            assert not failed and n == hist.size(2) > hist.size(1)
            assert "cover" in hist.violations(n, swap(e))
        elif isinstance(failure, set):
            assert failed == failure, (failure, failed)
        else:
            assert failure in failed, (failure, failed)
        return n

    first, second = supplied(), supplied(True)
    n = check_model(first)
    check_model(second)
    # A true two-step computation on a path plus a cycle. Removing the
    # wrap equation would be enough to admit this off-path structure.
    check_model(first, {"wrap"}, (2, 1))
    # Same tape data at time one, but the outgoing state must match.
    check_model([first[0], second[1], second[2]], {"state link"})
    mixed = deepcopy(first)
    mixed[0][-1] = second[0][-1]
    check_model(mixed, "one tag per row")
    for r in (1, 3):
        check_model(supplied(radius=r), "arrival")

    changes = [
        (0, 2, 3, "blank"),                 # top tape already written
        (0, 2, 0, "origin"),                # no origin
        (1, 1, 0, "origin column"),         # extra origin
        (1, 1, 1, "advance markers"),       # west mark disappears
        (1, 1, 3, "read"),                  # read wrong tuple
        (1, 2, 3, "write"),                 # suppress first write
        (2, 0, 3, "copy"),                  # spurious write far from heads
        (2, 0, 5, "next head"),             # clone the first head
        (2, 2, 8, "next head"),             # lose the second head
        (2, 2, 4, "valid symbol"),          # 1 to 3
        (1, 2, 11, "valid tag"),            # 1 to 5
        (2, 2, 11, "stop"),                 # STOP to ordinary step
    ]
    for row, col, bit, label in changes:
        bad = deepcopy(first)
        bad[row][col][bit] ^= 1
        check_model(bad, label)
    print(f"Zero steps, two branches of size {n}, swapped orders, cycle, splice,")
    print(f"mixed tag, two wrong widths and {len(changes)} one-bit corruptions checked.")
    print(f"History text checked, {check_text(hist)} characters")


if __name__ == "__main__":
    check()
