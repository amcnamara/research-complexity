"""Exact orbit and deletion checks in a small radius-one named model.

The six names form one class. A record stores centre, single neighbour and
preorder rank. The two versions use strict order and nontrivial ties.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import permutations
from math import factorial, perm

N = 6
names = tuple(range(N))
K = 3


def ranks(entries):
    renumber = {r: i for i, r in enumerate(sorted({r for _, _, r in entries}))}
    return tuple(sorted((u, v, renumber[r]) for u, v, r in entries))


def renamed(e, p):
    return tuple(sorted((p[u], p[v], r) for u, v, r in e))


def visible(e):
    return {x for u, v, _ in e for x in (u, v)}


def templates(k, tied):
    # Four templates ordered in their index order, with shared spare nodes
    # for indices 0 and 2, and for 1 and 3. No centre occurs as a spare.
    law = Counter()
    for sel in permutations(range(4), k):
        sites = sorted({i % 2 for i in sel})
        weight = F(1, perm(4, k)*perm(N-k, len(sites)))
        for labels in permutations(names[k:], len(sites)):
            f = dict(zip(sites, labels))
            law[ranks([(u, f[i % 2], i // (1 + tied)) for u, i in enumerate(sel)])] += weight
    return law


def honest(k, tied):
    # Uniformly labelled perfect matching, with an order on the original
    # vertices. Its restrictions never have two identical neighbour names.
    law = Counter()
    for p in permutations(names):
        law[ranks([(p[i], p[i ^ 1], i // (1 + tied))
                   for i in names if p[i] < k])] += F(1, factorial(N))
    return law


def mix(a, b):
    return Counter({e: (3*a[e]+b[e])/4 for e in a.keys() | b.keys()})


def prune(mu):
    good = Counter({e: w for e, w in mu.items() if len({v for _, v, _ in e}) == len(e)})
    mass = sum(good.values())
    assert mass
    return Counter({e: w/mass for e, w in good.items()}), 1-mass


def drop(e, x):
    # After restriction move the dropped name to the last old centre index.
    y = len(e)-1
    trans = {u: u for u in names}
    trans[x], trans[y] = y, x
    return renamed(ranks([(u, v, r) for u, v, r in e if u != x]), trans)


def project(mu, x):
    out = Counter()
    for e, w in mu.items():
        out[drop(e, x)] += w
    return out


def tv(a, b):
    return sum(abs(a[e] - b[e]) for e in a.keys() | b.keys())/2


@cache
def canonical(e):
    k = len(e)
    return min(renamed(e, i+j)
               for i in permutations(names[:k]) for j in permutations(names[k:]))


def autos(e):
    sites = visible(e)
    vertices = tuple(sorted(sites))
    for image in permutations(vertices):
        f = dict(zip(vertices, image))
        if renamed(e, f) == e:
            yield f


def weights(e):
    k = len(e)
    a = len(visible(e))
    maps = list(autos(e))
    mass = F(factorial(k)*perm(N-k, a-k), len(maps))
    weight = Counter({(): mass * F(N-a, N-k)})
    for v in visible(e) - set(range(k)):
        orb = tuple(sorted({f[v] for f in maps}))
        weight[orb] = mass * F(len(orb), N-k)
    assert all(z.denominator == 1 for z in weight.values())
    return mass, weight


def position(e, x):
    if x not in visible(e):
        return ()
    key = canonical(e)
    return tuple(sorted({p[x] for i in permutations(names[:x])
                         for j in permutations(names[x:])
                         if renamed(e, (p := i+j)) == key}))


def grouped(parent, child, x, stats):
    buckets = defaultdict(list)
    for e in parent:
        buckets[canonical(e), position(e, x)].append(e)
    all_ext = defaultdict(list)
    for f in child:
        old = drop(f, x)
        assert old in parent
        all_ext[old].append(f)
    total, norm, combined = F(0), F(0), F(0)
    for key in {canonical(e) for e in parent}:
        m, h = weights(key)
        norm += m*parent[key]
        signed = F(0)
        assert sum(h.values()) == m
        for case, multiplicity in h.items():
            if not multiplicity:
                continue
            events = buckets[key, case]
            assert len(events) == multiplicity
            e = events[0]
            direct, folded = Counter(), Counter()
            free = sorted(set(names) - visible(e) - {x})
            for f in all_ext[e]:
                entry = canonical(f)
                direct[entry] += 1
                fresh = visible(f).intersection(free)
                # At radius one with degree one there is at most one fresh
                # neighbour. The specified centre never enters the weight.
                if not fresh:
                    folded[entry] += 1
                elif fresh == {free[0]}:
                    folded[entry] += len(free)
            assert direct == folded
            difference = parent[key] - sum(c*child[idx] for idx, c in folded.items())
            for event in events:
                assert difference == parent[event] - sum(child[f] for f in all_ext[event])
            signed += multiplicity*difference
            total += multiplicity*abs(difference)
            stats["cases"] += 1
            stats["visible"] += bool(case)
            stats["nonsingleton"] += len(case) > 1
        combined += abs(signed)
    assert norm == 1
    stats["premature summation changed TV"] += combined != total
    return total/2


def run(tied, stats):
    p = [honest(i, tied) for i in range(K+1)]
    q = [templates(i, tied) for i in range(K+1)]
    mixlaw = [mix(a, b) for a, b in zip(p, q)]
    clean, loss = zip(*(prune(mu) for mu in mixlaw))
    for k in range(K):
        hit = sum((w for e, w in q[k].items() if k in visible(e)), F(0))
        assert hit == sum(w*F(len(visible(e))-k, N-k) for e, w in q[k].items())
        err = hit/4
        for x in range(k+1):
            assert p[k] == project(p[k+1], x)
            assert tv(q[k], project(q[k+1], x)) == hit
            assert tv(mixlaw[k], project(mixlaw[k+1], x)) == err
            actual = tv(clean[k], project(clean[k+1], x))
            bound = (err + max(0, loss[k+1]-loss[k]))/(1-min(loss[k], loss[k+1]))
            assert actual <= bound <= err + loss[k+1]
            stats["deletions"] += 1
        for family in (mixlaw, clean):
            assert grouped(family[k], family[k+1], k, stats) == tv(
                family[k], project(family[k+1], k))
        print("ties, parent, hit, TV, child loss, new TV", tied, k, hit, err, loss[k+1], actual)


if __name__ == '__main__':
    statistics = Counter()
    for mode in (False, True):
        run(mode, statistics)
    print(sorted(statistics.items()))
    assert all(statistics[k] for k in (
        "cases", "visible", "nonsingleton", "premature summation changed TV"))
