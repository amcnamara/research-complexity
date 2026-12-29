"""Exhaust a small incidence diagram and all information symbols on it.
Structural test of the changed-variable multigraph and the decision control.
"""
from itertools import combinations, product
from collections import Counter


def check_changes():
    points = range(16)
    # Rows, columns, sum and difference of coordinates on a 4 by 4 torus.
    inc = {4*i+j: (i, j+4, 8+(i+j) % 4, 12+(i-j) % 4)
           for i in range(4) for j in range(4)}
    checks = [[v for v in points if b in inc[v]] for b in range(16)]
    small = [s for k in (1, 2, 3) for s in combinations(points, k)]
    for s in small:
        freq = Counter(b for i in s for b in inc[i])
        assert 2*len(freq) > 5*len(s)
        assert sum(z == 1 for z in freq.values()) > len(s)

    rows = [w for w in product((0, 1), repeat=16)
            if all(not sum(w[i] for i in check) % 2 for check in checks)]
    dim = len(rows).bit_length()-1
    assert 2**dim == len(rows)
    basis = next(ids for ids in combinations(points, dim)
                 if len({tuple(r[i] for i in ids) for r in rows}) == len(rows))
    total = 0
    for w in rows:
        changed = {i for i in points if w[i]}
        if not changed:
            continue
        assert len(changed) > 3
        # Pair along the parity tree in the listed order.
        pairs = []
        for check in checks:
            use = [i for i in check if i in changed]
            assert not len(use) % 2
            pairs.extend(zip(use[::2], use[1::2]))
        assert Counter(v for e in pairs for v in e) == Counter({v: 4 for v in changed})
        for s in small:
            if set(s) <= changed:
                assert sum((i in s) != (j in s) for i, j in pairs) > len(s)
                total += 1

    # A free control only needs one of two configurations enabled. Every
    # combination on the information positions extends, independently.
    for controls in product(range(4), repeat=dim):
        assert all(controls) == any(all(mask & (1 << w[i])
                                        for mask, i in zip(controls, basis)) for w in rows)
    print("solutions", len(rows), "controls", dim, "masks", 4**dim, "small cuts", total)


def schedule():
    tried = 0
    for copies in range(1, 18):
        for dim in range(1, 16):
            pairs = [(block, i) for i in range(dim) for block in range(copies)]
            for h in range(1, copies+1):
                n = len(pairs)//h
                for j in range(n):
                    batch = pairs[j*h:(j+1)*h]
                    assert len({block for block, i in batch}) == h
                    tried += 1
    print("disjoint batches", tried)


if __name__ == "__main__":
    check_changes()
    schedule()
