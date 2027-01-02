"""Perturbed copies, integer comparisons and exact residual checks."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random
from recover import parts
from overlap import read, network


def rounding():
    trials = 0
    for q in range(1, 51):
        for a in range(1, 9):
            scale = (2*q+1)*a+1
            for i in range(q+1):
                for u in (0, q*a):
                    for v in (0, q*a):
                        for w in (0, q*a):
                            d = q*scale+v-u
                            assert (2*q*(scale*i+w-u)+d)//(2*d) == i
                            trials += 1
    return trials


def patterns(values, q):
    def samples(v):
        s = sorted(v)
        yield from ((a+b)/2 for a, b in zip(s, s[1:]))
        yield s[-1]+1
    lines = [(v, Q(2*i+1, 2*q)) for v in values for i in range(q)]
    cross = {Q(0)}
    for (x, i), (y, j) in combinations(lines, 2):
        if i != j and (x-y)/(i-j) > 0:
            cross.add((x-y)/(i-j))
    for a in samples(cross):
        heights = {v-s*a for v, s in lines}
        for b in [min(heights)-1, *samples(heights)]:
            yield tuple(sum(b < v-a*Q(2*i+1, 2*q) for i in range(q))
                        for v in values)


def separated():
    # Here rounding from the observed extremes would give (0,2,4).
    assert (0, 1, 4) in patterns((0, 9, 20), 4)
    assert round(Q(4*9, 20)) == 2
    count = 0
    for q in (2, 3, 4):
        for middle in range(1, q):
            for u, v, w in product((0, 4), repeat=3):
                assert (0, middle, q) in patterns((u, 5*middle+v, 5*q+w), q)
                count += 1
    return count


def replay(bits):
    # A small graph for the overlap rule. Sizes here do not test the rank bound.
    r, c = 85, 2
    R = 2*r*c+1
    k, q = 3*R, (1 << 20)*c
    rng = Random(950+sum(bits))
    perm = rng.sample(range(k), k)
    code = [0]*k
    cnt = 0
    for j in range(c):
        for mask in network(bits, [(0, 1)], r):
            assert len(mask) == r
            for v in mask:
                code[perm[3*r*j+v]] |= 1 << cnt
            cnt += 1
    for i in range(3*r*c, 3*r*c+R-r):
        code[perm[i]] = (1 << cnt)-1
    special = {perm[k-1], perm[k-2]}
    assert all(code[i] == 0 for i in special)
    uniform, common = comb(k, R), comb(k-2, R-2)
    avoid = uniform-common
    scale = (1 << 60)*R*R
    mult = 2*uniform*avoid*scale
    assert mult > (2*q+1)*2*uniform*avoid
    holes = [common-comb(k-j, R-j) for j in (4, 3, 2)]
    data = []
    lo = None
    hi = 0
    for i, j in combinations(range(k), 2):
        freq = (code[i] & code[j]).bit_count()
        z = holes[int(i in special)+int(j in special)]
        b = cnt*(common*avoid+z*uniform)
        cancel = 1 << ((i+7*j) % 129)
        y = (freq*mult+b+cancel)-cancel
        lo = y if lo is None else min(lo, y)
        hi = max(hi, y)
        data.append((i, j, y, freq, b))
    # Proposal uses only y and q. Recover every entry and the exact remainder.
    d = hi-lo
    core = [[0]*k for _ in range(k)]
    rows = [0]*k
    absent = []
    for i, j, y, freq, b in data:
        a = (2*q*(y-lo)+d)//(2*d)
        assert a*cnt == freq*q and (y-b)*q == a*mult*cnt
        core[i][j] = core[j][i] = a
        rows[i] += y
        rows[j] += y
        if y == lo:
            absent.append({i, j})
    assert absent == [special]
    assert len(set(rows)) >= 6
    h = list(map(sum, core))
    assert h.count(q*(R-1)) == R-r
    active = [i for i in range(k) if 0 < h[i] < q*(R-1)]
    blocks = list(parts(active, lambda i, j: core[i][j] > 0))
    assert len(blocks) == c
    for block in blocks:
        y = [[0]*(3*r) for _ in range(3*r)]
        for i, a in enumerate(block):
            for j, b in enumerate(block):
                y[i][j] = core[a][b]
        assert len(next(read(y))[0]) == len(bits)
    return len(data), len(set(rows)), len(blocks)


if __name__ == "__main__":
    print("Range trials", rounding())
    print("Separated level patterns", separated())
    print("Pairs, singleton values, recovered blocks", replay([0, 1]))
