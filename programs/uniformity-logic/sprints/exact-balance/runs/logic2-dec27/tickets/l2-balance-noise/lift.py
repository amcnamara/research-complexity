"""Exact tests of the partial-law lemma, independent of any compiler."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb


def subsets(s, k=None):
    for r in range(1 + (len(s) if k is None else k)):
        yield from map(frozenset, combinations(sorted(s), r))


def restrict(y, s):
    """Keep payloads, restrict a total preorder and remove gaps in its ranks."""
    keep = [(i, a, t) for i, a, t in y if i in s]
    ranks = {t: j for j, t in enumerate(sorted({t for _, _, t in keep}))}
    return tuple((i, a, ranks[t]) for i, a, t in keep)


def project(p, s):
    out = defaultdict(F)
    for y, w in p.items():
        out[restrict(y, s)] += w
    return {y: w for y, w in out.items() if w}


def tv(p, q):
    return sum(abs(p.get(y, 0) - q.get(y, 0)) for y in p.keys() | q.keys()) / 2


def answer(s, rare):
    # Names 0 and 1 are tied unless rare. On the rare extension with
    # one further index x, name 2 reports x, incompatible across x.
    key = max(s, default=0) if rare else 0
    return restrict([(i, key if i == 2 else 0, i if rare else 0) for i in s], s)


def stress(n, k, alternating):
    eps = F(1, 2**200)
    names = frozenset(range(n))
    pair = frozenset([0, 1])
    parent = pair | {2}
    tables = {}
    for s in subsets(names, k):
        p = eps if (pair <= s and (len(s) % 2 if alternating else parent < s)) else F(0)
        tables[s] = {answer(s, False): 1 - p}
        if p:
            tables[s][answer(s, True)] = p
    assert max(tv(project(q, s - {i}), tables[s - {i}])
               for s, q in tables.items() for i in s) == eps
    assert answer(pair, True) not in tables[pair]

    signed, correction = {}, defaultdict(F)
    sharp = 0
    for s in tables:
        h = defaultdict(F)
        for u in subsets(s):
            for v in subsets(s - u):
                for y, w in project(tables[u | v], u).items():
                    h[y] += (-1)**len(v) * w
            block = {y: w for y, w in h.items()
                     if frozenset(i for i, _, _ in y) == u and w}
            if s == u:
                assert block == tables[s]
                continue
            assert sum(block.values()) == 0
            debt = sum(-w for w in block.values() if w < 0)
            assert debt <= 2**(len(s - u) - 1) * eps
            if u == pair and len(s) == k and debt == 2**(k - 3) * eps:
                sharp += 1
            for y, w in block.items():
                if w < 0:
                    correction[y] -= w
        signed[s] = {y: w for y, w in h.items() if w}
    if alternating:
        assert sharp == comb(n - 2, k - 2)
    cost = sum(correction.values())
    cap = eps * sum(comb(n, i) * (3**i - 1) for i in range(k + 1)) / 2
    assert 0 < cost <= cap <= eps * 4**n / 2
    repaired = {}
    for s, p in signed.items():
        h = defaultdict(F, p)
        for y, w in project(correction, s).items():
            h[y] += w
        q = repaired[s] = {y: w / (1 + cost) for y, w in h.items() if w}
        assert min(q.values()) > 0 and sum(q.values()) == 1
        for y, w in tables[s].items():
            assert q[y] >= w / (1 + cost)
        assert sum(w for y, w in q.items() if len(y) < len(s)) <= cost / (1 + cost)
        assert tv(q, tables[s]) <= cost / (1 + cost)
        for i in s:
            assert project(p, s - {i}) == signed[s - {i}]
            assert project(q, s - {i}) == repaired[s - {i}]

    if not alternating:
        # Revisit a null parent in every order, always charging the
        # same unconditional bound. Conflicting reports are disjoint.
        seen = set()
        for x in list(range(3, n)) * 100:
            s = parent | {x}
            y = restrict(answer(s, True), parent)
            assert y not in tables[parent]
            assert repaired[parent][y] >= eps / (1 + cost)
            assert project(repaired[s], parent) == repaired[parent]
            seen.add(y)
        assert len(seen) == n - 3
        assert sum(repaired[parent][y] for y in seen) <= cost / (1 + cost)
        if k == 5:
            # Lists of length one, keyed by the extra name. Always
            # project back to the same three-name base. Replacing the
            # key leaves that base's actual payload unchanged.
            paid = 0
            for old, new, nxt in combinations(range(n-1, 2, -1), 3):
                src = parent | {old}
                dst = parent | {new}
                joint = src | dst
                y = answer(joint, True)
                earlier = restrict(y, dst)
                anchor = restrict(y, parent)
                assert restrict(y, src) == answer(src, True)
                assert old > new > nxt and earlier not in tables[dst]
                assert repaired[joint][y] <= repaired[dst][earlier] <= repaired[parent][anchor]
                # A second replacement preserving this base cannot
                # stay fully active. The next question pays for it.
                trial = dst | {nxt}
                extensions = [(z, w) for z, w in repaired[trial].items()
                              if restrict(z, dst) == earlier]
                assert all(len(z) < k for z, _ in extensions)
                lost = sum(w for _, w in extensions)
                assert 0 < lost == repaired[dst][earlier] <= cost / (1 + cost)
                paid += lost
            assert paid <= comb(n - 3, 3) * cost / (1 + cost)
            print("decreasing triples with a null intermediate list", comb(n - 3, 3))
    print(f"{n=} {k=} {alternating=} tables={len(tables)} "
          f"deletions={sum(map(len, tables))} cost/eps={cost / eps} "
          f"cap/eps={cap / eps} sharp_pair_blocks={sharp}")


if __name__ == "__main__":
    stress(8, 5, False)
    stress(8, 5, True)
    stress(6, 6, False)
    stress(6, 6, True)
