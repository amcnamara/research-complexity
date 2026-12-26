"""Finite truth tables and witness checks for the middle constructions."""
from itertools import combinations, permutations, product
from math import comb


def pairs(xs):
    return {tuple(sorted(e)) for e in combinations(xs, 2)}


def board(h):
    return list(product(range(h), repeat=2))


def subset(items, word):
    return {e for i, e in enumerate(items) if word & (1 << i)}


def diagonals(h):
    return [set(enumerate(p)) for p in permutations(range(h))]


def compatible(leaves, flags):
    return {tuple(sorted((x, y))) for x, y in combinations(leaves, 2)
            if all(a != b for a, b in zip(flags[x], flags[y], strict=True))}


def enabled(h, selectors, panels):
    # Exhaust all positions of the actual selector blocks. The only
    # exterior edges go through the common fillers.
    data = board(h)
    m = len(data)
    a = selectors
    k = 4*(m+2)
    b = k-h-2
    corners = list(range(a+panels*(m+1)))
    fixed, positions = set(), []
    for j in range(panels):
        u = a+j*(m+1)
        leaves = list(range(u+1, u+1+m))
        fixed |= compatible(leaves, dict(zip(leaves, data, strict=True)))
        fixed.update((u, w) for w in leaves)
        for i in range(a):
            positions.extend((i, w) for w in [u]+leaves)
    assert len(set(positions)) == len(positions) and not set(positions) & fixed
    assert len(corners)+b <= 2*k
    fixed_filler = comb(b, 2)+b*len(corners)
    max_graph = fixed | set(positions)
    for S in combinations(corners, h+3):
        assert not pairs(S) <= max_graph
    required = [pairs(S) for S in combinations(corners, h+2)]
    matches = diagonals(h)
    seen = {}
    for w in range(1 << len(positions)):
        edges = fixed | subset(positions, w)
        truth = any(term <= edges for term in required)
        answers = []
        for slot in range(a*panels):
            word = w >> ((m+1)*slot)
            present = subset(data, word >> 1)
            answers.append(bool(word & 1) and any(p <= present for p in matches))
        assert truth == any(answers)
        assert len(edges)+fixed_filler == len(fixed)+fixed_filler+w.bit_count()
        seen[w] = truth
    return seen


def paths(truth):
    host = board(2)
    yes = [w for w in range(16) if any(p <= subset(host, w) for p in diagonals(2))]
    no = [w for w in range(16) if w not in yes]
    cases = 0
    for a, b, c, d in product(yes, no, yes, no):
        p = 1 + 2*a + 64*c
        q = 1 + 2*b + 64*c
        r = 33 + 2*b + 64*c
        s = 33 + 2*b + 64*d
        assert truth[p] and not truth[q] and truth[r] and not truth[s]
        assert (q | r) == r and (q ^ r) == 32
        assert s.bit_count()-p.bit_count() == (
            b.bit_count()-a.bit_count()+d.bit_count()-c.bit_count()+1)
        cases += 1
    return cases


def wire_control():
    # A six-cycle admits both losing and winning words on the tested layers.
    host = [(i, j) for i, j in board(3) if (j-i) % 3 != 2]
    k = 4*(len(host)+2)
    core = k-3+len(host)
    v = 2*k
    leaves = list(range(1, len(host)+1))
    fixed = compatible(leaves, dict(zip(leaves, host, strict=True)))
    fixed |= pairs(range(core))-pairs(range(len(host)+1))
    stars = [(0, i) for i in leaves]

    def measures(w, spare):
        g = fixed | subset(stars, w) | spare
        counted = {e for e in g if any(
            u != e[0] and u != e[1] and pairs([*e, u]) <= g for u in range(v))}
        return len(g), len(counted)

    totals = {}
    for w in range(64):
        sign = any(p <= subset(host, w) for p in diagonals(3))
        if (sign and w.bit_count() == 3) or (not sign and 3 <= w.bit_count() <= 4):
            for d in (0, 1):
                if not sign and w.bit_count() != 3+d:
                    continue
                spare = ({(core, core+i+1) for i in range(d+3)}
                         if sign else pairs(range(core, core+3)))
                totals.setdefault((d, sign), set()).add(measures(w, spare))
    for d in (0, 1):
        (x, y), = totals[d, False]
        (z, t), = totals[d, True]
        assert x == y == z == t+d+3
    return totals


