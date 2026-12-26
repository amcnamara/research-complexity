"""Replay the extra-NOT margin using abstract transcript bits and seed cuts."""
from itertools import product


def test_slots():
    count = 0
    for m in range(1, 129):
        for t in range(1, 65):
            for q in range(1, 13):
                spare = 1 << (q - 1)
                d = (m - 1) // (spare // t + 1)
                assert t * ((m - 1) // (d + 1)) <= spare
                assert not d or t * ((m - 1) // d) > spare
                assert d * spare < t * m
                count += 1
    return count


def history(h, y, q, target, tail):
    # After a wrong substitution allow an arbitrary later pattern.
    pairs = []
    prefix = 0
    faithful = True
    for j in reversed(range(q - 1)):
        p = ((h if faithful else tail) >> j) & 1
        z = int(y + prefix + (1 << j) > target)
        pairs.append((p, z))
        faithful &= p != z
        prefix += p << j
    out = int(y + prefix >= target)
    for p, z in reversed(pairs):
        out = (p & z) | ((p | z) & out)
    return out, faithful, prefix


def test_history():
    count = 0
    for q in range(1, 7):
        spare = 1 << (q - 1)
        for y, h, tail in product(range(spare + 1), range(spare), range(spare)):
            rank = 0
            for j in reversed(range(q)):
                trial = rank + (1 << j)
                bit, _, _ = history(h, y, q, trial, tail)
                rank += bit << j
            assert rank == y + h
            _, faithful, prefix = history(h, y, q, rank, tail)
            assert faithful and rank - prefix == y
            count += 1
    return count


def test_reverse():
    count = 0
    for n in range(13):
        for word in product(range(2), repeat=n):
            # Short fixed network for the local inversion identity.
            wires = list(word)
            tape = []
            for end in reversed(range(1, n)):
                for i in range(end):
                    x, y = wires[i:i+2]
                    tape.append((i, x, y))
                    wires[i:i+2] = [x | y, x & y]
            inv = [int(i >= sum(word)) for i in range(n)]
            for i, x, y in reversed(tape):
                hi, lo = inv[i:i+2]
                inv[i:i+2] = [hi | (y & lo), hi | (x & lo)]
            assert inv == [1-x for x in word]
            count += 1
    return count


if __name__ == "__main__":
    print("margins, adaptive histories, reversed lists",
          test_slots(), test_history(), test_reverse())
