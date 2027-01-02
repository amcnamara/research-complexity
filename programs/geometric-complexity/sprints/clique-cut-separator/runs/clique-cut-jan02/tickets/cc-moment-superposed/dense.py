"""Exact witness checks for disjoint and overlapping unknown backgrounds."""
from itertools import combinations, product
from random import Random


def moments(law, k):
    mat = [[0]*k for _ in range(k)]
    for atom, weight in law:
        for i in atom:
            for j in atom:
                mat[i][j] += weight
    return mat


def neighborhood(mat, v, a):
    return {i for i, row in enumerate(mat) if row[i] and mat[v][v] and
            a*row[v] >= max(row[i], mat[v][v])}


def witness(rng, weights, aligned=False):
    k, R, r, c, b = 45, 15, 4, 3, 4
    p = len(weights)
    unit = 1024*p*c
    # Two copies of the layer pattern, relabeled separately. The first
    # draw below chooses a block and the second its two nonconstant labels.
    pads, clean = [], []
    for layer in range(2):
        if not aligned or not layer:
            perm = rng.sample(range(k), k)
        else:
            perm[0], perm[11] = perm[11], perm[0]
        pad = set(perm[:R-r])
        pads.append(pad)
        for j in range(c):
            i = R-r+8*j
            for x, y in product(range(2), range(4)):
                clean.append((pad | {perm[i], perm[i+1], perm[i+2+x], perm[i+4+y]}, unit))
    mu = sum(w for _, w in clean)
    cutoff = mu//(1024*p*c)
    assert cutoff == len(clean)
    specs = []
    for index, n in enumerate(weights):
        if aligned:
            base = set(perm[:R-4])
            law = [(base | {perm[11+(4*index+z+j) % 34] for z in range(4)}, n)
                   for j in range(4)]
        else:
            law = [(set(rng.sample(range(k), R)), n) for _ in range(4)]
        specs.append((4*n, law, set.union(*(a for a, _ in law))))
    full = clean + [row for _, law, _ in specs for row in law]
    z = moments(full, k)
    e = moments(clean, k)
    h = [z[i][i] for i in range(k)]
    large = [(m, law, u) for m, law, u in specs if m >= cutoff]
    tiny = [row for m, law, _ in specs if m < cutoff for row in law]
    regions = [(mu//2, [(pad, mu//2)], pad) for pad in pads]+large
    W = set.union(*(u for _, _, u in regions))
    # This choice proves inclusion in the list. It is not the generator.
    owner = {x: max((i for i, (_, _, u) in enumerate(regions) if x in u),
                    key=lambda i: regions[i][0]) for x in W}
    seeds = []
    for i, (m, law, _) in enumerate(regions):
        rows = moments(law, k)
        selected = []
        for x in sorted(W):
            if owner[x] == i and all(2*b*b*rows[x][y] < m for y in selected):
                selected.append(x)
        assert len(selected) <= 2*b
        seeds.extend(selected)
    a = 2*b*b*(1024*p+p+2)
    covered = set().union(*(neighborhood(z, i, a) for i in seeds))
    assert W <= covered
    outside = sorted(set(range(k))-covered, key=lambda i: (h[i], i))
    assert all(e[x][x] <= e[y][y] for x, y in zip(outside, outside[1:]))
    residual = moments(tiny, k)
    assert all(z[x][y] == e[x][y]+residual[x][y] for x in outside for y in range(k))
    bins = []
    for x in outside:
        t = residual[x][x]
        if not bins or bins[-1][0] != e[x][x] or t > p*b*bins[-1][1]:
            bins.append((e[x][x], t, [x]))
        else:
            bins[-1][2].append(x)
    assert len(bins) <= 33*(p+1)
    assert all(m <= residual[x][x] <= p*b*m for _, m, xs in bins for x in xs)
    # All required strict comparisons belong to the prefixes of row scores.
    reports = [(i, None) for i in set(range(k))-set.union(*pads)]
    reports += list(zip(sorted(pads[0]-pads[1]), sorted(pads[1]-pads[0])))
    for i, j in reports:
        def score(t, x):
            return t[i][x]+(0 if j is None else t[j][x]-t[x][x])
        vals = sorted(outside, key=lambda x: (-score(z, x), x))
        good = [score(e, x) > 0 for x in vals]
        assert good == sorted(good, reverse=True)
        assert good == [score(z, x) > mu//(1024*c) for x in vals]
    return len(seeds), len(outside), len(bins)


def reductions():
    # Explicit conditional second moments and simultaneous deletion on real words.
    rng = Random(214)
    tested = 0
    for _ in range(12):
        law = [({0, 1, 2} | set(rng.sample(range(3, 14), 5)), rng.randrange(1, 10))
               for _ in range(9)]
        z = moments(law, 14)
        for v in range(14):
            for a in (1, 2):
                D = neighborhood(z, v, a)
                for T in combinations(D, a*(2*a+1)):
                    H = sum(z[x][x] for x in T)
                    Z = sum(z[x][y] for x, y in combinations(T, 2))
                    assert Z >= H
                    for x in set(range(14))-set(T):
                        assert Z-H+sum(z[x][y] for y in T) >= 0
                    tested += 1
    assert tested
    return tested


if __name__ == "__main__":
    rng = Random(389)
    # The boundary n=12 is part of the large class.
    data = [witness(rng, w) for w in product((1, 11, 12, 13, 1000000), repeat=3)]
    data.extend(witness(rng, w, True) for w in product((0, 1, 11, 12, 1000000), repeat=3))
    print("Mixtures, max seeds, max exterior size, max intervals",
          len(data), *(max(t) for t in zip(*data)))
    print("Subset deletion checks", reductions())
