"""Finite combinatorial checks for tiles.md. No circuit costs are computed.

The toy grid checks which independent labels remain visible. The switch
test uses synthetic cost labels and an identity at every address pair.
"""
from collections import Counter
from itertools import product


def private(z, rows, cols, label):
    selected = set(rows + cols)
    if any(z[i] != z[rows[0]] for i in range(len(z)) if i not in selected):
        return None
    # Two complementary selected columns. Others are outside the grid.
    if z[cols[0]] == z[cols[1]]:
        return None
    return (label,) + tuple(z[i] for i in rows + cols)


def positions():
    for t in range(2):
        for z in product(range(2), repeat=9):
            w = tuple(z[i] ^ z[5] for i in range(3))
            p = private(z, (0, 1), (2, 3), "p")
            q = private(z, (1, 3), (4, 5), "q")
            yield (t,) + z, (w, q if t else p)


def check_grid():
    cells = list(positions())
    shared = {w for address, (w, u) in cells}
    full = Counter(u for address, (w, u) in cells if u is not None)
    assert len(shared) == 8 and len(full) == 16 and set(full.values()) == {1}
    for bit in range(10):
        sides = []
        for side in range(2):
            half = [(w, u) for addr, (w, u) in cells if addr[bit] == side]
            # Every shared bit has an unmasked occurrence.
            assert {w for w, u in half if u is None} == shared
            own = {u for w, u in half if u is not None}
            assert len(own) == 8
            if bit:
                assert Counter(u[0] for u in own) == {"p": 4, "q": 4}
            sides.append(own)
        assert sides[0].isdisjoint(sides[1])
        assert sides[0] | sides[1] == set(full)
    print("grid:", len(cells), "addresses, 10 splits, 8 shared and 16 private labels")


def check_labels():
    # Two addresses, two labels, five templates. Test every labelling.
    count = 0
    for values in product(range(2), repeat=10):
        assert any(all(any(i != j and values[2*i+k] == values[2*j+k]
                           for j in range(5)) for k in range(2))
                   for i in range(5))
        count += 1
    print("cost label assignments:", count)


def check_switches():
    # One prefix bit per side, two costs per side. Partner (u,v)
    # matches the common template ONLY at the specified address pair.
    addresses = list(product(range(2), repeat=2))
    size = len(addresses)*4 + 1
    labels = list(product(range(2), range(size)))

    def cost(key, side):
        u, i = key
        if i == 0:
            return 0
        if i <= len(addresses):
            return int(u != addresses[i-1][side])
        return 1

    def margins(entries):
        rows = Counter((x, cost(y, 1)) for x, y in entries)
        cols = Counter((cost(x, 0), y) for x, y in entries)
        return rows, cols

    original = {(x, y) for x, y in product(labels, repeat=2) if x[1] == y[1]}
    wanted = margins(original)
    used = set()
    switches = []
    for u, v in addresses:
        partners = [i for i in range(1, size)
                    if cost((u, i), 0) == cost((v, i), 1) == 0]
        assert len(partners) == 1
        j, = partners
        remove = {((u, 0), (v, 0)), ((u, j), (v, j))}
        add = {((u, 0), (v, j)), ((u, j), (v, 0))}
        assert remove <= original and add.isdisjoint(original)
        assert used.isdisjoint(remove | add)
        used.update(remove | add)
        switches.append((remove, add))
    possible = set()
    for table in product(range(2), repeat=len(addresses)):
        changed = original.copy()
        for answer, (remove, add) in zip(table, switches):
            if answer == 0:
                changed.difference_update(remove)
                changed.update(add)
        assert margins(changed) == wanted and len(changed) == len(original)
        actual = tuple(int(((u, 0), (v, 0)) in changed) for u, v in addresses)
        assert actual == table
        possible.add(actual)
    assert len(possible) == 16
    print("tables:", len(possible), "on", size, "templates, 4 distinct partners")


if __name__ == "__main__":
    check_grid()
    check_labels()
    check_switches()
