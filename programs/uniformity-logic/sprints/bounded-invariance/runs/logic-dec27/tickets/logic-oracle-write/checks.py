"""Finite tests of the write-only oracle argument. No machine interpreter."""
from collections import defaultdict
from itertools import product
from math import isqrt


def choices(words, mark):
    return {a != b or a == mark for a, b in words}


def rectangles():
    payloads = range(4)
    subsets = [{v for v in payloads if mask >> v & 1} for mask in range(16)]
    detected = stable = 0
    for left, right in product(subsets, repeat=2):
        words = set(product(left, right))
        baseline = choices(words, None)
        for x in payloads:
            changes = choices(words, x) != baseline
            assert changes == (left & right == {x})
            detected += changes
            stable += not changes

    # Merging midpoints that remember different first halves destroys
    # the product. There is no singleton, yet a new yes becomes possible.
    merged = {(0, 0), (1, 1)}
    assert choices(merged, None) == {False}
    assert choices(merged, 0) == {False, True}
    # A free-writing guess sees every payload. It can detect one positive
    # payload at an otherwise empty length, as in the old construction.
    assert {a is None for a in payloads} == {False}
    assert {a == 0 for a in payloads} == {False, True}
    print(f"256 rectangles, {detected} detected and {stable} stable marks")


def generators():
    """All binary edge relations on two states, with optional idle loops.

    Independent path enumeration keeps the accumulated output for checking.
    The transitions themselves can see only the ordinary state. Split after
    the fourth emitted bit of 00 x reverse(y) where each half has two bits.
    """
    edges = list(product(range(2), "01", range(2)))
    records = mixed = 0
    for mask in range(256):
        succ = [[("", 0)], [("", 1)]]
        for index, (start, bit, end) in enumerate(edges):
            if mask >> index & 1:
                succ[start].append((bit, end))
        for initial in range(2):
            paths = {(initial, "", None)}
            for tick in range(1, 8):
                rows = defaultdict(set)
                following = set()
                for state, output, cut in paths:
                    for bit, dest in succ[state]:
                        word = output + bit
                        if not (word.startswith("00") or "00".startswith(word)):
                            continue
                        if len(word) > 6 or tick - len(word) > 1:
                            continue
                        point = (tick, dest) if bit and len(word) == 4 else cut
                        following.add((dest, word, point))
                        if len(word) == 6:
                            rows[point, dest].add((word[2:4], word[4:][::-1]))
                paths = following
                for pairs in rows.values():
                    xs = {x for x, _ in pairs}
                    ys = {y for _, y in pairs}
                    assert pairs == set(product(xs, ys))
                    records += 1
                    mixed += len(xs & ys) >= 2
    assert mixed > 0
    print(f"256 generators, {records} nonempty records, {mixed} with two or more matches")


def stack(k, b, first):
    # Encode k blocks of k bits using ordinary symbols of width at most b.
    q = (k + b - 1) // b
    widths = ([b] * (q - 1) + [k - (q - 1) * b]) * k
    assert min(widths) >= 1 and max(widths) <= b
    original = first[::-1]
    at = 0
    cells = []
    for width in widths:
        cells.append(original[at:at + width])
        at += width
    assert at == k * k
    outbound = "".join(z[::-1] for z in reversed(cells))
    returning = "".join(cells)
    assert outbound == first and returning == first[::-1]
    assert k * k <= b * len(cells) < k * k + b * k


def stacks():
    cases = 0
    for k in (1, 2, 3):
        for b in range(1, 6):
            for word in product("01", repeat=k * k):
                stack(k, b, "".join(word))
                cases += 1
    print(f"{cases} grouped stacks including one-cell blocks and partial groups")


def counts():
    # At startup and around the actual-time boundary used in the parent.
    ell = lambda t: (t + 1).bit_length()
    assert ell(0) == 1 and ell(26) ** 2 < 27 <= ell(31) ** 2
    for a, c, n in product((1, 5, 40), (1, 3, 19, 2 ** 60), range(256)):
        w = (3 * a + 4) * c
        e = (isqrt(w - 1) + 1) * ell(n)
        assert 3 * a * c * ell(n) ** 2 + 4 * ell(n) <= e * e
    controls = 0
    for k in range(16, 2049):
        assert max(k + (k - 1) ** 2 + 1, 4 * k) <= k * k - 2
        assert 4 * k * k + 1 <= 2 ** k
        for b in range(1, 65):
            # Largest n for which the unrestricted D exponent is below k.
            n = (2 * b + 1) * (k - 1) ** 2 // b
            assert b * n <= (2 * b + 1) * (k - 1) ** 2 < b * (n + 1)
            r = n - 2 * k * k
            if r >= 0:
                assert b * r <= (k - 1) ** 2
                controls += 1
    for b, r in product(range(1, 10), range(65)):
        assert sum(2 ** (b * j) for j in range(r + 1)) < 2 ** (b * r + 1)
    print(f"3072 restricted bit counts, 2033 stages, {controls} nonvacuous history bounds")


def toggled_by_replay(length, read):
    """Decide the background bit using only indexed replay and counters."""
    if length == 0 or read(0) != "0":
        return False
    start = 1
    while start < length and read(start) == "1":
        start += 1
    start += 1
    remaining = length - start
    if remaining <= 0 or remaining % 2:
        return False
    return any(read(start + j) != read(length - 1 - j)
               for j in range(remaining // 2))


def masks():
    # Generate the unequal pairs by the raw encoding, without a parser.
    limit = 12
    unequal = set()
    for i in range(limit):
        for width in range(1, (limit - i - 2) // 2 + 1):
            strings = ["".join(w) for w in product("01", repeat=width)]
            for x, y in product(strings, repeat=2):
                if x != y:
                    unequal.add("0" + "1" * i + "0" + x + y[::-1])
    total = 0
    for length in range(limit + 1):
        for word in product("01", repeat=length):
            # Replay to an index by restarting, dropping previous output.
            def read(j):
                return next(bit for pos, bit in enumerate(word) if pos == j)
            toggle = toggled_by_replay(length, read)
            assert toggle == ("".join(word) in unequal)
            for old in (False, True):
                assert (old ^ toggle) ^ toggle == old
            total += 1
    print(f"{total} replayed words, {len(unequal)} unequal pairs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions by running without -O.")
    rectangles()
    generators()
    stacks()
    counts()
    masks()
