"""Exact finite checks for the erasure and walk arguments. Standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def masks():
    # Two parity checks on three positions each.
    rows = list(product(range(2), repeat=5))
    groups = ((0, 1, 2), (0, 3, 4))
    domains = [{x for x in rows if sum(x[i] for i in g) % 2 == 0} for g in groups]
    easy = domains[0] & domains[1]
    assert len(easy) == 8
    for i, j in combinations(range(5), 2):
        assert set(Counter((x[i], x[j]) for x in easy).values()) == {2}
    # Erase the common variable. Each check can choose its own value.
    independent = {x for x in rows if all(any(y[1:] == x[1:] for y in a) for a in domains)}
    common = {x for x in rows if any(y[1:] == x[1:] for y in easy)}
    assert (len(independent), len(common)) == (32, 16)
    assert (0, 0, 0, 0, 1) in independent - common
    print("Five positions, uniform through pairs, separate vs common:", len(independent), len(common))


def covers():
    # Every possible triple of column sets on three columns, including empty.
    gates = Counter()
    for parent, left, right in product(range(8), repeat=3):
        bits = tuple(parent & ~((left if x else 0) | (right if y else 0)) == 0
                     for x, y in product(range(2), repeat=2))
        gates["".join(str(int(b)) for b in bits)] += 1
    assert set(gates) == {"0000", "1111", "0001", "0011", "0101", "0111"}
    print("Binary cover truth tables:", sorted(gates.items()))

    # Each table is a two-bit integer, with bit 0 the cell at address 0.
    count = mixed = 0
    words = list(product(range(2), repeat=3))
    for x, d, erased in product(words, repeat=3):
        for cols in product(range(4), repeat=3):
            vals = tuple((b >> j) & 1 for b, j in zip(cols, x))
            for i, b in enumerate(cols):
                pair = tuple(vals[i] if erased[i] else (b >> (j ^ d[i])) & 1
                             for j in range(2))
                for j in range(2):
                    if erased[i] or j == x[i] ^ d[i]:
                        assert pair[j] == vals[i]
            mixed += 0 < sum(b in (0, 3) for b in cols) < 3
            count += 1
    assert (count, mixed) == (32768, 24576)
    print("All shifted words, masks and tables:", count, "including mixed:", mixed)


def walk_test(n, marks, length):
    # Cycle, two copies of a stay and one of each adjacent step.
    arcs = [(u, (u + j) % n) for u in range(n) for j in (0, 0, -1, 1)]
    edges = {tuple(sorted((u, v))) for u, v in arcs if u != v}

    def counts(deleted=None):
        f = [[int(i in marks) for i in range(n)]]
        for _ in range(length):
            row = [0] * n
            for u, v in arcs:
                if tuple(sorted((u, v))) != deleted:
                    row[v] += f[-1][u]
            f.append(row)
        return f

    def ends(f):
        return sum(f[-1][i] for i in marks)

    ways = counts()
    total = ends(ways)
    event = Fraction(total, n * 4**length)
    # Compare the second moment bound to the exact ever-used event.
    loads = Counter()
    norm2 = Fraction()
    for u, v in set(arcs):
        z = sum(ways[j][u] * ways[length - 1 - j][v] for j in range(length))
        mult = arcs.count((u, v))
        norm2 += Fraction(mult, 4*n) * Fraction(z, 4**(length-1))**2
        if u != v:
            loads[tuple(sorted((u, v)))] += mult * z
    ever = {e: total - ends(counts(e)) for e in edges}
    assert all(ever[e] <= loads[e] for e in edges)
    assert any(0 < ever[e] < loads[e] for e in edges)
    squares = sum(Fraction(k, total)**2 for k in ever.values())
    assert squares <= 2 * norm2 / (n * event**2)
    # Enumerate short walks independently of the recurrence, repeats collapsed.
    if length <= 5:
        occur = Counter()
        good = 0
        for start, steps in product(marks, product((0, 0, -1, 1), repeat=length)):
            u = start
            seen = set()
            for j in steps:
                v = (u + j) % n
                if u != v:
                    seen.add(tuple(sorted((u, v))))
                u = v
            if u in marks:
                occur.update(seen)
                good += 1
        assert good == total
        assert all(occur[e] == ever[e] for e in edges)
    return squares


if __name__ == "__main__":
    masks()
    covers()
    for marks in ({0, 4}, {0, 1, 2}, {1, 3, 5, 7}):
        for length in (3, 5, 11, 19):
            load = walk_test(8, marks, length)
            print("Cycle of length 8, marks", sorted(marks), "steps", length, "squared load", load)
