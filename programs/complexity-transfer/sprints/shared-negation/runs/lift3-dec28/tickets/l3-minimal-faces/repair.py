"""Finite checks for repair.md on the four-regular complete graph of order five."""
from itertools import combinations

V = range(5)
edges = list(combinations(V, 2))
star = [[i for i, e in enumerate(edges) if u in e] for u in V]
bit = lambda w, i: (w >> i) & 1
# p is the zero tuple at vertex 0. Edge 01 is first at both ends.
p = 1
compatible = sum(1 << (16+b) for b in range(0, 16, 2))


def local(label, u):
    return sum(bit(label, e) << j for j, e in enumerate(star[u]))


def row(label):
    return sum(1 << (16*u+local(label, u)) for u in V)


def prune(x):
    return x if x & compatible else x & ~p


def main():
    # Every coherent row remains. Any subset of a column only decreases.
    rows = [row(a) for a in range(1 << len(edges))]
    assert all(prune(x) == x for x in rows)
    masks = [[sum(1 << b for b in range(16) if (s & b).bit_count() % 2 == c)
              for s in range(16)] for c in (0, 1)]
    columns = drops = 0
    for a in range(1 << len(edges)):
        # The offsets realize all odd right sides on a connected graph.
        for rhs in range(32):
            if rhs.bit_count() % 2 != 1:
                continue
            y = sum(masks[bit(rhs, u)][local(a, u)] << (16*u) for u in V)
            z = prune(y)
            assert not (z & ~y)
            assert not (z & p) or z & compatible
            columns += 1
            drops += y != z
    print("rows, column descriptions, actual removals", len(rows), columns, drops)
    for z in (0, 1):
        for mask in range(256):
            x = z + sum(bit(mask, i) << (16+2*i) for i in range(8))
            assert prune(x) == (x if mask else 0)
    # Disjoint supports of eight changes, each between two positives.
    # The coefficient masks at each vertex span the three coordinates.
    coeff = [0, 1, 2, 4, 2, 4, 1, 4, 2, 1]
    involved = 0
    for t in range(8):
        original = row(sum(bit(t, j) << star[1][j+1] for j in range(3)))
        opposite = row(1 + sum(((c & t).bit_count() % 2) << i
                               for i, c in enumerate(coeff)))
        x = (original & ~compatible) | opposite
        assert original & p and x & p and not x & compatible
        assert original in rows and opposite in rows and x & opposite == opposite
        assert not (involved & (x ^ original))
        involved |= x ^ original
        assert prune(original) & p and not prune(x) & p
    print("local states, disjoint pairs", 512, 8)


if __name__ == "__main__":
    main()
