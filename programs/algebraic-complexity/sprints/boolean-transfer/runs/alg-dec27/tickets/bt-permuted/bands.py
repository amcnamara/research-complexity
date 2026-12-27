"""Evaluate the actual two-row factors on small permutation restrictions.

One Python int packs a whole list of Boolean evaluations, one bit each.
Only the test harness knows the permutations. The factor routines read X.
"""
from functools import reduce
from itertools import product
from operator import xor
from random import Random

from packing import group, place, signature
from rows import kernel, points


def parity(bits):
    return bits.bit_count() % 2


def add(items):
    return reduce(xor, items, 0)


def dot(x, y):
    return add(a & b for a, b in zip(x, y) if a and b)


def subset_table(q, l, layout, perms):
    """Cartesian product of the point sets of the Boolean filters."""
    samples = points(q, l)
    n = len(samples)
    dim = n**len(perms)
    one = (1 << dim)-1
    X = {}
    step = 1
    for path in layout:
        for x, v, y in zip(path, path[1:], path[2:]):
            data = [[0]*q for _ in range(q)]
            unit = (1 << step)-1
            repeat = one // ((1 << (step*n))-1)
            for i, j in enumerate(perms[v]):
                row, col = (i, j) if x < y else (j, i)
                cycle = sum(unit << (step*m) for m, s in enumerate(samples) if s >> i & 1)
                data[row][col] = repeat*cycle
            X[v] = data
            step *= n
    assert step == dim
    return one, X


def contract(layout, pins, cuts, matrices, one):
    """Multiply fragment scalars. A cut starts a new, independently summed vector."""
    out = one
    for path, (a, b) in zip(layout, pins):
        q = len(matrices[path[1]])
        vec = [one if i == a else 0 for i in range(q)]
        for x, y in zip(path, path[1:]):
            edge = tuple(sorted((x, y)))
            if edge in cuts:
                out &= dot(vec, cuts[edge])
                if not out:
                    return 0
                vec = cuts[edge]
            if y in matrices:
                vec = [dot(vec, col) for col in zip(*matrices[y])]
        out &= vec[b]
    return out


def base_entry(layout, pins, X, one, reverse):
    """The a=1 circuit. Unary and both edge marginals, before filtering."""
    mats = {}
    for v, table in X.items():
        left = [add(row) for row in table]
        right = [add(col) for col in zip(*table)]
        if v in reverse:
            left, right = right, left
        unary = add(left)
        mats[v] = [[a & b & unary for b in right] for a in left]
    return contract(layout, pins, {}, mats, one)


def data_matrix(table, K, swap, choice, first):
    """K times (4), optionally split by the choice of the coding rows."""
    q = len(table)
    A = [[0]*q for _ in range(q)]
    for b in range(q):
        if choice is not None and int((b or 1) in first) != choice:
            continue
        if b == 0:
            A[0][0] = add(table[1][1:])
        else:
            A[b][1:] = table[b][1:]
    mat = [[add(bit for bit, flag in zip(col, row) if flag)
            for col in zip(*A)] for row in K]
    return list(zip(*mat)) if swap else mat


def terms(layout, width, q, k, reserved, X, one, reverse, Ks, entries):
    """Sum over classes and bank choices. Distinguish both versions in (6)."""
    _, cuts = place(layout, width)
    height = 1 + max(v for p in layout for v in p)//width
    groups = group(cuts, signature(layout), k, 1, height*width)
    distinguished = next(iter(groups))
    N = (q-1-reserved)//2
    assert N >= k
    n = N//(k-1)
    banks = [list(range(1+reserved+h*N, 1+reserved+(h+1)*N)) for h in (0, 1)]
    W = {v: [add(row[1:]) for row in X[v]] for v in groups}
    data = {(v, b): data_matrix(table, Ks[v], v in reverse, b, banks[0])
            for v, table in X.items() for b in ((0, 1) if v in groups else (None,))}
    values = [[0, 0] for _ in entries]
    for choices in product((0, 1), repeat=len(groups)):
        choice = dict(zip(groups, choices))
        mats = {v: data[v, choice.get(v)] for v in X}
        for alternative in (0, 1):
            scalar = one
            codes = {}
            for v, block in groups.items():
                bank = banks[choice[v]]
                if alternative and v == distinguished:
                    for row in bank[:k]:
                        scalar &= W[v][row]
                    for edge in block:
                        codes[edge] = [one]*n
                else:
                    for index, edge in enumerate(block):
                        codes[edge] = [W[v][row] for row in bank[index*n:(index+1)*n]]
                    pad = len(block)*n
                    for row in bank[pad:pad+k-1-len(block)]:
                        scalar &= W[v][row] & W[v][row]
            options = []
            for edge in cuts:
                options.append([[codes[edge][i-start] if start <= i < start+n else 0
                                 for i in range(q)] for start in range(0, q, n)])
            for vectors in product(*options):
                halves = dict(zip(cuts, vectors))
                for m, pins in enumerate(entries):
                    values[m][alternative] ^= scalar & contract(layout, pins, halves, mats, one)
    return values


