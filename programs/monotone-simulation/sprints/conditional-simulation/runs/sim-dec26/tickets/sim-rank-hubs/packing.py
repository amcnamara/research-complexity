"""Exact integer rescaling of packing paths and checks of simultaneous gains.

Small finite vertex capacities stress saturation. They are deliberately not
the asymptotic capacities of the concentration proof.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def edge(a, b):
    return tuple(sorted((a, b)))


def value(term, x):
    # A conjunction, disjunction or intermediate count.
    _, threshold, parts = term
    return sum(e in x for e in parts) >= threshold


def score(terms, x):
    return sum(w for w, t, a in terms if sum(e in x for e in a) >= t)


def path(terms, tau, core, x, available, consumed, budget, rng):
    # All amounts are multiplied by tau. A full pivot thus has load tau.
    nround = 2 * max(len(a) for _, _, a in terms)
    endpoints = [set().union(*a) for _, _, a in terms]
    residual = {(f, j): w for j, (w, _, a) in enumerate(terms) for f in a}
    losses = Counter()
    for j, (w, _, a) in enumerate(terms):
        for f in a:
            if value(terms[j], x) and not value(terms[j], x - {f}):
                losses[f] += w
    anchors = set()
    maximum = Counter()
    spent = Counter()
    hits = Counter()
    for i in range(nround):
        if not residual:
            break
        cap = max(1, budget // (i+1)) * tau
        vload, load = Counter(), Counter()
        pending, success = {}, defaultdict(dict)
        hits["rounds"] += 1
        for (f, j), mass in residual.items():
            if not anchors.isdisjoint(f):
                continue
            w, t, a = terms[j]
            inner = {e for e in a if anchors.issuperset(e)}
            free = [e for e in a if e not in inner and e != f]
            on = t - 1 - len(inner & x)
            if not 0 <= on <= len(free):
                assert not (value(terms[j], x) and not value(terms[j], x - {f}))
                continue
            outside = endpoints[j] - anchors
            z = min(mass, tau - load[f], min(cap - vload[v] for v in outside))
            assert 0 <= z <= w and len(outside) <= nround-i
            load[f] += z
            for v in outside:
                vload[v] += z
            if z < mass:
                pending[f, j] = mass - z
                hits["partial"] += z > 0
            # Fix a witness independently of the random outside marks.
            if (z and core.isdisjoint(outside) and f in available and
                    all(e in x and e not in available for e in free[:on]) and
                    all(e not in x and e not in available for e in free[on:])):
                success[f][j] = z

        used = set()
        for f, entries in success.items():
            assert used.isdisjoint(entries)
            used.update(entries)
            for j in entries:
                assert not value(terms[j], x - consumed)
            hits["success"] += len(entries)

        # Select an actual deletion avoiding the node's anchor set.
        deletable = [f for f in combinations(sorted(core), 2) if anchors.isdisjoint(f)]
        if deletable and success:
            e = rng.choice(deletable)
            after = x - {e}
            fresh = sorted(success.keys() - consumed)
            for pivots in [fresh, fresh[::2]]:
                extra = set(rng.sample(sorted(available - consumed), min(3, len(available-consumed))))
                y = after | set(pivots) | extra
                pay = sum(sum(success[f].values()) for f in pivots)
                for f in pivots:
                    for j in success[f]:
                        assert not value(terms[j], after) and value(terms[j], y)
                assert score(terms, y) - score(terms, after) >= pay
                hits["payments"] += bool(pay)

        for f, z in load.items():
            maximum[f] = max(maximum[f], z)
            spent[f] += z
        new = {v for v, z in vload.items() if z == cap}
        residual = {}
        for (f, j), left in pending.items():
            if load[f] < tau:
                assert new & (endpoints[j] - anchors)
                residual[f, j] = left
        anchors.update(new)

    for f, decrease in losses.items():
        if decrease >= tau and anchors.isdisjoint(f):
            assert spent[f] >= tau and maximum[f] * nround >= tau
            hits["charged"] += 1
    assert all(not anchors.isdisjoint(f) for f, _ in residual)
    return hits


def trials():
    rng = Random(931042)
    total = Counter()
    n = 22
    edges = list(combinations(range(n), 2))
    for test in range(48):
        core = set(rng.sample(range(n), n // 2))
        base = set(combinations(sorted(core), 2))
        available = set()
        for e in edges:
            if e not in base:
                mark = rng.randrange(3)
                if mark == 1:
                    base.add(e)
                if mark == 2:
                    available.add(e)
        consumed = {e for e in sorted(available) if rng.randrange(5) == 0}
        x = base | consumed
        # Arbitrary overlap. Include cases where every edge is in 20 triangles.
        if test % 3 == 0:
            pieces = [tuple(combinations(t, 2)) for t in combinations(range(n), 3)]
        elif test % 3 == 1:
            pieces = [tuple(rng.sample(edges, 3)) for _ in range(650)]
        else:
            pieces = [(edge(0, 1), edge(1, i), edge(i, j))
                      for i, j in combinations(range(2, n), 2)]
        terms = [(1 if test % 2 else 2 ** rng.choice([0, 1, 3, 12, 50]),
                  3 if test % 3 == 0 else rng.randint(1, 3), a) for a in pieces]
        rng.shuffle(terms)
        for tau, cap in product([1, 8, 64, 2**50], (17, 180)):
            total.update(path(terms, tau, core, x, available, consumed, cap, rng))
            total["paths"] += 1
    assert min(total[k] for k in ["paths", "partial", "charged", "success", "payments"]) > 0
    return dict(sorted(total.items()))


if __name__ == "__main__":
    print(trials())
