"""Small control for simultaneous codes on different sets of data wires."""
from itertools import product
from functools import reduce
from operator import xor


def test():
    # Each three-bit data set supplies eight distinct representatives.
    # The other input bits may be pinned arbitrarily for each placement.
    n, c = 6, 4
    layouts = ((0, 1, 2), (3, 4, 5), (1, 2, 3))
    palettes = [[sum(1 << i for i, b in zip(layout, data) if b)
                 for data in product(range(2), repeat=3)] for layout in layouts]
    fillers = [[i for i in range(1 << n) if not i & max(palette)]
               for palette in palettes]
    moments = [[[0, 0, 0] for _ in range(c)] for _ in palettes]
    total = good = shifts = 0
    codes = set(range(c))
    for columns in product(range(c), repeat=n+1):
        def color(x):
            return reduce(xor, (a for i, a in enumerate(columns[:n]) if (x >> i) & 1),
                          columns[n])

        total += 1
        ok = True
        for palette, table in zip(palettes, moments):
            row = [color(x) for x in palette]
            for value in codes:
                hits = row.count(value)
                table[value][0] += hits
                table[value][1] += hits*hits
                table[value][2] += not hits
            ok &= set(row) == codes
        if ok:
            good += 1
            for palette, pins in zip(palettes, fillers):
                for pin in pins:
                    assert {color(x | pin) for x in palette} == codes
                    shifts += 1
    for palette, table in zip(palettes, moments):
        length = len(palette)
        for first, second, missing in table:
            assert first*c == total*length
            assert second*c*c == total*length*(c+length-1)
            assert missing*length <= total*(c-1)
    assert 0 < good < total
    return total, good, shifts


if __name__ == '__main__':
    print('assignments, joint codes, translations', *test())
