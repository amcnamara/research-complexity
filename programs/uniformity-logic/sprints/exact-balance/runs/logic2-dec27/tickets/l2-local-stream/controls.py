"""Finite checks for the stream cut. No graph or universal machine is generated."""
from collections import Counter
from fractions import Fraction
from itertools import product, permutations


BLANK, ZERO, ONE, DELIM = range(4)
BIT = (ZERO, ONE)
counts = Counter()


def windows(phase, old, changed, steps, width):
    """A literal head flag and a fixed-width unary field on each buffer."""
    def slot(mark, symbol):
        return (int(mark),) + (1,) * symbol + (0,) * (width - symbol)
    # Only the old head locations are included. The first four unary positions
    # distinguish every legal field. Forget their order and tape identities.
    sites = tuple(sorted((slot(True, x)[:5], slot(d == 0, y)[:5])
                         for x, y, d in zip(old, changed, steps, strict=True)))
    return phase, sites


def charge(view):
    phase, sites = view
    total = 0
    for old, new in sites:
        assert old[0] == 1
        if new[0]:
            continue
        if phase in ("first", "write"):
            total += sum(new[1:]) == ONE
        if phase == "read":
            total -= sum(old[1:]) == ONE
    return total, int(phase == "first")


def masks(d):
    for tail in product((0, 1), repeat=d - 1):
        yield (1,) + tail


def one_move():
    seen = {}

    def check(phase, old, changed, steps, expected):
        first = int(phase == "first")
        key = windows(phase, old, changed, steps, 4)
        assert key == windows(phase, old, changed, steps, 137)
        assert key == windows(phase, old[::-1], changed[::-1], steps[::-1], 17)
        assert charge(key) == (expected, first)
        assert seen.setdefault(key, expected) == expected
        assert expected % 2 == first
        counts["valid " + phase] += 1

    for d in range(1, 6):
        blank = (BLANK,) * d
        delim = (DELIM,) * d
        right = (1,) * d
        check("start", blank, delim, right, 0)
        check("reset", delim, delim, right, 0)
        check("read", blank, blank, (0,) * d, 0)  # Finish
        for old in product(range(4), repeat=d):
            if old != delim:
                check("return", old, old, tuple(-int(x != DELIM) for x in old), 0)
        for move in masks(d):
            for new in product(*(BIT if m else (BLANK,) for m in move)):
                written = new.count(ONE)
                check("first" if written % 2 else "write", blank, new, move, written)
            for old in product((BLANK, ZERO, ONE), repeat=d):
                if any(m and x == BLANK for m, x in zip(move, old)):
                    counts["missing chosen bit"] += 1
                    continue
                ones = sum(m for m, x in zip(move, old) if x == ONE)
                if ones % 2:
                    counts["odd proposed read"] += 1
                    continue
                check("read", old, old, move, -ones)
                counts["legal reads holding a one"] += old.count(ONE) > ones
    counts["distinct short views"] = len(seen)


def asynchronous():
    # The tape zero schedule has N advances in each direction of the test.
    # Other read sets vary independently of writes, including missing symbols.
    for d, n in ((1, 4), (2, 4), (3, 3), (4, 2)):
        choices = list(masks(d))
        schedules = list(product(choices, repeat=n))
        for writer in schedules:
            options = []
            for tick, move in enumerate(writer):
                options.append([row for row in product(*(BIT if m else (BLANK,) for m in move))
                                if row.count(ONE) % 2 == int(tick == 0)])
            for output in product(*options):
                word = [tuple(x for x in col if x != BLANK) for col in zip(*output)]
                ticks = n + 1
                pos = [len(w) + 1 for w in word]
                for _ in range(ticks):
                    pos = [max(0, p - 1) for p in pos]
                assert not any(pos)
                total = sum(w.count(ONE) for w in word)
                assert total % 2 == 1
                counts["legal write histories"] += 1
                for reader in schedules:
                    pos = [0] * d  # indices after Reset, omitting delimiters
                    remainder = total
                    all_even = True
                    counts["schedule pairs with writes"] += 1
                    for move in reader:
                        at = tuple(w[p] if p < len(w) else BLANK for w, p in zip(word, pos))
                        if any(m and x == BLANK for m, x in zip(move, at)):
                            counts["overreads"] += 1
                            break
                        delta, _ = charge(windows("read", at, at, move, 6))
                        all_even &= delta % 2 == 0
                        pos = [p + m for p, m in zip(pos, move)]
                        remainder += delta
                        assert remainder == sum(w[p:].count(ONE) for w, p in zip(word, pos))
                    else:
                        if any(p != len(w) for p, w in zip(pos, word)):
                            counts["unfinished reads"] += 1
                            continue
                        assert remainder == 0 and not all_even
                        counts["complete reads hitting odd parity"] += 1
                        counts["complete with different schedules"] += writer != reader


def adverse():
    old = (ONE, ONE, ZERO, ZERO)
    even = (1, 1, 0, 0)
    odd = (1, 0, 1, 0)
    # Same old symbols and movement totals, different consumed parity.
    assert sum(even) == sum(odd)
    assert [charge(windows("read", old, old, m, 20))[0] for m in (even, odd)] == [-2, -1]
    # The same synchronized actions can also have opposite parities when
    # symbols are permuted between moving and idle positions.
    words = ((ONE, ONE, ZERO, ZERO), (ONE, ZERO, ONE, ZERO), (ZERO, ZERO, ONE, ONE))
    assert len({tuple(sorted(w)) for w in words}) == 1
    assert [charge(windows("read", w, w, even, 200))[0] for w in words] == [-2, -1, 0]
    # A change in order that preserves all short slot-prefix counts.
    assert Counter(words[0]) == Counter(words[1]) and words[0] != words[1]
    # Same complete short view, with arbitrarily different unobserved tails.
    assert windows("read", words[0], words[0], even, 4) == windows(
        "read", words[0], words[0], even, 4096)
    # Return can see ones in motion but has no charge.
    assert charge(windows("return", old, old, (-1,) * 4, 9)) == (0, 0)


def time_mixtures():
    # Full permutations supply a small exact control for ambiguous switch times.
    for size in range(2, 7):
        weights = [1] + [(-2, 0, 2)[i % 3] for i in range(size - 1)]
        matrix = [[0] * (size + 2) for _ in range(size)]
        den = 0
        for i, perm in enumerate(permutations(range(size))):
            p = 1 + i % 7
            den += p
            for t, z in enumerate(perm):
                matrix[z][t + (i % 3)] += p
            counts["mixed orders"] += 1
        matrix = [[Fraction(x, den) for x in row] for row in matrix]
        assert all(sum(row) == 1 for row in matrix)
        assert all(sum(col) <= 1 for col in zip(*matrix))
        contributions = [sum(x * w for x, w in zip(col, weights)) for col in zip(*matrix)]
        assert any(x.denominator > 1 for x in contributions)
        assert sum(contributions) == sum(weights) and sum(weights) % 2 == 1
        counts["ambiguous time matrices"] += 1


if __name__ == "__main__":
    one_move()
    asynchronous()
    adverse()
    time_mixtures()
    for key in sorted(counts):
        print(f"{key} = {counts[key]}")
