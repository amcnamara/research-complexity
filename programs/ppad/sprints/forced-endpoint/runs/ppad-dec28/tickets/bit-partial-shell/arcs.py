"""One-bit exchange, two missing arcs, and tests against full small meshes."""
from itertools import product
import subprocess
import sys

from views import BASE, HERE, ROOT, SITES, best, labels, ring, rows, sets, tile

OLD = HERE.parent / 'bit-trusted-face'
for name in ('patterns.py', 'meshes.py', 'uniform.py'):
    path = OLD / name
    assert path.read_bytes() == subprocess.check_output(
        ['git', 'show', BASE + ':' + str(path.relative_to(ROOT))], cwd=ROOT)
sys.path.insert(0, str(OLD))
from meshes import actual, board, graphs, legal  # noqa: E402
from patterns import SITES as PAIR, field  # noqa: E402

ARC = [(-7, -9), (-6, -9), (-5, -9)]
ZERO = [(9, -1), (9, 0), (9, 1), (9, 2)]
RAW = best(rows(9))[0]
STABLE = best(rows(9, True))[0]
SLOTS = ring(9)


def bit(x, y, a):
    return a << (2*SLOTS.index((x, y)))


def deleted(offsets):
    return ((1 << 144)-1) ^ sum(bit(x, y, 3) for x, y in offsets)


def exchange(mask):
    before, after = bit(-5, -9, 2), bit(9, 0, 2)
    assert mask & before and not mask & after
    return mask ^ before ^ after


def paired():
    for t in range(2, 10):
        active = []
        for x, y, _ in PAIR[False]:
            def code(mode):
                f = field(False, mode)
                return sum(f.get((x+i, y+j), 0) << (2*r)
                           for r, (i, j) in enumerate(ring(t)))
            active.append(code(1))
            assert code(0) == 0 and code(1) and code(1) ^ code(2)
        assert not (active[0] & active[1])
    print('paired foregrounds disjoint at all eight radii')


def stable_test():
    for k, (a, b, _) in enumerate(SITES):
        y0 = (1+b) % 16
        outside = sum(bit(x, y, 3) for x, y in SLOTS if y+y0 < 0)
        # All selected symbols below the base would have both bits set.
        assert all(~z & outside & STABLE for z in sets(9, k)[0])
        for w in product((-1, 0, 1), repeat=4):
            if sum(w) and sum(map(abs, w)) != 1:
                continue
            for x, y in ZERO:
                assert tile(w, False)[(a+x) % 16, (b+y) % 16] == 0
    assert all(u & STABLE for u in rows(9, True))
    assert STABLE & deleted(ZERO) == STABLE
    assert all(u & RAW for u in rows(9))
    for mask in [RAW, STABLE]:
        print(mask.bit_count(), labels(9, mask))
        assert not all(u & exchange(mask) for u in rows(9))
    for side, (x, y, _) in enumerate(PAIR[False]):
        signatures = [sum(bit(i, j, f.get((x+i, y+j), 0)) for i, j in SLOTS)
                      for f in [field(False, q) for q in range(3)]]
        empty, one, cycle = signatures
        assert empty == 0
        if side == 1:
            assert one == sum(bit(i, j, 2) for i, j in ARC)
            assert all(not one & mask for mask in
                       [exchange(RAW), exchange(STABLE), deleted(ARC), deleted([(-8, -9)]+ARC)])
        for mask in [RAW, STABLE, deleted(ZERO)]:
            assert one & mask and (one ^ cycle) & mask
        print('paired sign', 2*side-1, labels(9, one))


def check(arcs):
    n = len(arcs)
    bound, start = 64*n, 24*n
    d = board(arcs, False)
    # All full faces must have a vertex labelled one or two.
    near = {(x-i, y-j, o) for x, y in d for i, j, o in product(range(2), repeat=3)
            if legal(x-i, y-j, o, bound)}
    hits = {v: actual(d, *v) for v in near if actual(d, *v)}
    assert sum(hits.values()) == 1
    counts = [0]*4
    for k, (a, b, o) in enumerate(SITES):
        local = {z & STABLE for z in sets(9, k)[0]}
        diag = [{z & best(rows(t))[0] for z in sets(t, k)[0]} for t in range(2, 10)]
        for i in range(n):
            x = start+16*i+a
            for j in range(-1, (20*n)//16+1):
                y = 1+16*j+b
                if y >= 20*n or not legal(x, y, o, bound) or (i-j) % 4:
                    continue
                expected = hits.pop((x, y, o), 0)
                # Take symbols from the actual mesh. The test gets only the selected bits.
                def observed(t):
                    return sum((3 if x+u < 0 or y+v < 0 or x+y+u+v > bound
                                else d.get((x+u, y+v), 0)) << (2*r)
                               for r, (u, v) in enumerate(ring(t)))
                sign = 1 if k in (0, 2) else -1
                if n >= 4:
                    assert sign * ((observed(9) & STABLE) in local) == expected
                    counts[0] += 1
                    counts[1] += int(i != j)
                if i == j and 2 <= i <= n-2:
                    for t in range(2, 10):
                        assert sign * ((observed(t) & best(rows(t))[0]) in diag[t-2]) == expected
                        counts[2] += 1
                counts[3] += int(expected != 0)
    assert not hits
    return counts


if __name__ == '__main__':
    paired()
    stable_test()
    examples = [*graphs(2), *graphs(4), (6, 4, 0, 7, 0, 2, 0, 0), (1, 0, 4, 5, 2, 6, 7, 3),
                (7, 3, 4, 0, 0, 1, 2, 0), (5, 6, 7, 1, 3, 0, 2, 0)]
    counts = list(map(sum, zip(*(check(arcs) for arcs in examples))))
    print(len(examples), 'meshes. Stable checks, off diagonal, raw checks, actual hits', counts)
