"""Exact finite checks for range.md. Run with python3 -B checks.py."""
from itertools import product


def residual(n, m, blocks, b):
    # R = m^(19/20). Use 20th powers to avoid rounding.
    assert n**11 == m**10 and n >= 40
    assert blocks * b <= m and (2 * b)**20 < m**19
    assert m**38 * 2**20 <= (b * m)**20  # R^2 <= bm/2
    assert 20 * (n - 2) >= 19 * n
    weights = [2**j for j in reversed(range(blocks))]
    for j, weight in enumerate(weights[:-1]):
        first = b * sum(weights[j:])
        last = weight + b * sum(weights[j + 1:])
        # Within a block the denominator decreases monotonically.
        assert 2 * b * weight > first >= last
        assert b * weight <= 2 * last
    count = (blocks - 1) * b
    assert count**20 > 2**20 * m**19
    return count


def chain():
    for n in range(1, 9):
        for cut in range(n + 1):
            word = (True,) * cut + (False,) * (n - cut)
            violations = [not word[0]]
            violations += [a and not b for a, b in zip(word, word[1:])]
            violations += [word[-1]]
            assert sum(violations) == 1 and violations[cut]


def triangles():
    # Every nested 3 by 3 neighborhood matrix. The second child
    # contains the complement of the first, including in an overlap.
    count = 0
    for masks in product(range(8), repeat=3):
        rows = sorted(masks, key=int.bit_count)
        if any(a & ~b for a, b in zip(rows, rows[1:])):
            continue
        if rows[1].bit_count() >= 2:
            assert (rows[1] & rows[2]).bit_count() >= 2
        else:
            assert (7 ^ (rows[0] | rows[1])).bit_count() >= 2
        count += 1
    return count


def compression():
    # One possibly different pattern on a subset of the cells read
    # by each of four rows. Cell numbering is i * 2 + address.
    options = []
    for a, b in product(range(2), repeat=2):
        patterns = []
        for signs in product((None, 0, 1), repeat=2):
            fixed = [(i, bit) for i, bit in zip((a, b + 2), signs)
                     if bit is not None]
            signed = {y for y in range(16)
                      if all(y >> i & 1 == bit for i, bit in fixed)}
            ones = {y for y in range(16) if all(y >> i & 1 for i, _ in fixed)}
            patterns.append((signed, ones))
        options.append(patterns)
    count = 0
    for family in product(*options):
        before, after = zip(*family)
        assert len(set.union(*before)) >= len(set.union(*after))
        count += 1
    return count


if __name__ == "__main__":
    assert residual(2**60, 2**66, 18, 2**61) > 2**65
    for j in range(1, 5):
        residual(2**(200*j), 2**(220*j), 10, 2**(209*j - 2))
    chain()
    print("5 residual examples, 44 chain prefixes,", triangles(),
          "triangle masks,", compression(), "families of cylinders")