def desired(path, a, perms):
    for v in path[1:-1]:
        a = perms[v][a]
    return a


def run(layout, width, q, reserved, rng, exhaustive=False):
    inside = signature(layout)
    reverse = {v for p in layout for x, v, y in zip(p, p[1:], p[2:]) if x > y}
    perms = {v: (0, *rng.sample(range(1, q), q-1)) for v in inside}
    if len(perms) > 1:
        x, y = list(perms)[:2]
        assert any(perms[x][perms[y][a]] != perms[y][perms[x][a]] for a in range(q))
    if exhaustive:
        assert len(layout) == 1
        entries = [((a, b),) for a, b in product(range(q), repeat=2)]
    else:
        entries = []
        for root in [0, 1, q-1]:
            good = [(root, desired(p, root, perms)) for p in layout]
            entries.append(tuple(good))
            good[-1] = (root, (good[-1][1]+1) % q)
            entries.append(tuple(good))
    truth = [int(all(desired(p, a, perms) == b for p, (a, b) in zip(layout, pins)))
             for pins in entries]
    checked = changed = cancellations = 0
    # Same design caps, row choices and kernels for every test cap and permutation.
    identity = [[int(i == j) for j in range(q)] for i in range(q)]
    fixed = {k: [{v: K for v in inside} for K in (identity, kernel(q, k, 1, 0))]
             for k in (2, 3)}
    for l in (2, 3):
        one, X = subset_table(q, l, layout, perms)
        base = [parity(base_entry(layout, pins, X, one, reverse)) for pins in entries]
        got = list(base)
        for k in (2, 3):
            for source, Ks in enumerate(fixed[k]):
                raw = terms(layout, width, q, k, reserved, X, one, reverse, Ks, entries)
                for m, (ordinary, extra) in enumerate(raw):
                    bit = parity(ordinary ^ extra)
                    expect = (base if source else truth)[m] if l == k else 0
                    assert bit == expect, (layout, entries[m], source, k, l)
                    cancellations += l > k and parity(ordinary) and parity(extra)
                    got[m] ^= bit
        assert got == truth
        changed += sum(a != b for a, b in zip(got, base))
        checked += len(got)
    return checked, changed, cancellations


if __name__ == "__main__":
    rng = Random(271222)
    # Tiny alphabets exercise both live and zero discrepancy matrices.
    # The last two fixtures omit the reserve, needed only for the failure.
    cases = [(((0, 1, 2),), 3, 9, 2, True),
             (((0, 1, 3, 2),), 2, 10, 2, True),
             (((2, 3, 1, 0),), 2, 9, 2, False),
             (((0, 1, 4, 7, 8),), 3, 7, 0, False),
             (((0, 3, 6), (1, 4, 7), (2, 5, 8)), 3, 7, 0, False)]
    stats = []
    for paths, width, q, reserve, full in cases:
        result = run(paths, width, q, reserve, rng, full)
        stats.append(result)
        print("paths, alphabet, checked, corrected, larger-cap cancellations:",
              paths, q, *result, flush=True)
    total = list(map(sum, zip(*stats)))
    assert all(total)
    print("totals:", *total)
