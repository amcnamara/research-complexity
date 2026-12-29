"""Exhaust all side trees up to size five and all paths of total side size up to five."""
from functools import lru_cache
from itertools import product

# Truth tables in row order 00,01,10,11, low bit first.
tables = range(16)


def gate(code, x, y):
    return code >> (2*x+y) & 1


@lru_cache(None)
def trees(n):
    if n == 1:
        return {(0, 1), (1, 0), (1, 1), (0, 0)}
    return {tuple(gate(code, x, y) for x in a for y in b)
            for m in range(1, n)
            for a in trees(m)
            for b in trees(n-m)
            for code in tables}


@lru_cache(None)
def paths(n):
    # A unary map is encoded by the pair of bits for initial 0 and initial 1.
    # Initial arbitrary unary preprocessing and arbitrary final table include
    # all constant side steps. Variable order may be renamed.
    if n == 0:
        return {(x,) for x in range(4)}
    return {tuple(gate(code, f & 1, y) + 2*gate(code, f >> 1, y)
                  for f in a for y in b)
            for m in range(n)
            for a in paths(m)
            for b in trees(n-m)
            for code in tables}


def varying(words):
    # Each bit position differs somewhere iff it differs from the first
    # word at least once. Here a set of words is itself a bit mask.
    first = (words & -words).bit_length()-1
    diff = 0
    while words:
        diff |= ((words & -words).bit_length()-1) ^ first
        words &= words-1
    return diff.bit_count()


def run(n):
    for v in trees(n):
        for target in (0, 1):
            fiber = sum((value == target) << i for i, value in enumerate(v))
            if fiber:
                assert 1 << varying(fiber) <= fiber.bit_count()**2
    cases = 0
    for path in paths(n):
        fibers = [sum(((f >> a & 1) == b) << i for i, f in enumerate(path))
                  for a, b in product(range(2), repeat=2)]
        for selected in range(1, 16):
            allowed = [fibers[i] for i in range(4) if selected >> i & 1]
            if not all(allowed):
                continue
            cases += 1
            t = max(word.bit_count() for word in allowed)
            union = 0
            for word in allowed:
                union |= word
            assert 1 << varying(union) <= (2*t)**2
            if selected in (6, 9) and allowed[0] & allowed[1] == 0:
                # With disjoint permutation fibers the union consists
                # of precisely the constant transformations.
                assert union == sum((f in (0, 3)) << i for i, f in enumerate(path))
    print("width", n, "trees", len(trees(n)), "paths", len(paths(n)), "boundary cases", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for width in range(1, 6):
        run(width)
