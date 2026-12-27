"""Finite replays for the two distinct residual arguments in selection.md."""
from itertools import combinations, product


def gap(r):
    # Prefix labels u encoded as 0..3. All positions after the two prefix bits
    # are part of the parity tail.
    labels = list(product(range(4),range(2)))
    lists = [L for size in range(4) for L in combinations(labels,size)]
    tests = 0
    for L in lists:
        misses = {(x,p) for x,p in labels
                  if not any(u != x and y == p for u,y in L)}
        assert misses
        prefixes = {x for x,p in misses}
        for j in range(r):
            assert {w >> j & 1 for w in range(1 << r)
                    if any(w.bit_count()%2 == p for x,p in misses)} == {0,1}
        # a low two bits are the prefix addresses. On the restricted tables
        # the high r bits are independent tail addresses.
        for shift in range(4):
            for w in range(1,1 << r):
                hit = {a & 3 for a in range(1 << (r+2))
                       if ((a & 3)^shift, ((a >> 2) & w).bit_count()%2) in misses}
                assert hit == {x^shift for x in prefixes}
                tests += 1
    # For each nonempty row set count the columns constant at each colour
    # throughout the set. This checks all rectangle sizes on the restriction.
    N = 1 << r
    max_area = 0
    for colour in (0,1):
        column_masks = [sum(1 << w for w in range(1,N)
                            if (a & w).bit_count()%2 == colour) for a in range(N)]
        rect = [(1 << N)-2]
        for mask in column_masks:
            rect += [v & mask for v in rect]
        max_area = max(max_area, max(S.bit_count() * cols.bit_count()
                                     for S,cols in enumerate(rect)))
    assert max_area == N-1
    print("tail, list-column tests, max rectangle", r, tests, max_area)


def preservation():
    # K4. The two prefix edges (01 and 02) can be replaced by arbitrary
    # constants. Correct each changed bit round a triangle via vertex 3.
    edges = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    toggles = [0b010101,0b100110]
    def defects(z):
        D = 1
        for i,(v,w) in enumerate(edges):
            if z >> i & 1:
                D ^= (1 << v) | (1 << w)
        return D
    def read(a,b):
        return sum(((b >> (2*i+(a >> i & 1))) & 1) << i for i in range(6))
    # Each original prefix-row group uses one column map. Check the same
    # mapped table on all sixteen remaining rows of that group.
    cases = 0
    toggled_cells = [sum(3 << (2*i) for i in range(2,6) if mask >> i & 1)
                     for mask in toggles]
    for prefix,target in product(range(4), repeat=2):
        for b in range(1 << 12):
            delta = (read(prefix,b) & 3)^target
            bb = (b & ~15) | (3*(target & 1)) | (12*(target >> 1))
            for i in range(2):
                if delta >> i & 1:
                    bb ^= toggled_cells[i]
            for row in range(0,64,4):
                z,zz = read(row|prefix,b),read(row,bb)
                assert zz & 3 == target and defects(z) == defects(zz)
                cases += 1
    print("tetrahedron defect sets preserved", cases)


if __name__ == "__main__":
    for r in range(2,5):
        gap(r)
    preservation()
