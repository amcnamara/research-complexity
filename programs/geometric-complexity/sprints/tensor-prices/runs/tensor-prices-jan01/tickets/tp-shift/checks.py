"""Finite checks of the switching identity and the independent recurrence."""
from itertools import product
from math import prod


def check_block(pairs, numerator, denominator):
    # Entries A_i, B_i. Clear the common denominator raised to the block size.
    k = len(pairs)
    assert 0 <= k * numerator <= denominator
    assert all(0 <= b <= a for a, b in pairs)
    total = 0
    children = set()
    for mask in range(1 << k):
        if mask.bit_count() % 2:
            continue
        first = mask.bit_length()
        weight = denominator - (k - first) * numerator
        assert weight >= 0
        # Scale each slot by denominator, except at B positions
        # where epsilon supplies the numerator. One common factor
        # of denominator divides both sides of the grouped identity.
        slots = [b * numerator if mask >> i & 1 else a * denominator
                 for i, (a, b) in enumerate(pairs)]
        total += weight * prod(slots)
        for i in range(first, k):
            odd = mask | 1 << i
            assert odd not in children
            children.add(odd)
            a, b = pairs[i]
            total += numerator * (a - b) * denominator * prod(slots[:i] + slots[i+1:])
    assert len(children) == 1 << (k - 1)
    target = prod(a * denominator - b * numerator for a, b in pairs)
    assert total == denominator * target

    # F,G in the recurrence are multiplied by denominator^j.
    f = g = 0
    p = 1
    for j, (a, b) in enumerate(pairs):
        reserve = p - j * numerator * p // denominator
        f, g = (denominator * a * f + numerator * (b * g + (a - b) * p),
                denominator * a * g + numerator * b * (f + reserve))
        p *= denominator * a
        assert min(f, g) >= 0
        assert f + g == (j + 1) * numerator * p // denominator
    assert target == p - g == f + (denominator - k * numerator) * (p // denominator)


if __name__ == "__main__":
    count = 0
    for length in range(1, 7):
        for entries in product([(0, 0), (1, 0), (1, 1), (4, 1), (3, 2)], repeat=length):
            for num, den in [(1, length), (3, 7 * length), (1, 2**120)]:
                check_block(entries, num, den)
                count += 1
    print(f"Both identities passed on {count} exact blocks")
    # The empty parent's weight becomes negative just above the allowed range.
    assert 100 - 3 * 34 < 0
    # Full-support perturbation det(J + delta I) in dimension 2.
    d = 2**120
    assert (d+1)**2 - d**2 > 0
