"""After disclosure, exhaust a reduced version of the two-sided construction."""

from collections import Counter
from functools import cache
from itertools import combinations, product

from tests import CELLS, MASK, SEEDS, WORDS, code


def symbols(pair):
    """Four linear maps from four bits to two. Any two determine the pair."""
    a, b = pair & 3, pair >> 2
    return a, b, a ^ b, a ^ (0, 2, 3, 1)[b]


def inverse(i, j):
    table = {(symbols(x)[i], symbols(x)[j]): x for x in range(16)}
    assert len(table) == 16
    return table


PAIRS = {ij: inverse(*ij) for ij in combinations(CELLS, 2)}


@cache
def signature(raw):
    masks = [(raw >> (4*i)) & 15 for i in CELLS]
    data = [m.bit_length()-1 for m in masks]
    a = sum(1 << b for b in range(2) if masks[2*b] and masks[2*b+1])
    d = sum(1 << b for b in range(2) if masks[2*b] or masks[2*b+1])
    count = raw.bit_count()
    duplicate = any(m.bit_count() > 1 for m in masks)
    possible = frozenset() if duplicate else frozenset(
        table[data[i], data[j]] for (i, j), table in PAIRS.items() if masks[i] and masks[j]
    )
    return count, a, d, duplicate, possible


def clips(left, right, f, p):
    high = left[0] + right[0] >= 2*p
    low_value = f[left[1]] or f[right[1]]
    lower = high or low_value or left[1].bit_count() >= p or right[1].bit_count() >= p
    override = left[3] or right[3] or (
        f[left[2]] and left[2].bit_count() >= p) or (
        f[right[2]] and right[2].bit_count() >= p)
    if high and not override:
        for a in left[4]:
            for b in right[4]:
                x, y = (a ^ b) & 3, (a ^ b) >> 2
                if f[x] or f[y] or left[2] & ~x or right[2] & ~y:
                    override = True
                    break
            if override:
                break
    upper = high and override
    bit = low_value or upper
    assert (lower, upper) == (bit or high, bit and high)
    assert bit == (upper or (lower and not high))
    return bit + 2 * lower + 4 * upper


def project(x, pair):
    return sum(1 << (4*i + symbol) for i, symbol in enumerate(symbols(pair)) if x >> (i//2) & 1)


def exhaustive():
    raw = range(MASK+1)
    kinds = list(dict.fromkeys(map(signature, raw)))
    index = {kind: i for i, kind in enumerate(kinds)}
    ids = [index[signature(x)] for x in raw]
    arcs = {(ids[x], ids[x | (1 << b)]) for x in raw for b in range(16) if not x >> b & 1}
    joins = 0
    for f, p in product(SEEDS, (1, 2)):
        table = [bytes(clips(l, r, f, p) for r in kinds) for l in kinds]
        # Convert whole rows and columns of bytes to integers. In each byte
        # three occupied positions separately track the bit and its two clips.
        for axis in (table, map(bytes, zip(*table))):
            lines = [int.from_bytes(row, 'little') for row in axis]
            for lo, hi in arcs:
                assert lines[lo] & ~lines[hi] == 0
        for x, u in product(WORDS, range(16)):
            i = ids[project(x, u)]
            assert table[i][0] & 1 == table[0][i] & 1 == f[x]
            for y in WORDS:
                if f[x] or f[y]:
                    continue
                j = ids[project(y, u ^ (x + 4*y))]
                assert table[i][j] & 1 == 0
                joins += 1
    print("pair classes, directed cover images, output triples, false joins",
          len(kinds), len(arcs), len(kinds)**2 * len(SEEDS)*2, joins)


def independent(law):
    left, right = Counter(), Counter()
    for (a, b), count in law.items():
        left[a] += count
        right[b] += count
    return all(law[a, b] * law.total() == left[a] * right[b] for a, b in product(left, right))


def path():
    # A path with two nonadjacent ends, both incident to the center.
    # Use the two maximal rejections of AND. Each end sees the center
    # in the translated part for the two-sided construction.
    coupled, direct = Counter(), Counter()
    for y in (1, 2):
        conditioned = Counter()
        for x, z in product((1, 2), repeat=2):
            conditioned[code(0, x, y), code(0, z, y)] += 1
            for u, v in product(range(16), repeat=2):
                coupled[project(x, u ^ (y+4*x)), project(z, v ^ (y+4*z))] += 1
        assert independent(conditioned)
        direct.update(conditioned)
    assert independent(coupled)
    assert not independent(direct)
    print("path draws with separate labels, direct draws", coupled.total(), direct.total())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    exhaustive()
    path()
