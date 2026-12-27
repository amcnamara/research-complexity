"""Replay two kinds of local substitutions against entire recorded steps.

Finite diagnostic for a splice, not a decision machine for MCSP.
The head starts at position 0. Its local nondeterministic choices control
the moves and the pauses. Every step checks the old symbol and held input.
"""

from itertools import product
from typing import NamedTuple


class Step(NamedTuple):
    position: int
    old: int
    held: int
    move: int
    advance: int
    halt: bool


def write(old, held):
    return old ^ (held == 1)  # marker = 2


def path(bits, cut, crossing_cursor, wait):
    # Slots 0 and 1 consume three and four bits. Only the first slot
    # restores a snapshot. The second one also donates a later visit.
    work, x, j = [0, 1, 1], 0, 0
    symbols = bits + (2,)

    def take(move=0, advance=0, halt=False):
        nonlocal x, j
        step = Step(x, work[x], symbols[j], move, advance, halt)
        work[x] = write(work[x], symbols[j])
        x += move
        j += advance
        return step

    first = [take() for _ in range(2 * wait)]
    first += [take(advance=1) for _ in range(2)] + [take(1, 1)]
    snapshot = work[0]
    second = [take() for _ in range(2 * wait)]
    second += [take(advance=1) for _ in range(3)] + [take(1, 1)]
    before = [take(advance=1) for _ in range(cut - 7)]
    assert j == cut and x == 2
    after = [take(advance=1) for _ in range(crossing_cursor - cut)] + [take(-1)]
    later = [take() for _ in range(2 * wait)] + [take(-1)]
    final = [take(advance=1) for _ in range(len(bits) - j)] + [take(halt=True)]
    return first, second, before, after, later, final, snapshot


def valid(bits, steps):
    work, x, j = [0, 1, 1], 0, 0
    symbols = bits + (2,)
    for t, step in enumerate(steps):
        if (step.position, step.old, step.held) != (x, work[x], symbols[j]):
            return False
        if step.halt != (t == len(steps) - 1):
            return False
        work[x] = write(work[x], symbols[j])
        x += step.move
        j += step.advance
    return j == len(bits)


def check():
    ref = (0, 0, 1, 0, 0, 1, 1, 0, 1)
    mixtures = unequal = offset = marker = lost_snapshot = lost_held = 0
    for cut in (7, 8, 9):
        for cursor in range(cut, 10):
            a, b, left, right, c, end, snap = path(ref, cut, cursor, 0)
            assert valid(ref, a + b + left + right + c + end)
            first, second = {}, {}
            for bits in product(range(2), repeat=len(ref)):
                for wait in (0, 1):
                    for j in range(cut, 10):
                        pre, block, _, _, post, _, image = path(bits, cut, j, wait)
                        if bits[0] == ref[0] and bits[3] == ref[3]:
                            if image == snap:
                                first[bits[:3], wait] = pre
                            else:
                                assert not valid(bits[:3] + ref[3:], pre + b + left + right + c + end)
                                lost_snapshot += 1
                        if bits[3] == ref[3] and bits[7] == ref[7]:
                            if post[0].held == c[0].held:
                                second[bits[3:7], wait, j] = block, post
                            else:
                                assert not valid(ref[:3] + bits[3:7] + ref[7:],
                                                 a + block + left + right + post + end)
                                lost_held += 1

            for (u, wait1), pre in first.items():
                for (v, wait2, j), (block, post) in second.items():
                    mixed = pre + block + left + right + post + end
                    assert valid(u + v + ref[7:], mixed)
                    mixtures += 1
                    unequal += wait1 != wait2
                    offset += j != cursor
                    marker += cut == len(ref)
    results = mixtures, unequal, offset, marker, lost_snapshot, lost_held
    assert min(results) > 0
    print("mixtures, unequal waits, shifted cursors, marker cuts,",
          "snapshot and held-letter failures", results)


if __name__ == "__main__":
    check()