def transversal(t):
    p = (t+1)//2
    original = sorted(pairs(range(t)))
    vertices = list(product(range(p), range(t)))
    possible = [(a, b) for a, b in combinations(vertices, 2)
                if a[0] != b[0] and a[1] != b[1]]
    assert len(possible) == len(original)*p*(p-1)
    # Every p-clique must use all p parts.
    terms = [pairs(enumerate(names)) for names in permutations(range(t), p)]
    g = {w: any(d <= subset(board(2), w) for d in diagonals(2)) for w in range(16)}
    cases = bypass = 0
    for word in range(1 << len(original)):
        graph = subset(original, word)
        expanded = {(a, b) for a, b in possible if tuple(sorted((a[1], b[1]))) in graph}
        assert len(expanded) == p*(p-1)*len(graph)
        capped = any(term <= expanded for term in terms)
        old = any(pairs(s) <= graph for s in combinations(range(t), p))
        oversized = any(pairs(s) <= graph for s in combinations(range(t), p+1))
        assert capped == old
        for x, y in product(range(16), repeat=2):
            # Each matching sector can always take the two compatible
            # leaves without its selector. The third vertex needs a matching.
            best = max(2+g[x]+p, 2+g[y]+(p if capped else p-1))
            assert (best >= p+3) == (g[x] or (old and g[y]))
            bypass += oversized and not g[x] and not g[y]
            cases += 1
    return cases, bypass


def repair(h):
    data = board(h)
    old = diagonals(h)
    masks = range(h, 2*h)
    second = range(2*h, 3*h)
    extra = set(product(range(h), masks)) | set(product(second, range(h)))
    extra.update((i, i) for i in range(h, 3*h))
    bridges = [(h+i, 2*h+i) for i in range(h)]
    assert len(extra) == 2*h*h+2*h
    cases = single = 0
    for x in range(1 << len(data)):
        active = subset(data, x)
        matched = max((d & active for d in old), key=len)
        miss = h-len(matched)
        rows = sorted(set(range(h))-{i for i, _ in matched})
        cols = sorted(set(range(h))-{j for _, j in matched}, reverse=True)
        for w in range(1 << h):
            chosen = sorted(subset(bridges, w))
            graph = active | extra | set(chosen)
            # All non-data edges except bridges meet the designated cover.
            assert all(i in second or j in masks for i, j in extra)
            assert len(graph) == len(active)+len(extra)+len(chosen)
            lifted = matched | {(i, i) for i in range(h, 3*h)}
            for row, col, (u, v) in zip(rows, cols, chosen):
                lifted -= {(u, u), (v, v)}
                lifted |= {(row, u), (u, v), (v, col)}
            assert lifted <= graph
            assert len({i for i, _ in lifted}) == len({j for _, j in lifted}) == len(lifted)
            assert len(lifted) == min(3*h, len(matched)+2*h+len(chosen))
            if miss and w == (1 << (miss-1))-1:
                assert bridges[-1] not in graph and len(lifted) == 3*h-1
                single += 1
            cases += 1
    return cases, single


if __name__ == "__main__":
    assert __debug__
    tables = [enabled(*params) for params in ((2, 2, 1), (2, 1, 2), (1, 2, 2))]
    print("selector assignments", [len(t) for t in tables], "paths", paths(tables[0]))
    print("wire weights and triangle counts", wire_control())
    print("transversal products and uncapped false positives", [transversal(t) for t in (4, 5)])
    print("repair certificates and reserve cases", [repair(h) for h in range(1, 4)])
