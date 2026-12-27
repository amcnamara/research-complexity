"""Attack the two forecast premises with arbitrary causal trees and layouts."""
from collections import Counter
from random import Random
from strip import maps


def histories():
    # f is the truth table on the internal nodes of a complete prefix tree.
    cases = 0
    for k in range(1, 5):
        n = 1 << k
        for f in range(1 << (n-1)):
            errors = set()
            for word in range(n):
                prefix, err = 1, 0
                for i in range(k):
                    bit = (word >> (k-1-i)) & 1
                    pred = (f >> (prefix-1)) & 1
                    prefix = 2*prefix + bit
                    err = 2*err + (pred ^ bit)
                errors.add(err)
                cases += 1
            assert len(errors) == n
    print("tree and word pairs", cases)


def attack(k, r, pos, width, arcs):
    n = k*r
    order = sorted(range(n), key=lambda i: pos[i][0])
    pivot = pos[order[n//2-1]][0]
    left = set(order[:n//2])
    near = {i for i in order if abs(pos[i][0]-pivot) <= width}
    cost = sum(abs(a-b) for z in pos for a, b in zip(z, z[1:]))
    long = [0, 0]
    cut = 0
    for v, j, w in arcs:
        crossed = (v in left) != (w in left)
        cut += crossed
        if abs(pos[v][j]-pos[w][0]) >= width:
            long[(j-1)//2] += 1
        elif crossed and v not in near and w not in near:
            assert abs(pos[v][0]-pos[v][j]) >= width
    assert cut*width <= (8*len(near)+sum(long))*width+4*cost
    predicted = int(long[1] < long[0])
    wrong = 1-predicted
    heavy_cases = light_cases = 0
    for offset in range(width):
        # Use the actual median cut in place of its lower bound, so
        # the test of the charge is stronger and light cases occur.
        tile = [[(x-offset)//width for x in z] for z in pos]
        pop = Counter(t[0] for t in tile)
        mx = max(pop.values())
        heavy = min(t for t in pop if pop[t] == mx) if mx*48 > cut else None
        if heavy is None:
            light_cases += 1
            assert len(near) <= 3*mx
        else:
            heavy_cases += 1
        # Grant arbitrary late placement for every y independently.
        # Exactly the targets with distinct source tiles or a source
        # at the split tile are certain to be counted.
        split = [{v for v in order if tile[v][0] == heavy} for _ in range(2)]
        for v, j, w in arcs:
            if tile[v][j] != tile[w][0]:
                split[(j-1)//2].add(w)
        for e in (0, 1):
            assert long[e] <= 2*len(split[e])
        assert cut*width <= 48*(len(split[wrong])*width+cost)
    return heavy_cases, light_cases


def median():
    rng = Random(337107)
    h = l = 0
    for k in (4, 5, 7, 9, 12, 16, 23, 32, 39):
        for r in sorted({k, (k+1)//2, (k+3)//4}):
            n = k*r
            arcs = [(v, j, w) for v in range(n) for j, w in enumerate(maps(k, v))
                    if j and w < n]
            for width in (1, 3, 8):
                # All ties, spaced rows, spaced columns, colliding groups,
                # jumps between ports, small perturbations and random layouts.
                layouts = [
                    [[0]*5 for _ in range(n)],
                    [[v*width]*5 for v in range(n)],
                    [[((v % k)*r+v//k)*width]*5 for v in range(n)],
                    [[(v % k)*width]*5 for v in range(n)],
                    [[width*t for t in maps(k, v)] for v in range(n)],
                    [[v*width+rng.randint(-1, 1) for _ in range(5)] for v in range(n)],
                    [[rng.randint(-n, n) for _ in range(5)] for _ in range(n)],
                ]
                for pos in layouts:
                    a, b = attack(k, r, pos, width, arcs)
                    h += a
                    l += b
    print("offset checks, heavy and light", h, l)


if __name__ == "__main__":
    histories()
    median()
