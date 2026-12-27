"""Finite check of the two local charges. Only the Python standard library."""
from itertools import combinations, permutations
from random import Random

V = tuple(range(5))
E = list(combinations(V, 2))
ALL = (1 << len(E)) - 1
INC = [sum(1 << i for i, edge in enumerate(E) if u in edge) for u in V]
ORDERS = tuple(permutations(V))


def dimension(space):
    size = len(space)
    assert size and size & (size - 1) == 0
    return size.bit_length() - 1


def prune(dom):
    while True:
        accessible = [sum(1 << k for k in range(len(E))
                          if any(a >> k & 1 for a in S)) for S in dom]
        clear = 0
        for i, (u, w) in enumerate(E):
            clear |= (1 << i) & ~(accessible[u] & accessible[w])
        nxt = [{a for a in S if not a & clear} for S in dom]
        if dom == nxt:
            return dom
        dom = nxt


def fixed(dom):
    pairs = {(u, v): {(x, y) for x in dom[u] for y in dom[v]
                      if not (x ^ y) & INC[u] & INC[v]}
             for u in V for v in V if u != v}
    while True:
        nxt = {}
        index = {}
        for (u, v), rel in pairs.items():
            for a, b in rel:
                index.setdefault((u, v, a), set()).add(b)
        for (u, v), rel in pairs.items():
            nxt[u, v] = {(a, b) for a, b in rel
                         if all(index.get((u, w, a), set()) & index.get((v, w, b), set())
                                for w in V if w != u and w != v)}
        if pairs == nxt:
            break
        pairs = nxt
    out = [{x for x, _ in pairs[u, (u + 1) % len(V)]} for u in V]
    assert all(out[u] == {a for a, b in rel} and out[v] == {b for a, b in rel}
               for (u, v), rel in pairs.items())
    return out, pairs


def ordered(dom, rel):
    cost = {(u, w): dimension({a for a, b in R if b == 0})
            for (u, w), R in rel.items()}
    dim = list(map(dimension, dom))
    return min(sum(min([dim[u]] + [cost[u, w] for w in pi[:i]])
                   for i, u in enumerate(pi)) for pi in ORDERS)


def charge(dom, h):
    comps = [{i} for i in V]
    for j, (u, v) in enumerate(E):
        if any(a >> j & 1 for a in dom[u]):
            union = comps[u] | comps[v]
            for w in union:
                comps[w] = union
    tokens = [u for u in V for _ in range(dimension(dom[u]) - 1)]
    charged = sum(sum(v in comps[u] for v in tokens[:i]) >= h
                  for i, u in enumerate(tokens))
    excess = [max(0, sum(v in comps[u] for v in tokens) - h) for u in V]
    assert charged == sum(excess[u] for u in V if u == min(comps[u]))
    return charged, excess


def all_solutions(dom):
    return {s for s in range(ALL + 1) if all(s & INC[u] in dom[u] for u in V)}


def test():
    rng = Random(79357)
    changes = probes = strict_vs_exact = negatives = unique = 0
    for _ in range(140):
        orig = []
        rhs = []
        target = rng.randrange(ALL + 1)
        for m in INC:
            rhs.append(rng.randrange(ALL + 1) & m)
            S = {0, target & m}
            for _ in range(rng.randrange(5)):
                x = rng.randrange(ALL + 1) & m
                S |= {a ^ x for a in S}
            orig.append(S)
        true = all_solutions(orig)
        odd = [s for s in true if sum((a & s).bit_count() for a in rhs) % 2]
        assert not odd or len(odd) * 2 == len(true)
        negatives += bool(odd)
        unique += len(odd) == 1
        dom, rel = fixed(orig)
        assert all_solutions(dom) == true
        q = ordered(dom, rel)
        assert q >= dimension(true)
        strict_vs_exact += q > dimension(true)
        before = [charge(dom, h) for h in range(5)]
        for u, m in enumerate(INC):
            # Every local functional on (s,r) restricts to a slope functional.
            for f in range(1, ALL + 1):
                if f & ~m:
                    continue
                probes += 1
                trial = list(dom)
                trial[u] = {a for a in dom[u] if (f & a).bit_count() % 2 == 0}
                lost = trial[u] != dom[u]
                changes += lost
                if lost:
                    assert ordered(*fixed(trial)) < q
                else:
                    assert fixed(trial) == (dom, rel)
                cut = prune(trial)
                for h, (t, excess) in enumerate(before):
                    assert (charge(cut, h)[0] < t) == (lost and excess[u] > 0)
            trial = list(dom)
            trial[u] = {0}
            for h, (t, excess) in enumerate(before):
                assert (charge(prune(trial), h)[0] < t) == (excess[u] > 0)
    print("K5 words 140, negatives", negatives, "unique", unique,
          "probes", probes, "losses", changes, "Q above dimension", strict_vs_exact)


if __name__ == "__main__":
    test()
