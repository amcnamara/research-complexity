"""Three overlapping binary arrays. Check a joint quotient lift and a failed control."""
from itertools import combinations, product

# Indices 0,1,2 are shared around a triangle. Each cluster also has two
# private core indices and two private leaves.
cores = [(3 + 4*j, 4 + 4*j) for j in range(3)]
leaves = [(j, (j+1) % 3, 5 + 4*j, 6 + 4*j) for j in range(3)]
pairs = tuple(combinations(range(4), 2))
patterns = [tuple(int(i == 0 or i == j + 1) for j in range(4)) for i in range(5)]


def bit(mask, s):
    return (mask & s).bit_count() % 2


def overlap_signatures(shared):
    # How many of the eight disagreements on the three overlaps can be
    # corrected by applying one local two-bit shift in each cluster?
    return {tuple(bit(shared[j], shifts[j] ^ shifts[j - 1]) for j in range(3))
            for shifts in product(range(4), repeat=3)}


def check():
    shared = [1, 2, 3]
    assert len(overlap_signatures(shared)) == 8
    bad = overlap_signatures([1, 1, 1])
    assert len(bad) == 4 and (1, 0, 0) not in bad
    assert all(len({(w[i], w[j]) for w in bad}) == 4
               for i, j in combinations(range(3), 2))

    # The two core columns are a basis, the private leaves have zero shift.
    columns = shared + [1, 2, 0, 0] * 3
    rows = []
    for target in patterns:
        lifted = [0] * 15
        for core, leaf in zip(cores, leaves):
            # Make both shared bits zero by an independent local shift.
            [a] = [s for s in range(4)
                   if all(bit(columns[leaf[i]], s) == target[i] for i in (0, 1))]
            for x in core:
                lifted[x] = bit(columns[x], a)
            for i, x in enumerate(leaf):
                assert i >= 2 or target[i] == bit(columns[x], a)
                lifted[x] = target[i] ^ bit(columns[x], a)
        for s in range(4):
            rows.append(tuple(v ^ bit(col, s) for v, col in zip(lifted, columns)))
    assert len(set(rows)) == 20
    for core, leaf in zip(cores, leaves):
        for a, b in pairs:
            edge = (*core, leaf[a], leaf[b])
            assert len({tuple(w[x] for x in edge) for w in rows}) == 16
    print("18 edges, 16 patterns each, 20 common rows, 5 bits")
    print("overlap signatures: 8, failed control: 4 (every pair still surjective)")


if __name__ == "__main__":
    check()
