"""Small finite checks for biased forbidden patterns and sampled bases."""

from itertools import product
from math import prod
from random import Random


def span(cols):
    space = {0}
    for v in cols:
        space |= {u ^ v for u in space}
    return space


def profiles():
    # Unordered layers of possible point weights. A shift allows all
    # choices of the independent forbidden tuples simultaneously.
    n = 4
    inputs = range(1 << n)
    hist = [x.bit_count() for x in inputs]
    tests = equal = comparisons = 0
    for shape in [(3, 12), (1, 6, 8)]:
        avoid = [z for z in inputs if all((z & block) != block for block in shape)]
        levels = [sum(hist[z] <= d for z in avoid) for d in range(n + 1)]
        mass = sum(3 ** (n - hist[z]) for z in avoid)
        assert mass == prod(
            4 ** b.bit_count() - 1 for b in shape)
        for cols in product(range(1, 16), repeat=4):
            if len(span(cols)) != 16:
                continue
            # Compute each inverse, then pull the shifted allowed points back.
            inv = [0] * 16
            seq = [0]
            for v in cols:
                seq += [x ^ v for x in seq]
            for x, y in enumerate(seq):
                inv[y] = x
            for shift in inputs:
                weights = [hist[inv[y ^ shift]] for y in avoid]
                tests += 1
                for d, level in enumerate(levels):
                    assert sum(w <= d for w in weights) <= level
                    comparisons += 1
                actual = sum(3 ** (n - w) for w in weights)
                assert actual <= mass
                equal += actual == mass
    return tests, equal, comparisons


def bases(cols, rounds):
    blocks, used = [], set()
    for _ in range(rounds):
        block, rows = [], {0}
        for i, a in enumerate(cols):
            if i in used or a in rows:
                continue
            block.append(i)
            used.add(i)
            rows |= {b ^ a for b in rows}
        blocks.append(block)
    return blocks, used


def masks():
    rng = Random(20261226)
    checked = deficient = strict = 0
    for _ in range(24):
        cols = [rng.randrange(1, 8) for _ in range(9)]
        blocks, used = bases(cols, 2)
        outside = span(a for i, a in enumerate(cols) if i not in used)
        erase = {rng.randrange(9)}
        for mask in range(1 << 9):
            live = {i for i in used if mask >> i & 1}
            known = {0}
            scanned = successes = 0
            for block in blocks:
                assert outside <= span(cols[i] for i in block)
                for i in block:
                    if cols[i] in known:
                        continue
                    scanned += 1
                    if i in live:
                        known |= {a ^ cols[i] for a in known}
                        successes += 1
            assert len(known) == 1 << successes
            assert known == span(cols[i] for i in live)
            small = span(cols[i] for i in live - erase)
            both = {x ^ y for x in small for y in outside}
            large = {x ^ y for x in known for y in outside}
            deficit = (len(large) // len(known)).bit_length() - 1
            assert scanned >= len(blocks) * deficit
            assert len(both) <= len(small) << (deficit + len(erase & used))
            hit = lambda z: bool(z & 1 and z & 6)
            for off in range(8):
                a = sum(hit(z ^ off) for z in small)
                b = sum(hit(z ^ off) for z in both)
                assert a <= b
                strict += a < b
            deficient += deficit > 0
            checked += 1
    return checked, deficient, strict


if __name__ == "__main__":
    print("affine block systems, sharp biased bounds, layer comparisons:", *profiles())
    print("masks, positive deficits, strict hit comparisons:", *masks())
