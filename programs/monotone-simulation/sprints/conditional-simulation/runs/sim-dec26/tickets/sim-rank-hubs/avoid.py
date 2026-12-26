"""Controls for the shared-set construction and the star counterexample."""

from itertools import combinations
from math import comb
from random import Random


def star(v, graph):
    counts = [0] * v
    for i, j, k in combinations(range(v), 3):
        if (i, j) in graph and (i, k) in graph and (j, k) in graph:
            for a in (i, j, k):
                counts[a] += 1
    return max(counts) >= comb((v+1)//2 - 1, 2)


def old_family():
    cases = adverse = 0
    for v in range(6, 13):
        h = (v+1)//2
        core = set(combinations(range(h), 2))
        optional = list(combinations(range(h, v-1), 2))
        for mask in range(1 << len(optional)):
            x = core | {e for i, e in enumerate(optional) if mask & (1 << i)}
            assert star(v, x)
            for e in core:
                assert not star(v, x - {e})
            cases += 1 + len(core)
    for v in range(7, 53):
        # Each part of the base graph has no internal edge.
        graph = {(i, j) for i, j in combinations(range(v), 2)
                 if i == 0 or i <= (v-1)//2 < j}
        assert (v+1)//2 > 3 and star(v, graph)
        adverse += 1
    return cases, adverse


def dense_pool():
    # A fixed union of two large exceptional cliques. Free edges between
    # the two parts have high minimum degree in the chosen pool. Exercise
    # the proof with Delta the actual minimum degree and a small exterior.
    rng = Random(34848)
    v, m, t = 256, 128, 5
    fixed = {e for e in combinations(range(m), 2) if e[0] % 2 == e[1] % 2}
    free = sorted(set(combinations(range(m), 2)) - fixed)
    assert len(free) == 64**2 and t <= 64//8
    fewest_missing, fewest_optional = m, len(free)
    for _ in range(100):
        ext = set(rng.sample(range(m), t))
        core = set(range(m)) - ext
        forced = {f for f in free if core.issuperset(f)}
        assert 2 * len(forced) >= (m-t) * (64-t)
        missing = {i: 0 for i in ext}
        opt = set()
        for e in free:
            if e in forced:
                continue
            mark = rng.randrange(3)
            if mark == 2:
                opt.add(e)
            elif mark == 0 and len(ext.intersection(e)) == 1:
                i, = ext.intersection(e)
                missing[i] += 1
        fewest_missing = min(fewest_missing, min(missing.values()))
        fewest_optional = min(fewest_optional, len(opt))
        assert min(missing.values()) > t
        assert 6 * len(opt) >= t * (64-t)
        assert not (forced | opt) & fixed
        assert 0 <= (v//2 - len(core)) <= v-m
    return fewest_missing, fewest_optional


if __name__ == "__main__":
    print("disjoint cases, tripartite adverse examples", old_family())
    print("minimum missing and minimum optional counts", dense_pool())
