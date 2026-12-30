"""Fixed small geometric checks. Run with python3 -B checks.py."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

def rank(rows):
    pivots = {}
    for row in rows:
        a = list(map(Fraction, row))
        for j in range(len(a)):
            if a[j]:
                if j not in pivots:
                    pivots[j] = [x / a[j] for x in a]
                    break
                a = [x - a[j] * y for x, y in zip(a, pivots[j])]
    return len(pivots)


def anchor_offsets():
    # Three 4-column stars. Row block j is identity for star j,
    # earlier stars vanish there and later stars can interfere.
    def mix(x):
        return [[sum(x[h] * ((i % 4 == j) if h == i // 4
                             else (h > i // 4) * (i - j + h))
                     for h in range(3)) for j in range(4)] for i in range(12)]
    count = 0
    for offset in product(range(-1, 2), repeat=3):
        for perturb in (0, 1, 2):
            low = []
            for x in product(range(-1, 2), repeat=3):
                a = mix([s - v for s, v in zip(x, offset)])
                for i in range(perturb):
                    a[i][i] += 1
                if rank(a) < 2:
                    low.append(x)
                count += 1
            assert low == ([offset] if perturb < 2 else [])
    print("anchor specializations", count)


def simultaneous():
    # Six labels paired into three blocks on one fixed partition.
    # Each of two dense quotients has rank 3 on the cross vectors
    # for some, but not all, of the eight normalized sign choices.
    edges = list(combinations(range(6), 2))
    cross = list(combinations(range(3), 2))
    def images(sign, variant):
        rows = []
        for i, j in cross:
            out = [0] * 3
            for a, b in edges:
                if (a // 2, b // 2) == (i, j):
                    # Sum and difference of two units plus a fixed
                    # invertible mixing of the three output rows.
                    flag = (a, b) == (2*i, 2*j)
                    if variant == 0:
                        flag |= (a, b) == (1, 2)
                    else:
                        flag |= (a, b) == (2, 5)
                    k = cross.index((i, j))
                    for l in range(3):
                        out[l] += flag * sign[a] * sign[b] * (1 + (l == k))
            rows.append(out)
        return rank(rows)
    successes = [0, 0, 0]
    ties = 0
    for signs in product((-1, 1), repeat=3):
        sign = [1, signs[0], 1, signs[1], 1, signs[2]]
        ok = [images(sign, v) == 3 for v in (0, 1)]
        for i, b in enumerate(ok + [all(ok)]):
            successes[i] += b
        images_seen = set()
        for tail in product((0, 1), repeat=5):
            word = (0,) + tail
            cut = {(a, b): word[a] ^ word[b] for a, b in edges}
            if any(cut[2*i, 2*i+1] != (signs[i] < 0) for i in range(3)):
                continue
            images_seen.add((word[2], word[4]))
            for a, b in edges:
                raw = cut[2*(a//2), 2*(b//2)] if a//2 != b//2 else 0
                assert cut[a, b] == (raw if sign[a] == sign[b] else 1-raw)
            ties += 1
        assert len(images_seen) == 4
    assert successes == [4, 4, 2]
    print("individual and joint sign counts", successes, "tied cuts", ties)


def reviewed_pyramid():
    for n, k in ((5, 0), (8, 1)):
        # The review fixes e at the first single and allows arbitrary blocks.
        # Exhaust every choice of the row block here, including when e survives.
        masks = 0
        for row in combinations(range(n), k+1):
            rest = sorted(set(range(n)) - set(row))
            assert len(rest) == 2*k+4
            # The cross units span every possible mask U,V.
            for i, j in product(row, rest):
                assert not {i, j}.issubset(rest)
            masks += 3**len(row) * 7**len(rest)
            assert sum(not any(x[i] for i in row)
                       for x in product((0, 1), repeat=n)) == 2**len(rest)
            # w_i=-1 on row, r=w-w(e)*ell on singles and zero on pairs.
            w = [-int(i in row) for i in range(n)]
            residual = [a-w[0]*(1 << i) for i, a in enumerate(w)]
            assert 3*sum(map(abs, residual)) > w[0]
            # Directional maximum of an exposed product of segments
            # after projection. Check all surviving single-atom ties.
            for v in product((-1, 0, 1), repeat=len(rest)):
                full = [0]*n
                for j, z in zip(rest, v):
                    full[j] = z
                slope = [a-full[0]*(1 << i) for i, a in enumerate(full)]
                affine = sum(3*(1 if a > 0 else -1)*b if a else 3*abs(b)
                             for a, b in zip(residual, slope))
                optimum = sum(max(c*b for c in (-3, 3) if c*a == 3*abs(a))
                              for a, b in zip(residual, slope))
                assert affine == optimum
        print("row blocks", comb(n, k+1), "mask choices covered by span", masks)


def cube_pyramid():
    n, m = 5, 2
    pairs = [(i,j) for i,j in combinations(range(n), 2) if j >= m]
    L = len(pairs)
    rays = [(1,) + tail for tail in product((0,1), repeat=L-1)]
    for x in rays:
        w = [-sum(x[1:])] + [2*s-1 for s in x[1:]]
        scores = [sum(a*b for a,b in zip(w, y)) for y in rays]
        assert max(scores) == 0 and scores.count(0) == 1
        assert rays[scores.index(0)] == x
        for delta in (0, -1):
            wins = []
            for y in product((0,1), repeat=n):
                z = sum(c*y[i]*y[j] for c, (i,j) in zip(w,pairs))
                z += delta*y[pairs[0][0]]*y[pairs[0][1]] - (2*L+1)*sum(y[m:])
                assert z <= 0
                if z == 0:
                    wins.append(y)
            assert len(wins) == 2**m and all(not any(y[m:]) for y in wins)
    print("eligible cube rays", len(rays))


def conflict():
    # Three local binary pair readings and two copies on each side.
    pairs = [(0,1), (0,2), (1,2)]
    allowed = []
    for states in product([None, (0,0), (0,1), (1,0), (1,1)], repeat=3):
        if all(len({z[e.index(i)] for e,z in zip(pairs,states)
                    if z is not None and i in e}) <= 1 for i in range(3)):
            allowed.append(states)
    winners = [w for w in allowed if None not in w]
    assert len(winners) == 8
    zero = (0,)*12
    images = {(zero,)*4}
    for w in allowed:
        a = tuple(int(z == s) for z in w for s in product((0,1),repeat=2))
        for j in range(4):
            images.add(tuple(a if h == j else zero for h in range(4)))
    dirs = []
    for j in range(4):
        tied = [v for v in images if sum(v[j]) == 3]
        assert len(tied) == 8
        for v in tied:
            x = v[j]
            a,b,c = sum(x[2:4]), x[1]+x[3], x[5]+x[7]
            assert (a*b,a*c,b*c) == (x[3],x[7],x[11])
            assert all(v[h] == zero for h in range(4) if h != j)
        for v in tied[1:]:
            dirs.append([x-y for va, vb in zip(v,tied[0]) for x,y in zip(va,vb)])
        assert rank(dirs) == 6*(j+1)
    print("conflict images", len(images), "sum of slot dimensions", rank(dirs))


if __name__ == "__main__":
    anchor_offsets()
    simultaneous()
    reviewed_pyramid()
    cube_pyramid()
    conflict()
