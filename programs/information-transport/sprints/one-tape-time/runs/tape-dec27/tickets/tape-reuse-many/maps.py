"""Finite unit tests for the two combinatorial steps in long.md."""

from itertools import combinations, permutations, product


def designs(t, f):
    # Average over the unused rows when fixing a new transversal one row at
    # a time. Each earlier set in the batch uses one position in every row.
    left, base = f, 0
    family = []
    while left:
        batch = []
        for _ in range((left+1)//2):
            prefix = set()
            for row in range(t):
                def cost(z):
                    return sum(1 << len((prefix | {z}) & other) for other in batch)
                start = base + row*2*t
                prefix.add(min(range(start, start + 2*t), key=cost))
            assert sum(1 << len(prefix & s) for s in family) <= f
            assert len(prefix) == t
            family.append(prefix)
            batch.append(prefix)
        left //= 2
        base += 2*t*t
    assert base <= 2*t*t*(1+(f-1).bit_length())
    assert len(family) == f


def apply_map(rows, x):
    first, second = rows
    return ((first & x).bit_count() % 2) + 2*((second & x).bit_count() % 2)


def projections():
    # The auxiliary seed indexes ALL binary 2-by-3 maps. Enumerate every
    # ordered basis and every nonempty subset of the eight physical chunks.
    maps = list(product(range(8), repeat=2))
    images = [[apply_map(matrix, x) for x in range(8)] for matrix in maps]
    assert sum(len(set(tab)) == 4 for tab in images) == 42
    tests = positive = bases = 0
    # Total variation and coverage depend on the source set. For all 255
    # nonempty subsets, record their exact variation times 2*64*4*|E|.
    tv = {}
    for k in range(1, 9):
        for subset in combinations(range(8), k):
            tv[subset] = sum(
                abs(4 * sum(tab[x] == y for x in subset) - k)
                for tab in images for y in range(4))
    for b0, b1, b2 in permutations(range(1, 8), 3):
        if b0 ^ b1 == b2:
            continue
        bases += 1
        order = [(b0 if x & 1 else 0) ^ (b1 if x & 2 else 0) ^ (b2 if x & 4 else 0)
                 for x in range(8)]
        assert sorted(order) == list(range(8))
        keep = [len({tab[x] for x in order[:4]}) == 4 for tab in images]
        assert sum(keep) == 24
        chunks = [sum(1 << (4*z+(tab[v] if keep[z] else i % 4))
                      for z, tab in enumerate(images)) for i, v in enumerate(order)]
        for start in (0, 4):
            assert sum(chunks[start:start+4]) == (1 << 256) - 1
        # Coverage >= kept fraction minus actual TV, including singular maps.
        unions = [0]
        keys = [()]
        for mask in range(1, 256):
            i = mask.bit_length()-1
            tail = mask ^ (1 << i)
            unions.append(unions[tail] | chunks[i])
            keys.append(tuple(sorted((*keys[tail], order[i]))))
            k = len(keys[-1])
            threshold = 2 * 4 * k * sum(keep) - tv[keys[-1]]
            assert 2 * k * unions[-1].bit_count() >= threshold
            tests += 1
            positive += threshold > 0
    assert bases == 168 and positive
    print("bases, source tests, positive lower bounds", bases, tests, positive)


if __name__ == "__main__":
    for t in (1, 2, 4, 9):
        for f in range(1, 33):
            designs(t, f)
    print("weak designs checked", 4 * 32)
    projections()
