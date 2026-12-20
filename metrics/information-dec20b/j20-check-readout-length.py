"""Exact adaptive histories, including stopping and common calibration."""
from collections import Counter
from itertools import product
from math import prod
from random import Random

# Use little-endian order within each block.
nums = (4, 4, 3, 3, 0, 0)
dens = (9, 9, 9, 9, 1, 1)
p = {0: 62, 60: 125, 51: 8, 15: 125}
w = [sum(v*prod(a if ((x^y)>>j)&1 else b-a for j, (a, b) in
                   enumerate(zip(nums, dens, strict=True))) for x, v in p.items())
     for y in range(64)]
assert sum(w) == 320*9**4
diff = [w[i]-w[i^63] for i in range(64)]
assert all(sum(d for i, d in enumerate(diff) if i.bit_count() == k) == 0
           for k in range(7))


def menu(y):
    return ((y & 3) ^ ((y>>4) & (y>>7) & 3), ((y*y)>>5) & 3,
            (((y & 219).bit_count() % 3) + ((y>>6) ^ (y>>3))) & 3)


def trial(r, extra, perm):
    bg = Counter(v.bit_count() % 4 for v in range(1 << extra))
    h = max(bg, key=bg.get)
    laws = [[Counter(), Counter()] for _ in range(3)]
    phases = Counter()
    for y in range(1 << len(perm)):
        z = sum(((y >> i) & 1) << j for j, i in enumerate(perm))
        blocks = [(z >> (6*j)) & 63 for j in range(r)]
        t = y.bit_count()
        k = sum(x.bit_count() for x in blocks)
        a = prod(w[x] + w[x^63] for x in blocks)
        d = prod(diff[x] for x in blocks)
        for m, u in enumerate(menu(y)):
            # Numerators use the same common denominator under both hypotheses.
            if (t-k) % 4 == h:
                laws[m][0][t, u] += a+d
                laws[m][1][t, u] += a-d
            for l in range(4):
                phases[m, t, u, l*(t-h-k) % 4] += d
    denom = bg[h]*(2*sum(w))**r
    maxgap = sizes = 0
    for m, (p0, p1) in enumerate(laws):
        assert p0.total() == p1.total() == denom
        for t in range(len(perm)+1):
            assert sum(p0[t,u]-p1[t,u] for u in range(4)) == 0
            for u in range(4):
                assert 2*(p0[t,u]-p1[t,u]) == phases[m,t,u,0]-phases[m,t,u,2]
                assert phases[m,t,u,1] == phases[m,t,u,3]
        maxgap = max(maxgap, sum(abs(p0[k]-p1[k]) for k in p0.keys() | p1.keys()))
    # First query depends on layout. Second query depends also on both fields.
    p0, p1 = laws[perm[0] % 3]
    gap = 0
    for t, u in p0.keys() | p1.keys():
        if (u+t) % 5 == 0:
            gap += abs(p0[t,u]-p1[t,u])*denom
            sizes += 1
        else:
            q0, q1 = laws[(u+2*t+perm[-1]) % 3]
            for k in q0.keys() | q1.keys():
                gap += abs(p0[t,u]*q0[k]-p1[t,u]*q1[k])
                sizes += 1
    assert gap <= 2*maxgap*denom
    return sizes, int(gap > 0)


if __name__ == "__main__":
    rand = Random(7831)
    tests = [trial(r, e, rand.sample(range(6*r+e), 6*r+e))
             for r, e in [(1, 0), (1, 5), (2, 2)] for _ in range(4)]
    print(len(tests), "layouts", sum(x for x, y in tests), "leaves",
          sum(y for x, y in tests), "nonzero gaps")
