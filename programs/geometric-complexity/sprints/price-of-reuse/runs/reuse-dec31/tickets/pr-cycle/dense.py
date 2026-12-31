"""Reconstruct four products on compatible subpools of exact finite trees."""
from fractions import Fraction as F
from itertools import product
from random import Random

from cycles import witness
from tree import dist

KAPPA = F(1, 4)
RHO = KAPPA**2 / 81  # weaker than kappa^2/(9e^2), for rational replay


def matrix_entry(e, f, d):
    row, _ = e
    _, leaf = f
    val = 0
    for x, y in zip(row, leaf):
        val = d*d*val + dist(x, y)
    return val


def assemble(pool, d):
    occupied = set()
    for row, leaf in pool:
        occupied.update(leaf[:i] for i in range(len(row)+1, len(leaf)+1))
    handled = [(row, leaf) for row, leaf in pool if leaf[:len(row)] in occupied]
    rest = [e for e in pool if e not in handled]
    groups = [handled, [], [], []]
    color = {}
    for node in sorted({row[:-1] for row, _ in rest}, key=len):
        reached = {r[:-1] for r, leaf in rest
                   if len(r) <= len(node) and leaf[:len(node)-1] == node[:-1]}
        assert len(reached) <= 2
        color[node] = min({1, 2, 3} - {color[u] for u in reached})
    for e in rest:
        groups[color[e[0][:-1]]].append(e)
    checks = 0
    for c, group in enumerate(groups):
        keep = occupied if not c else {
            leaf[:j] for row, leaf in group for j in range(len(row)+1, len(leaf)+1)
        }
        factors = {}
        for node in {row[:-1] for row, _ in group}:
            size = len(node)
            scale = F(1, d ** sum(node[:i] not in keep for i in range(1, size+1)))
            part = [e for e in group if e[0][:-1] == node]
            diag = [matrix_entry(e, e, d) for e in part]
            if c:
                a = [[matrix_entry(e, f, d) for f in part] for e in part]
                u, v = witness(a, [RHO * s for s in diag])
                largest = max(v)
                u, v = [s * largest for s in u], [s / largest for s in v]
            else:
                u, v = [KAPPA * s for s in diag], [F(1)] * len(diag)
            for e, x, y in zip(part, u, v):
                assert x <= d and y <= 1
                factors[e] = (x / scale, y * scale)
        for e in group:
            assert factors[e][0] * factors[e][1] >= RHO * matrix_entry(e, e, d)
            for f in group:
                assert factors[e][0] * factors[f][1] <= matrix_entry(e, f, d)
                checks += 1
    assert sum(map(len, groups)) == len(pool)
    return checks, [len(g) for g in groups]


def run():
    rng = Random(735)
    checked = 0
    counts = [0] * 4
    for d, t in [(2, 3), (3, 6), (6, 8)]:
        for trial in range(12):
            # Use a few shared stems to exercise both reached and unreached children.
            leaves = [tuple(rng.randrange(2**d) for _ in range(t)) for _ in range(14)]
            if d == 2:
                leaves = list(product(range(4), repeat=t))
            candidates = [(leaf[:h] + (x,), leaf) for leaf in leaves for h in range(t)
                          for x in range(2**d) if x != leaf[h]]
            rng.shuffle(candidates)
            pool = []
            for e in candidates[:300]:
                if e not in pool and all(
                    matrix_entry(e, f, d) * matrix_entry(f, e, d)
                    >= KAPPA * matrix_entry(e, e, d) * matrix_entry(f, f, d)
                    for f in pool
                ):
                    pool.append(e)
            checks, sizes = assemble(pool, d)
            checked += checks
            counts = [a+b for a, b in zip(counts, sizes)]
    assert min(counts) > 0
    print("36 pools, class counts", counts, "within-class crosses", checked)


if __name__ == "__main__":
    run()
