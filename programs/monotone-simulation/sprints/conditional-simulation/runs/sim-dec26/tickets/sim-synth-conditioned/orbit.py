"""Replay intrinsic roles, symmetric multiplicities and exterior additions."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial
from random import Random


def edges(nodes):
    return set(combinations(sorted(nodes), 2))


def degree(graph, x):
    return sum(x in e for e in graph)


def check(v, t):
    rnd = Random(8200*v + t)
    k, l = (v+1)//2, (t+1)//2
    r, m, h = comb(v, 2), comb(t, 2), comb(l, 2)
    a, cap = r//2, (3*v)//8
    padding = set(range(k-l))
    panel = set(range(k-l, k-l+t))
    core = padding | panel
    exterior = set(range(v))-core
    fixed = edges(core)-edges(panel)
    optional = sorted(edges(range(v))-edges(core))
    for _ in range(50000):
        fill = set(rnd.sample(optional, a-h-len(fixed)))
        if all(degree(fill, x) <= cap for x in exterior):
            break
    else:
        raise AssertionError("no sample under the degree cap")
    assert min(degree(fixed, x) for x in core) > cap
    assert len(fixed | fill)+h == a

    # Fix the core and the exterior assignment and count all arrangements
    # of the panel labels together with all its minimal positives.
    counts = Counter()
    for perm in permutations(sorted(panel)):
        for inside in combinations(range(t), l):
            high = {perm[i] for i in inside}
            word = fixed | edges(high) | fill
            intrinsic = {x for x in range(v) if degree(word, x) > cap}
            assert intrinsic == core
            reduced = word & edges(intrinsic)
            assert padding == {x for x in intrinsic if degree(reduced, x) == len(core)-1}
            assert high == {x for x in intrinsic if degree(reduced, x) == k-1}
            counts[frozenset(reduced)] += 1
    assert len(counts) == comb(t, l) and set(counts.values()) == {factorial(t)}

    added = []
    for x in sorted(exterior):
        available = [(i, x) for i in sorted(padding) if (i, x) not in fill]
        assert len(available) >= v//10
        added += available[:v//10]
    assert len(set(added)) == len(added) >= r//12 + h
    assert max(degree(fill | set(added), x) for x in exterior) < k-1
    rows = 0
    for size in range(m+1):
        for z in combinations(sorted(edges(panel)), size):
            if any(edges(sub).issubset(z) for sub in combinations(panel, l)):
                continue
            # Only exterior degrees can affect whether a new clique enters.
            # Every prefix is safe by the final degree bound.
            base = fixed | fill | set(z)
            prior = base
            for d in range(m-h, r//12 + 1):
                nadd = h+d-size
                assert 0 <= nadd <= len(added)
                current = base | set(added[:nadd])
                assert prior <= current and len(current) == a+d
                prior = current
                rows += 1
    return sum(counts.values()), rows


if __name__ == "__main__":
    tests = [check(*args) for args in ((21, 3), (41, 4), (51, 5))]
    print("role arrangements, false extensions", [sum(c) for c in zip(*tests)])
