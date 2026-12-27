"""Finite checks for the parity-selected address task. Standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def answer(v, pair):
    return (v >> pair[v.bit_count() % 2]) & 1


def four_entries():
    """Group by actual restrictions of each of the 16 tables, including parity."""
    pairs = list(product(range(4), repeat=2))
    rows = [sum(answer(v, pair) << j for j, pair in enumerate(pairs)) for v in range(16)]
    peaks = Counter()
    profiles = set()
    for mask in range(1, 1 << 16):
        counts = Counter((row & mask, v.bit_count() % 2) for v, row in enumerate(rows))
        profile = tuple(sorted((counts[f, 0], counts[f, 1], f in (0, mask))
                               for f in {row & mask for row in rows}))
        size = mask.bit_count()
        peaks[len(profile)] = max(peaks[len(profile)], size)
        profiles.add((size, profile))
    # Largest reader cells at observer caps 1, 2, 3, respectively.
    limits = [max(area for n, area in peaks.items() if n <= 2**q) for q in (1, 2, 3)]
    assert limits == [1, 2, 4]
    print(f"h=4: {2**16 - 1} nonempty sets, {len(profiles)} profiles, "
          f"max fixed cell sizes at q=1,2,3: {limits}")

    # Exhaust even a relaxation of the no-late rectangle test at q=2.
    # Here the second term has coefficient 1 instead of K/3 in (5).
    equality = set()
    checked = 0
    for area, profile in profiles:
        for n in range(1, 5):
            for chosen in combinations(profile, n):
                even, odd, constant = zip(*chosen)
                # Largest parity-balanced subset supported on those labels.
                size = 2 * min(sum(even), sum(odd))
                if not size:
                    continue
                cost = Fraction(4 * n, size) + Fraction(4, area)
                assert cost >= 2
                if cost == 2:
                    equality.add((area, n, size, all(constant)))
                checked += 1
    assert equality == {(4, 1, 4, True), (4, 2, 8, True)}
    print(f"h=4: {checked} balanced profile tests, "
          f"tight (area, labels, tables, constant): {sorted(equality)}")


def four_pairs():
    """All minimal witnesses after arbitrary supplier and hint cells at h=8."""
    # Bit v of a column says whether the answer for table v is one.
    columns = [sum(answer(v, pair) << v for v in range(256))
               for pair in product(range(8), repeat=2)]
    seen = Counter()
    for group in combinations(columns, 4):
        blocks = [(1 << 256) - 1]
        for col in group:
            blocks = [child for b in blocks for child in (b & col, b & ~col) if child]
        seen[len(blocks)] += 1
    assert min(seen) == 6 and sum(seen.values()) == comb(64, 4)
    print(f"h=8: {sum(seen.values())} four-pair sets, "
          f"histogram of answer counts: {sorted(seen.items())}")


def construction(n, d, s, r, tables):
    """Compute messages, then decode with no direct table access at the reader."""
    h = 1 << n
    e = s - r
    length = 1 << (n - d - e // 2 - r)
    tested = 0
    for table in tables:
        c = table.bit_count() % 2
        for pair in product(range(h), repeat=2):
            # Use the two fields of the named supplier row only.
            supply = tuple(i >> (n - d) for i in pair)
            hint = tuple((i >> (n - d - e // 2)) % (1 << (e // 2)) for i in pair)
            reply = (pair[c] // length) % (1 << r)
            block = ((supply[c] << (e // 2)) + hint[c]) * (1 << r) + reply
            data = (table >> (block * length)) % (1 << length)
            decoded = (data >> (pair[c] % length)) & 1
            assert decoded == answer(table, pair)
            tested += 1
    print(f"h={h}, d={d}, s={s}, r={r}: q={1 + length}, "
          f"{tested} table/pair tests")


if __name__ == "__main__":
    four_entries()
    four_pairs()
    for power, high in [(2, 0), (3, 0), (3, 1)]:
        for late in [0, 2]:
            construction(power, high, 2, late, range(1 << (1 << power)))
    for late in [0, 2, 4]:
        construction(5, 1, 4, late, [0, (1 << 32) - 1, 0x99999999, 0x9A5326C7]
                     + [1 << j for j in range(32)])
