"""Masks and linear isometries in the active-label comparison. Standard library."""
from itertools import product
from pathlib import Path
import sys

from atlas import (OPTIONS, P, ambient_map, apply, basis, combine, deleted_maps,
                   make, sub)

# Pinned sibling at e1b104c1b15018cc140d137882fe678b277cfa63.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lift-invariance"))
from dictionary import assignment, setup


def cell(label):
    if isinstance(label[0], tuple):
        label = label[0]
    kind, i, t = label
    if kind == 's':
        # Prefix 0 at the first position. Skip the diagonal.
        t = max(t, 1) - 1
        t += int(t >= i)
    return tuple(sorted((i, t)))


def labels_for(n, m):
    singles, pairs, keep = setup(n, m)
    if m:
        p = {j: (((j-m)//3 + 1) % m if j < 4*m else 0) for j in range(m, n)}
        x = assignment(n, (1,)*m, p)
        third = set(keep[1]) - set(keep[0])
        pairs = keep[1]
    else:
        x = assignment(n, (), {i: i ^ 1 for i in range(n)})
        third = set()

    def support(bits):
        return {s for s in singles if bits[s]} | {p for p in pairs if bits[p[0]] ^ bits[p[1]]}

    active = support(x)
    assert third <= active and len(third) == m
    if not m:
        y = x.copy()
        y['s', 2, 0] = 1
        assert active < support(y)  # Without the extra selector, deleting this bit leaks the line.
    return singles, x, active, third


def layout(n, m):
    singles, bits, active, third = labels_for(n, m)
    sites = [(i, j) for i in range(n-1) for j in
             (range(i+1, n) if i % 2 == 0 else range(n-1, i, -1))]
    assert all(abs(i-k)+abs(j-l) <= 2 for (i, j), (k, l) in zip(sites, sites[1:]))
    columns = {s: [] for s in sites}
    tags = {s: [] for s in sites}
    for a in active:
        columns[cell(a)].append(a)
    for a in singles:
        if not bits[a]:
            tags[cell(a)].append(a)
    for site in sites:
        assert 1 <= len(columns[site]) <= 36 and len(tags[site]) <= 6
        assert any(isinstance(a[0], str) for a in columns[site])
    k = 0
    blocks = len(sites)//2
    for j in range(blocks):
        group = sites[2*j:] if j == blocks-1 else sites[2*j:2*j+2]
        items = [a for p in group for a in columns[p]]
        assert 2 <= len(items) <= 108
        ordinary = [a for a in items if isinstance(a[0], str)]
        assert len(ordinary) >= 2
        # First anchor and final fixed column can both be ordinary singletons.
        assert ordinary[0] not in third and ordinary[-1] not in third
        k += len(items)-1
    assert k == len(active)-blocks and k-1 >= m
    print(f"n={n} m={m}: active={len(active)}, groups={blocks}, free={k-1}, "
          f"outside guards={sum(map(len, tags.values()))}, third={len(third)}")


def guarded_maps():
    # Test a setting change with two possible guard bits at distinct owners.
    g, d = 3, 2
    x, rel = make(g, d, (1, 1, 1))
    y, _ = make(g, d, (12, 45, 1))
    slots = len(x)
    targets = (1, 4)
    n = slots-1
    counts = [0, 0, 0]
    for inside in product((0, 1), repeat=slots):
        for extra in product((0, 1), repeat=len(targets)):
            def guarded(cols):
                return [tuple(bit * a for a in col) + tuple(
                    int(i == owner) * z * bit for owner, z in zip(targets, extra, strict=True))
                    for i, (col, bit) in enumerate(zip(cols, inside, strict=True))]
            left, right = guarded(x), guarded(y)
            if all(inside) and not any(extra):
                assert not any(combine(rel, left)) and any(combine(rel, right))
                counts[0] += 1
                continue
            if not all(inside):
                cut = inside.index(0)
                counts[1] += 1
            else:
                cut = targets[extra.index(1)]
                counts[2] += 1
            f = deleted_maps(x, y, cut)
            repair = sub(y[cut], apply(f, x[cut]))
            lifted = [row + tuple(repair[j] if inside[cut] and a == cut else 0 for a in targets)
                      for j, row in enumerate(f)] + basis(n + len(targets))[n:]
            ambient_map(g, lifted)
            assert all(apply(lifted, a) == b for a, b in zip(left, right, strict=True))
    print("target, missing inside, repaired outside:", counts)


def alternatives():
    # The paired tests between preinstalled alternatives cannot distinguish
    # them. Pairing a slot with one external dual to t_j can.
    for j in range(3):
        col = 2 + j
        coords = [make(2, 3, (1,)*j + (w,) + (1,)*(3-j))[0][col] for w in OPTIONS]
        assert len({c[:2] for c in coords}) == 1
        assert len({c[2+j] for c in coords}) == P
        assert all((a-b) % P == 0 for c in coords for a, b in zip(c, coords[0], strict=True))
    print("11 distinct dual readings in each of three variable slots")


if __name__ == "__main__":
    assert __debug__
    guarded_maps()
    alternatives()
    for n in (4, 6, 8, 16, 44):
        layout(n, 0)
    for m in (4, 8, 16):
        layout(11*m//2, m)
