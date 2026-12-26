"""Finite structural checks for weight.md. The universal old padding,
the exterior and their unchanged links cancel on both sides."""
from itertools import combinations, product
from math import comb
from random import Random


def pairs(vertices):
    return set(combinations(sorted(vertices), 2))


def edge(a, b):
    return min(a, b), max(a, b)


def degrees(vertices, edges):
    result = dict.fromkeys(vertices, 0)
    for a, b in edges:
        if a in result:
            result[a] += 1
        if b in result:
            result[b] += 1
    return result


def altered(seed, mode):
    rnd = Random(seed)
    ell, s, q = 128, 22, 12
    n, d = q//2, (q//2+1)//2+1
    clique = set(range(ell))
    extra = set(range(ell, ell+s))
    active = clique | extra
    residual = set(range(ell+s, 2*ell))
    # Original true examples range from the matching to saturation.
    missing = set()
    for i, x in enumerate(sorted(extra)):
        if mode == 0:
            missing.add(edge(i, x))
        elif mode == 1:
            missing.update(edge(x, k) for k in range(s))
        else:
            count = rnd.randrange(1, s+1)
            missing.update(edge(x, k) for k in rnd.sample(sorted(clique), count))
    if mode == 3:
        deg = degrees(active, missing)
        for x, y in sorted(pairs(extra)):
            if max(deg[x], deg[y]) < s:
                missing.add((x, y))
                deg[x] += 1
                deg[y] += 1
    outside = sorted(pairs(active | residual) - pairs(active))
    loose = set(rnd.sample(outside, len(missing)-s))
    assert max(degrees(residual, loose).values()) < ell-10
    inc = degrees(active, loose)
    block = set(sorted(extra, key=lambda x: (inc[x], x))[:q])
    dummy = set(sorted(clique, key=lambda x: (inc[x], x))[:d])
    hard = block | dummy
    var = set(sorted(block)[:n])
    removed = {e for e in loose if hard.intersection(e)}
    assert len(removed) <= 2*q*s
    rem = extra-block
    other = clique-dummy
    bad = {e for e in missing if not hard.intersection(e)}
    targets = dict(zip(sorted(rem), sorted(other, reverse=True)))
    for x, y in targets.items():
        if edge(x, y) in bad:
            continue
        incident = sorted(e for e in bad if x in e)
        if len(incident) == s:
            bad.remove(incident[0])
        bad.add(edge(x, y))
    assert all(edge(x, y) in bad for x, y in targets.items())
    base = bad | pairs(block) | pairs(dummy)
    assert max(degrees(active, base).values()) <= s
    assert all(len(hard.intersection(e)) != 1 for e in base)
    plus = minus = worst = 0
    for i in range(comb(n, 2)+1):
        # This choice uses the weight, never the positions of the i highs.
        need = len(base)-i-s
        assert need > 0
        new = loose-removed
        low = degrees(residual, new)
        cold = set(sorted(x for x in residual if low[x] <= ell//4)[:ell//4])
        assert len(cold) == ell//4
        if len(new) < need:
            plus += 1
            take = need-len(new)
            new.update(sorted(pairs(cold)-new)[:take])
        elif len(new) > need:
            minus += 1
            new = set(sorted(new)[:need])
        assert len(new) == need and max(degrees(residual, new).values()) < ell-10
        assert all(not hard.intersection(e) for e in new)
        sample = set(sorted(pairs(var))[:i])
        cost = len((base-sample) ^ missing)+len(new ^ loose)
        assert cost <= 14*s*q
        worst = max(worst, cost)
        # Every setting of another weight has the exact prescribed offset.
        for j in range(comb(n, 2)+1):
            assert comb(ell+s, 2)-len(base)+j+len(new) == comb(ell+s, 2)-s+j-i
    return plus, minus, worst


def conjunctions():
    rows = 0
    # Every subset of reserved pairs can select at most one vertex per pair.
    for n in range(1, 11):
        for choices in product(range(3), repeat=n):
            used = {i for i, c in enumerate(choices) if c == 1}
            mates = {i for i, c in enumerate(choices) if c == 2}
            assert not used & mates and len(used)+len(mates) <= n
            rows += 1
    return rows


def hard_part():
    # Six free vertices, six isolated ones, four independent neighbors.
    # Every triangle is checked directly. The new part needs four vertices.
    edges = sorted(pairs(range(6)))
    triangles = [sum(1 << edges.index(e) for e in pairs(vs))
                 for vs in combinations(range(6), 3)]
    extended = [(vs, sum(1 << edges.index(e) for e in pairs(set(vs) & set(range(6)))))
                for vs in combinations(range(16), 4)
                if len(set(vs) & set(range(12, 16))) <= 1 and max(set(vs) & set(range(12))) < 6]
    for word in range(1 << len(edges)):
        yes = any(word & m == m for m in triangles)
        raised = any(word & m == m for _, m in extended)
        assert yes == raised
    return 1 << len(edges)


if __name__ == "__main__":
    cases = [altered(i, j) for i in range(8) for j in range(4)]
    print("fixtures, increases, decreases, worst edits", len(cases),
          sum(x for x, _, _ in cases), sum(y for _, y, _ in cases), max(z for _, _, z in cases))
    print("reserved choices", conjunctions(), "free words", hard_part())
