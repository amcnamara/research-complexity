"""Exact incidence checks for transfer.md and switches.md. No external packages."""

from collections import Counter
from itertools import combinations, product
from math import comb


def group_chain(bits):
    """Masks before the positive embedding. All weights in integer units."""
    m = len(bits)+1
    r = 2*m+3
    A, B, C = 0, 2, 4
    edges = [[6+4*j+b for b in range(4)] for j in range(m)]
    pads = list(range(6+4*m, 6+5*m))
    groups = [[0, 1], [2, 3], [4, 5]] + edges + [[p] for p in pads]
    assert len(groups) == r and pads[-1] < 3*r
    # Walsh characters supported on unions of at most two observed groups.
    subsets = set()
    scopes = [{j, j+1} for j in range(m)]
    for u, v in combinations(scopes, 2):
        for d in range(5):
            subsets.update(combinations(sorted(u | v), d))
    # Order the union explicitly. Both distinguished paths have equal mass.
    n = 1 << (m+1)
    cost = len(subsets)+1
    total = n*cost
    flip = (0,)+bits
    path = [0]
    for bit in flip:
        path.append(path[-1] ^ bit)

    def word(x):
        idx = [2*(x[j] ^ flip[j]) + x[j+1] for j in range(m)]
        return [B+x[0], C+x[-1]] + [g[i] for g, i in zip(edges, idx)] + pads

    def character(x, s):
        return (-1)**sum(x[j] for j in s)

    baseline, combined, active = Counter(), Counter(), Counter()

    def record(c, row, mass):
        for size in (1, 2):
            for key in combinations(row, size):
                c[key] += mass

    for x in product((0, 1), repeat=m+1):
        projected = sum(character(path, s)*character(x, s)
                        for s in subsets if len(s) % 2 == 0)
        assert cost-projected > 0
        record(baseline, word(x), cost)
        record(combined, [A+1]+word(x), cost-projected)
    for x in (path, [1-v for v in path]):
        record(active, word(x), n//2)
        record(combined, [A]+word(x), n//2)
    for key, p in baseline.items():
        assert combined[key] == p
    assert sum(p for key, p in combined.items() if len(key) == 2) == comb(r, 2)*total
    assert combined[A,] == n and combined[A, B] == combined[A, C] == n//2
    observed = active[B, C]
    assert observed == (n//2 if sum(bits) % 2 == 0 else 0)
    # The support inherited by a safe child for A. Impossible pairs use
    # original group zeros, even though the positive image has no zero edge.
    prev = B
    mass = n//2
    for j, edge in enumerate(edges):
        lo, hi = edge[0], edge[3]
        assert combined[A, edge[1]] == combined[A, edge[2]] == 0
        assert combined[A, lo] == combined[A, hi] == n//2
        assert not combined[prev, lo if flip[j] else hi]
        if j:
            assert not combined[prev+3, hi if flip[j] else lo]
        else:
            assert not combined[B+1, lo]
        mass = n//2-mass if flip[j] else mass
        assert active[B, lo] == mass
        prev = lo
    assert not combined[C, prev+3] and not combined[C+1, prev]
    assert mass == observed
    for i in range(3*r):
        assert sum(combined[tuple(sorted((i, j)))] for j in range(3*r)
                   if i != j) == (r-1)*combined[i,]
    return combined, edges, observed, total


def switches(l):
    first, edges, _, total = group_chain((0,)*l)
    changes = [set(product(g, h)) for g, h in zip(edges, edges[1:])]
    outputs = []
    for bits in product((0, 1), repeat=l):
        row, _, t, n = group_chain(bits)
        assert n == total
        diff = {e for e in set(first) | set(row) if first[e] != row[e]}
        assert diff == set().union(*(b for b, x in zip(changes, bits) if x))
        assert not any(min(e) < 6 for e in diff)
        outputs.append((bits, t))
    # Orthogonality to every character missing a switch.
    for d in range(l):
        for s in combinations(range(l), d):
            assert not sum((-1)**sum(x[i] for i in s)*(2*t-outputs[0][1])
                           for x, t in outputs)
    return len(outputs)


def slot_expansion():
    # An affine map on arbitrary signed pairs, including zero.
    r, k = 3, 9
    old = list(combinations(range(k), 2))
    R = 2*r*r
    labels = [(p, i) for p in range(r) for i in range(k)]
    padding = list(range(len(labels), len(labels)+R-r))
    assert padding[-1] < 3*R
    cases = [[0]*len(old), [(-1)**j*(j+1) for j in range(len(old))],
             [int(i < 3 and j < 3)+2*int(i >= 5 and j <= 7) for i, j in old]]
    for values in cases:
        y = dict(zip(old, values))
        inc = [sum(y[e] for e in old if i in e) for i in range(k)]
        mass = 2*sum(values)
        row = Counter()
        for a, b in combinations(range(3*R), 2):
            if b < len(labels):
                p, i = labels[a]
                q, j = labels[b]
                if i != j and p != q:
                    row[a, b] = y[tuple(sorted((i, j)))]
            elif b in padding:
                row[a, b] = inc[labels[a][1]] if a < len(labels) else mass
        assert sum(row.values()) == comb(R, 2)*mass
        for i in range(3*R):
            expected = inc[labels[i][1]] if i < len(labels) else mass if i in padding else 0
            assert sum(v for e, v in row.items() if i in e) == (R-1)*expected
        for word in product((0, 1), repeat=k):
            cut = {a for a, (_, i) in enumerate(labels) if word[i]}
            image = mass-sum(inc[labels[a][1]] for a in cut)
            image += sum(v for (a, b), v in row.items() if a in cut and b in cut)
            root = mass-r*sum(v*x for v, x in zip(inc, word))
            root += r*(r-1)*sum(v*word[i]*word[j] for (i, j), v in y.items())
            assert image == root
    return len(cases)*(1 << k)


def hidden_triangle(width):
    """Baseline and every choice of the three triangle groups."""
    rows = list(product(range(width), repeat=3))
    pools = [[3+p*width+i for i in range(width)] for p in range(3)]

    def law(choice, flip):
        moments, triple = Counter(), 0
        for bits in product((0, 1), repeat=3*width+3):
            u, v, w = bits[:3]
            special = [(u, v), (v, w), (w, u ^ flip)]
            flags = [i ^ j for i, j in special]
            triple += int(not any(flags))
            mask = [(i, b) for i, b in enumerate(flags)]
            for p, pool in enumerate(pools):
                for i, g in enumerate(pool):
                    a, b = special[p] if i == choice[p] else (bits[g], bits[g] ^ flags[p])
                    mask.append((g, 2*a+b))
            moments.update(combinations(mask, 2))
        return moments, triple

    ref, _ = law([-1]*3, 0)
    for choice in rows:
        chosen = [pool[i] for pool, i in zip(pools, choice)]
        for flip in (0, 1):
            obs, t = law(choice, flip)
            assert t == (0 if flip else 2**(3*width+1))
            touched = {(i, j) for (i, a), (j, b) in set(ref) | set(obs)
                       if ref[(i, a), (j, b)] != obs[(i, a), (j, b)]}
            assert touched == set(combinations(chosen, 2))
            for u, v, w in product(range(4), repeat=3):
                xyz = tuple(zip(chosen, (u, v, w)))
                if all(obs[pair] for pair in combinations(xyz, 2)):
                    assert (u//2 ^ u%2 ^ v//2 ^ v%2 ^ w//2 ^ w%2) == flip
    return 2*len(rows)


if __name__ == "__main__":
    print(sum(switches(l) for l in range(2, 7)), "switch settings passed")
    print(slot_expansion(), "signed slot readings passed")
    print(hidden_triangle(2), "hidden triangles passed")
