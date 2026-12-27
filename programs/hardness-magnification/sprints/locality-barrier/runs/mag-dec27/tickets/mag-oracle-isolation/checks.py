"""Finite tests for point indicator degree. Run with python3 -B checks.py."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, log2


def isolation(n, words, targets=None):
    """Span all squarefree monomial evaluations by degree, one fiber at a time."""
    basis = {}
    coordinate = [
        sum(1 << j for j, word in enumerate(words) if word >> i & 1)
        for i in range(n)
    ]
    units = {x: 1 << j for j, x in enumerate(words) if targets is None or x in targets}
    result = {}

    def remainder(value):
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                break
            value ^= basis[pivot]
        return value

    for degree in range(n + 1):
        for indices in combinations(range(n), degree):
            value = (1 << len(words)) - 1
            for i in indices:
                value &= coordinate[i]
            value = remainder(value)
            if value:
                basis[value.bit_length() - 1] = value
        for x in list(units):
            if not remainder(units[x]):
                result[x] = degree
                del units[x]
        if not units:
            return result
    raise AssertionError("point indicator missing at full degree")


def fibers(n, key):
    classes = defaultdict(list)
    for x in range(1 << n):
        classes[key(x)].append(x)
    return classes


def degrees(n, classes):
    return {x: d for words in classes.values() for x, d in isolation(n, words).items()}


def grid(rows, columns, copies=1):
    vertices = [0] * (rows + columns)
    for i, j in product(range(rows), range(columns)):
        mask = ((1 << copies) - 1) << ((columns * i + j) * copies)
        vertices[i] |= mask
        vertices[rows + j] |= mask
    return vertices


def histogram(values):
    return dict(sorted(Counter(values).items()))


def residues():
    # Cubic roots represented by 1, u, 1+u with u^2 = 1+u. Addition is XOR.
    # Verify the residue delta expansion for every difference, then all masks.
    characters = list(product(range(3), repeat=4))
    for delta in characters:
        total = 0
        for row in characters:
            total ^= (1, 2, 3)[sum(a * b for a, b in zip(delta, row)) % 3]
        assert total == int(not any(delta))
    vertices = grid(2, 2, 3)
    for row in characters:
        exponents = [sum(r for r, v in zip(row, vertices) if v >> i & 1) % 3
                     for i in range(12)]
        assert sum(power == i % 3 for i, power in enumerate(exponents)) == 4

    def key(x):
        return tuple((x & mask).bit_count() % 3 for mask in vertices)

    classes = fibers(12, key)
    raw = degrees(12, classes)
    refined = degrees(12, fibers(12, lambda x: (key(x), (x & 0x951).bit_count() % 2)))
    assert len(raw) == len(refined) == 4096
    assert min(raw.values()) >= 4
    assert all(raw[x] - 1 <= refined[x] <= raw[x] for x in raw)
    print("residue fibers", len(classes), "degrees", histogram(raw.values()),
          "parity losses", histogram(raw[x] - refined[x] for x in raw))

    sharp = {}
    for k in range(3):
        n = 3 * (1 << k) - 1
        words = [x for x in range(1 << n) if x.bit_count() % 3 == 0]
        sharp[n] = isolation(n, words, {0})[0]
        assert sharp[n] == (1 << k) - 1
        assert all((x.bit_count() % (1 << k) == 0) == (x == 0) for x in words)
    print("zero point in one residue part", sharp)


def interpolation():
    tested = 0
    for n in range(1, 14):
        for d in range(3, 12, 2):
            words = [x for x in range(1 << n) if x.bit_count() % d == 0]
            assert isolation(n, words, {0})[0] == n // d
            tested += 1
    print("odd residue zero prices", tested)
    # The same proposed formula must fail without oddness, for instance
    # at length four with one parity equation (a dimension-three flat).
    assert isolation(4, [x for x in range(16) if x.bit_count() % 2 == 0], {0})[0] == 3
    matrices = 0
    for d in range(3, 32, 2):
        for k in range(32):
            pivots = {}
            for j in range(k + 1):
                row = sum((comb(d * j, i) % 2) << i for i in range(k + 1))
                while row and row.bit_length() in pivots:
                    row ^= pivots[row.bit_length()]
                assert row
                pivots[row.bit_length()] = row
            matrices += 1
    print("odd-step invertible coefficient matrices", matrices)


def counts():
    for rows, cols in [(2, 4), (3, 3)]:
        n = rows * cols
        vertices = grid(rows, cols)
        classes = fibers(n, lambda x: tuple((v & x).bit_count() for v in vertices))
        prices = degrees(n, classes)
        packed = []
        for words in classes.values():
            for x in words:
                # Enumerate every union of disjoint nonempty balanced switches.
                # Each union is again balanced, hence stays in these words.
                best = {0: 0}
                for mask in sorted(x ^ y for y in words if x != y):
                    for union, d in list(best.items()):
                        if not union & mask:
                            z = union | mask
                            assert x ^ z in words
                            best[z] = max(best.get(z, 0), d + 1)
                packed.append(max(best.values()))
                assert prices[x] >= packed[-1]
        print("count grid", (rows, cols), "packings", histogram(packed),
              "degrees", histogram(prices.values()))

    vertices = grid(4, 4)
    words = [x for x in range(1 << 16) if all((v & x).bit_count() == 2 for v in vertices)]
    x = 0x5A5A
    masks = [0x33 << offset for offset in (0, 2, 8, 10)]
    cube = {x ^ sum(b * mask for b, mask in zip(bits, masks))
            for bits in product(range(2), repeat=4)}
    assert len(cube) == 16 and cube.issubset(words)
    d = isolation(16, words, {x})[x]
    assert d >= 4
    print("four disjoint cycles", len(words), "words, degree", d)


def faces():
    # Uniformly pick a word and one of the two coordinates. Keep the edge
    # if monochromatic, else its singleton. Test the conditional law.
    dimensions = Counter()
    for table in product(range(4), repeat=4):
        mass = defaultdict(Counter)
        for x, bit in product(range(4), (1, 2)):
            y = x ^ bit
            face = tuple(sorted((x, y))) if table[x] == table[y] else (x,)
            mass[face][x] += 1
        for face, distribution in mass.items():
            assert set(face) == set(distribution) and len(set(distribution.values())) == 1
            dimensions[len(face) - 1] += sum(distribution.values())
    assert dimensions[1] == 512 and dimensions[0] == 1536
    print("two-bit faces, mass by dimension", dict(sorted(dimensions.items())))


def entropy():
    # An arbitrary rule retaining any subset of a two-bit word, including
    # biased rules. The four possible observations of one position are
    # (selected?, value). Compare hiding locations inside/outside a cell.
    def bits(mass):
        size = sum(mass)
        return sum(w * log2(size / w) for w in mass if w)

    gaps = 0
    sample = 0
    for rule in product(range(4), repeat=4):
        information = defaultdict(Counter)
        marginal = [[0, 0] for _ in range(2)]
        for x, keep in enumerate(rule):
            information[keep, x & ~keep][x & keep] += 1
            for i in range(2):
                if keep >> i & 1:
                    marginal[i][(x >> i) & 1] += 1
        together = sum(bits(c.values()) for c in information.values())
        apart = sum(bits(weights) for weights in marginal)
        assert together <= apart + 1e-9
        gaps += together + 1e-9 < apart
        sample += 1
    print("selection rules", sample, "strict entropy losses in one cell", gaps)
    # All nonempty subsets of a 3-cube. A supporting polynomial for x on F
    # isolates x on the union of x with the complement of F.
    cases = 0
    for mask in range(1, 256):
        words = [x for x in range(8) if mask >> x & 1]
        outside = [x for x in range(8) if x not in words]
        for x, d in isolation(3, words).items():
            c = isolation(3, outside + [x], {x})[x]
            assert c + d == 3
            cases += 1
    print("support and isolation degree identity", cases)


def thresholds():
    # Four reserved weights of absolute value at least 2. The two moving
    # weights of either sign have magnitude at most 2. Count all failures
    # of constancy, including the case where one endpoint equals the cutoff.
    cases = 0
    tight = 0
    for big in product((-3, -2, 2, 3), repeat=4):
        partials = [sum(b * w for b, w in zip(bits, big))
                    for bits in product(range(2), repeat=4)]
        for moving in product(range(-2, 3), repeat=2):
            changes = [sum(b * w for b, w in zip(bits, moving))
                       for bits in product(range(2), repeat=2)]
            width = max(changes) - min(changes)
            bound = ((width + 1) // 2) * comb(4, 2)
            for cutoff in range(-17, 18):
                unstable = sum(y + min(changes) < cutoff <= y + max(changes)
                               for y in partials)
                assert unstable <= bound
                tight += int(unstable == bound > 0)
                cases += 1
    assert tight
    print("signed thresholds", cases, "positive tight bounds", tight)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    residues()
    interpolation()
    counts()
    faces()
    entropy()
    thresholds()
