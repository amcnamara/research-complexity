"""Finite checks for earlier changes and read-only stretches. Python 3."""
from itertools import product


def rounding_and_skip():
    # All ordered neighboring ranks at fixed current rank t. In a run of
    # skipped pairs the first rank strictly increases, so descending order
    # computes the worst suffix over all rank sequences, without a length cap.
    counts = [0, 0, 0]
    for t in range(1, 129):
        skipped = [0] * (t + 1)
        for a in range(t, 0, -1):
            options = set()
            for c in range(t + 1):
                if c <= a:
                    counts[0] += 1
                    h = a
                elif c - a <= t - c + 1:
                    counts[1] += 1
                    h = a + (1 << (c - a - 1).bit_length())
                else:
                    counts[2] += 1
                    assert 2 * (t - c + 1) < t - a + 1
                    skipped[a] = max(skipped[a], 1 + skipped[c])
                    continue
                assert max(a, c) <= h <= t
                options.add(h)
            assert len(options) <= (t + 1).bit_length() + 2
        assert max(skipped) <= (t + 1).bit_length() - 1
    assert min(counts) > 0
    return counts


def donors():
    # Two cell tapes. A rank can be separated by any number of changes.
    # Include restorations that must break a period of constant contents.
    count = converse_failures = 0
    for edits in product(range(2), repeat=6):
        tape = [0]
        for site in edits:
            tape.append(tape[-1] ^ (1 << site))
        for h in range(7):
            for first in range(h, 7):
                for last in range(first, 7):
                    for early, late in product((1, 2, 3), repeat=2):
                        if any((tape[i] ^ tape[h]) & early
                               for i in range(h, first + 1)):
                            continue
                        if any((tape[i] ^ tape[h]) & late
                               for i in range(h, last + 1)):
                            continue
                        assert not ((tape[last] ^ tape[first]) & late)
                        count += 1
                        converse_failures += bool((tape[last] ^ tape[first]) & early)
    assert converse_failures > 0
    return count, converse_failures


def addresses():
    count = 0
    for m in range(4, 16):
        f = (m - 1).bit_length()
        b = 1 << f
        rows = 1 << (m - f)
        tags = "".join(format(i, "0%db" % (m - f)).ljust(b, "0")
                       for i in range(rows))
        assert len(tags) == 1 << m
        for value in ("0", "1"):
            word = "".join(value + tag for tag in tags)
            assert word[::2] == value * (1 << m)
            assert len({word[i:i + 2*b] for i in range(0, len(word), 2*b)}) == rows
            count += rows
    return count


if __name__ == "__main__":
    print("Neighbor rank cases", rounding_and_skip())
    print("Constant donor footprints and reverse failures", donors())
    print("Distinct aligned rows including constant data", addresses())
