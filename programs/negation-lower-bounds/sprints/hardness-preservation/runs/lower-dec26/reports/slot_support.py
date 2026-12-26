"""Finite controls for private input groups in a monotone outer matching."""
from itertools import combinations, permutations, product


def components(n, removed):
    live = set(range(n)) - removed
    regions = []
    while live:
        here = {live.pop()}
        fringe = list(here)
        while fringe:
            i = fringe.pop()
            for j in ((i-1) % n, (i+1) % n):
                if j in live:
                    here.add(j)
                    live.remove(j)
                    fringe.append(j)
        regions.append(here)
    return regions


def deleted_points():
    # Small cycle bases test fragmentation, not the expander estimate.
    masks = splits = 0
    for n in range(3, 13):
        for bits in range(1 << n):
            gone = {i for i in range(n) if bits >> i & 1}
            pieces = components(n, gone)
            assert len(pieces) <= 1 + 2*len(gone)
            assert sum(map(len, pieces)) == n-len(gone)
            masks += 1
            splits += len(pieces) > 1
    return masks, splits


def extensions():
    # Extend a prescribed disjoint pair by taking reverse links, then stays.
    checks = 0
    for n in range(1, 8):
        verts = list(product(range(n), range(3)))
        edges = [(x, y) for x in verts for y in verts
                 if (x[0]-y[0]) % n in (0, 1, n-1)]
        for (a, b), (c, d) in combinations(edges, 2):
            if a == c or b == d:
                continue
            left, right = set(verts)-{a, c}, set(verts)-{b, d}
            for x, y in [(a, b), (c, d)]:
                if x[0] != y[0]:
                    left.remove(next(v for v in left if v[0] == y[0]))
                    right.remove(next(v for v in right if v[0] == x[0]))
            assert sorted(x[0] for x in left) == sorted(y[0] for y in right)
            checks += 1
    return checks


def swap_tests(n, copies):
    # On two complete 3-by-3 components enumerate all groups of input names.
    width = n*n
    opts = [sum(1 << (n*i+j) for i, j in enumerate(p)) for p in permutations(range(n))]
    matches = [sum(x << (i*width) for i, x in enumerate(t))
               for t in product(opts, repeat=copies)]
    cells = [((1 << width)-1) << (i*width) for i in range(copies)]
    covers = []
    for x in range(n*copies):
        off = (x//n)*width
        covers.extend((sum(1 << (off+n*(x % n)+j) for j in range(n)),
                       sum(1 << (off+n*j+(x % n)) for j in range(n))))
    touched = {sub: sum(1 << i for i, v in enumerate(covers) if sub & v)
               for sub in range(1 << (width*copies)) if sub.bit_count() <= n*copies}
    passed = []
    for group in range(1, 1 << (width*copies)):
        first = None
        for match in matches:
            hit = match & group
            if hit:
                if first is None:
                    first = touched[hit]
                if first != touched[hit]:
                    break
        else:
            passed.append(group)
    if n == 3:
        assert set(passed) == ({1 << k for k in range(width*copies)} |
                               {sum(chosen) for k in range(1, copies+1)
                                for chosen in combinations(cells, k)})
        assert len(passed) == width*copies + (1 << copies)-1
    else:
        assert n == 2 and copies == 1
        assert set(passed) == {1, 2, 4, 8, 6, 9, 15}
    return (1 << (width*copies))-1, len(passed)


if __name__ == "__main__":
    print("deletion sets and disconnected remainders", deleted_points())
    print("extensions of two edges", extensions())
    print("two 3-by-3 components, groups and survivors", swap_tests(3, 2))
    print("4-cycle control, groups and survivors", swap_tests(2, 1))
