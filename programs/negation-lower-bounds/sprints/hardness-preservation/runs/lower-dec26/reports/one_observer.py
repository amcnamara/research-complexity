"""Check the four-row implication by finite truth tables. No circuit search."""
from itertools import combinations, product


def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x - 1) & mask


def check():
    # Four rows, two positions each. Each observer can accept full rows
    # from an arbitrary list, or an arbitrary list of partial pairs.
    rows = [3 << (2*i) for i in range(4)]
    pairs = list(combinations(range(4), 2))
    inputs = range(256)
    full = [sum(1 << i for i, r in enumerate(rows) if x & r == r)
            for x in inputs]
    losses = [x for x in inputs if not full[x]]
    assert len(losses) == 81
    trials = []
    for side in range(2):
        side_trials = []
        for graph in range(64):
            masks = [(1 << (2*i+side)) | (1 << (2*j+side))
                     for e, (i, j) in enumerate(pairs) if graph >> e & 1]
            leak = [any(x & m == m for m in masks) for x in inputs]
            false_pos = sum(1 << i for i, x in enumerate(losses) if leak[x])
            for a in range(16):
                f = [bool(full[x] & a) or leak[x] for x in inputs]
                assert all(f[r] == bool(a >> i & 1) for i, r in enumerate(rows))
                exact = any(all(f[x] == bool(full[x]) for x in subsets(rows[i] | rows[j]))
                            for i, j in pairs)
                side_trials.append((a, false_pos, exact))
        trials.append(side_trials)
    valid = dirty = 0
    for (a, p, first), (b, q, second) in product(*trials):
        # Does each row winner have an accepting observer absent on each loss?
        if a | b != 15 or (p and a & ~b) or (q and b & ~a) or p & q:
            continue
        valid += 1
        dirty += bool(p and q)
        assert first or second
    assert dirty > 0
    print("pairs, separating, both accepting some loss:", 1024**2, valid, dirty)

    # Two disjoint groups of two rows and an OR decoder. No three-row cube.
    for a in (3, 12):
        assert all(any(full[rows[i]] & a == 0 for i in triple)
                   for triple in combinations(range(4), 3))
    # Dropping monotonicity: split the winners by parity of total weight.
    f = [[bool(full[x]) and x.bit_count() % 2 == b for x in inputs] for b in (0, 1)]
    assert all((f[0][x] or f[1][x]) == bool(full[x]) for x in inputs)
    assert all(any(g[x] != bool(full[x]) for x in subsets(rows[i] | rows[j]))
               for g in f for i, j in pairs)
    print("sharpness and parity controls passed")


if __name__ == "__main__":
    check()
