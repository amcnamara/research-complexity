"""Finite coding, spacing and vote tests for the prefix estimates. No graph input."""

from bisect import bisect_right
from itertools import product

from controls import size


def field(w):
    return "1" * len(w) + "0" + w


def read(bits):
    length = bits.index("0")
    start = length + 1
    assert len(bits) >= start + length
    return bits[start:start + length], bits[start + length:]


def triple(e, a, w):
    return field(e) + "1" * a + "0" + field(bin(len(w) + 1)[2:]) + w


def unpack(y):
    e, rest = read(y)
    a = rest.index("0")
    length, w = read(rest[a + 1:])
    assert length == bin(len(w) + 1)[2:]
    return e, a, w


def block(e, k, x, ell):
    """Choose maximal free width, then use at most two extra deadline bits."""
    floor = k * (len(x) + 1)
    r = 2
    while len(triple(e, floor, field(x) + "0" * (r + 1))) <= ell:
        r += 1
    w = field(x) + "0" * r
    slack = ell - len(triple(e, floor, w))
    assert 0 <= slack <= 2
    return int("1" + triple(e, floor + slack, w), 2), r, slack


def check_codes():
    count, slacks = 0, set()
    # The description is a sample bit string, without a machine interpretation.
    e, k = "010", 3
    for m in range(6):
        for xs in product("01", repeat=m):
            x = "".join(xs)
            first = len(triple(e, k * (m + 1), field(x) + "00"))
            for ell in range(first, first + 12):
                a, r, slack = block(e, k, x, ell)
                slacks.add(slack)
                assert (1 << ell) <= a < a + (1 << r) <= 2 << ell
                assert a % (1 << r) == 0
                for j in range(a, a + (1 << r)):
                    desc, deadline, word = unpack(bin(j)[3:])
                    seed, suffix = read(word)
                    assert (desc, deadline, seed) == (e, k * (m + 1) + slack, x)
                    assert len(suffix) == r and int(suffix, 2) == j - a
                    count += 1
    assert slacks == {0, 1, 2}
    return count


def check_pairs():
    entries = 0
    for c, d, ell in product((1, 6), (1, 2, 4), range(3, 7)):
        j0 = 1 << ell
        g = j0 ** (2 * d - 1)
        ticks = [size(i, c, d) for i in range(2 * j0 + 1)]
        assert all(ticks[j + 1] - ticks[j] >= g for j in range(j0, 2 * j0))
        for r in range(2, ell + 1):
            q = 1 << (r - 2)
            a = 2 * j0 - 4 * q  # last possible block
            for b in (0, 1):
                # Add a tick on either side so an offset crossing the block is visible.
                hits = [ticks[a - 1]] + ticks[a:a + 4 * q] * b + [ticks[a + 4 * q]]
                seen = set()
                for i in range(2 * q):
                    for t in {0, 1, g // 2, g - 1}:
                        left = ticks[a + i] + t
                        right = ticks[a + i + 2 * q] + t
                        assert right < ticks[2 * j0]
                        assert bisect_right(hits, right) - bisect_right(hits, left) == 2 * q * b
                        assert left not in seen and right not in seen and left < right
                        seen.update((left, right))
                        entries += 1
    return entries


def check_loss():
    count = 0
    for q in range(1, 9):
        for b, x, y in product((0, 1), range(-2*q, 2*q + 1), range(-2*q, 2*q + 1)):
            # Signed offsets from the true left and right values.
            vote = 2 * q * b + y - x >= q
            if vote != b:
                assert 2 * max(abs(x), abs(y)) >= q
            count += 1
    # q=2 and label zero. Splitting errors (-1,+1) gives a false positive.
    # The four entries here are the pairs at q=2 and G=1.
    for b, offsets in product((0, 1), product(range(-2, 3), repeat=8)):
        votes = sum(4 * b + y - x >= 2 for x, y in zip(offsets[:4], offsets[4:]))
        if (votes >= 2) != b:
            assert sum(abs(e) >= 1 for e in offsets) >= 2
        count += 1
    return count


if __name__ == "__main__":
    print("Parsed indices", check_codes())
    print("Gap pairs", check_pairs())
    print("Signed error cases", check_loss())
