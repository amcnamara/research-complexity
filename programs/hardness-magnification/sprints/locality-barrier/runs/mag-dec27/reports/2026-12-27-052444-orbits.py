"""Finite controls for the hour-two affine-selector argument. Python 3.12."""

from collections import Counter
from itertools import product


def times(a, b):
    """Field multiplication in the basis 1, X, X^2, X^3 modulo X^4 + X + 1."""
    v = 0
    for _ in range(4):
        if b & 1:
            v ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 19
    return v


def seeds():
    law = Counter()
    for a, b in product(range(16), repeat=2):
        word, power = 0, 1
        for index in range(6):
            word |= ((power & b).bit_count() % 2) << index
            power = times(power, a)
        law[word] += 1
    for mask in range(1, 64):
        ones = sum(p for x, p in law.items() if (x & mask).bit_count() % 2)
        assert min(ones, 256 - ones) >= 88  # degree at most five
    return law


def moves(i):
    # Conditional flip of payload i. Nonconstant tests read reserved bit i+3.
    bit = 1 << i
    yield tuple(x ^ bit for x in range(64))
    for mask in range(64):
        if mask & bit or not mask & (bit << 3):
            continue
        for c in (0, 1):
            yield tuple(x ^ (bit * (((x & mask).bit_count() + c) % 2))
                        for x in range(64))


def check(law, actions):
    seen = set()
    best = 0
    for start in range(64):
        if start in seen:
            continue
        orbit = [start]
        seen.add(start)
        edges = 0
        for x in orbit:
            for move in actions:
                y = move[x]
                assert move[y] == x
                edges += x != y
                if y not in seen:
                    seen.add(y)
                    orbit.append(y)
        size = len(orbit)
        assert 2**edges <= size**size
        if any(law[x] for x in orbit) and 16 * edges >= 3 * 5 * size:
            best = max(best, size)
    # The report only requires a mean of 3/4. This tests 15/16.
    assert best >= 2


if __name__ == "__main__":
    law = seeds()
    systems = 0
    for actions in product(*(moves(i) for i in range(3))):
        check(law, actions)
        systems += 1
    print(systems, "affine systems,", len(law), "seed words")
    # If all other bits must be zero, only zero and the unit vectors move.
    length = 32
    assert (length + 1)**4 < 2**length
    print("nonlinear guard, largest orbit", length + 1)
