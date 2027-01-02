"""Exact tests of the changes of mask weights in hidden.md, on small groups."""
from collections import Counter
from itertools import combinations, product


def pairs(mask):
    return combinations(sorted(mask), 2)


def example(m, groups, full):
    q, r = groups*m, 2*groups*m*m
    k = 3*r
    labels = iter(range(k))
    signs, twins, owner = {}, {}, {}
    for i in range(q):
        for j in range(m*(i//m), m*(i//m+1)):
            c, h = next(labels), next(labels)
            signs[i, j] = c
            twins[c], twins[h] = h, c
            owner[c] = owner[h] = i
    centers = [signs[i, i] for i in range(q)]
    anchors = [next(labels) for _ in range(q)]
    private = [{next(labels) for _ in range(m-2)} for _ in range(q)]
    spare = [next(labels) for _ in range(q)]
    pad = [next(labels) for _ in range(r)]
    zeros = sorted(pad+list(labels)+spare+sum(map(list, private), []))
    core = set(pad[:r-m])
    law = Counter()
    silent = Counter()
    moves = 0

    def add(a, w, quiet=True):
        assert len(a) == r
        law[frozenset(a)] += w
        if quiet:
            silent[frozenset(a)] += w

    def orbit(a, w=1):
        idx = sorted({owner[j] for j in a if j in owner})
        assert len(idx) <= 2
        for bits in product([0, 1], repeat=len(idx)):
            flip = dict(zip(idx, bits))
            add({twins[j] if j in owner and flip[owner[j]] else j
                 for j in a}, w)

    def move(i, leaf, other):
        nonlocal moves
        c = centers[i]
        d = spare[i]
        h = set(pad[:r-3]) | {twins[c]}
        actual = Counter()
        for a, b, w in [(leaf, other, 2), (c, d, 2), (c, other, -2), (leaf, d, -2)]:
            mask = h | {a, b}
            if w < 0:
                orbit(mask, -w)
            add(mask, w)
            for e in pairs(mask):
                actual[e] += w
        assert actual == Counter({tuple(sorted((a, b))): w for a, b, w in
                                  [(leaf, other, 2), (c, d, 2),
                                   (c, other, -2), (leaf, d, -2)]})
        moves += 1

    for a in range(0, q, m):
        block = range(a, a+m)
        add(core | {centers[i] for i in block}, 2, False)
        for i in block:
            add(core | private[i] | {twins[centers[i]], anchors[i]}, 2)
        for i, j in combinations(block, 2):
            move(i, signs[i, j], centers[j])
            move(j, signs[j, i], signs[i, j])

    # A positive entry on every pair. All added orbits have zero loss.
    if full:
        for u, v in combinations(range(k), 2):
            a = {u, v}
            bits = [i for i in a if i in owner]
            if len(bits) == 2 and twins[u] != v:
                a.add(twins[u])
            elif len(bits) == 1 and not a.intersection(anchors):
                a.add(anchors[0])
            elif not bits and not a.intersection(anchors):
                a.add(anchors[0])
            a.update([i for i in zeros if i not in a][:r-len(a)])
            orbit(a)

    # Symmetric penalties for changing a small set of label bits.
    for i in range(q):
        up = [j for (u, _), j in signs.items() if u == i]
        for x in up:
            for y in up:
                pair = {x, twins[y]}
                add(pair | set(pad[:r-2]), groups)
                for a in anchors:
                    add(pair | {a} | set(pad[:r-3]), groups)
                    for z in zeros:
                        zs = {z} | set([j for j in zeros if j != z][:r-4])
                        add(pair | {a} | zs, groups)
    ref = zeros[:r+1]
    for a in anchors:
        for sub in combinations(ref, r-1):
            add({a} | set(sub), groups)
    for v in zeros:
        zs = {v} | set([j for j in zeros if j != v][:r-3])
        add(set(anchors[:2]) | zs, groups)

    # Constant-coordinate trade. The two subtracted masks have positive mass.
    a, c = anchors[:2]
    f, h = ref[:2]
    z = set(ref[2:r])
    trade = Counter({frozenset(z | {a, c}): 1, frozenset(z | {f, h}): 1,
                     frozenset(z | {a, h}): -1, frozenset(z | {f, c}): -1})
    assert all(2*law[u]+w >= 0 for u, w in trade.items())
    delta = Counter()
    for mask, w in trade.items():
        for e in pairs(mask):
            delta[e] += w
    assert delta == Counter({tuple(sorted(e)): v for e, v in
                             [((a, c), 1), ((f, h), 1), ((a, h), -1), ((f, c), -1)]})
    assert min(law.values()) >= 0 and min(silent.values()) >= 0

    y = [[0]*k for _ in range(k)]
    for mask, w in law.items():
        for i, j in pairs(mask):
            y[i][j] += w
            y[j][i] += w
    if full:
        for i, j in combinations(range(k), 2):
            assert 2*y[i][j] > abs(delta[i, j])
    assert all(sum(y[i]) == sum(y[t]) for i, t in twins.items())
    supports = []
    for i in range(k):
        visible = {owner[j] for j in twins if y[i][j] != y[i][twins[j]]}
        visible |= {owner[i]} if i in owner else set()
        supports.append(visible)
        assert len(visible) <= 2

    for values in product(range(2), repeat=q):
        xs = set(anchors)
        xs.update(c if values[i] else twins[c] for (i, _), c in signs.items())
        assert all(len(a & xs) in [1, 2] for a in silent)
        target = sum((s-1)*(s-2) for a in range(0, q, m)
                     for s in [sum(values[a:a+m])])
        # Evaluate via pairs and integer mass, with no access to the defining law.
        val = sum(law.values()) + sum(y[i][j] for i, j in pairs(xs))
        val -= sum(sum(y[i]) for i in xs)//(r-1)
        assert val == target
        assert sum(delta[e] for e in pairs(xs)) == 1
        assert (2*target-1 < 0) == all(sum(values[a:a+m]) in [1, 2]
                                      for a in range(0, q, m))
    return moves, k, len(law), 2**q, max(map(len, supports))


if __name__ == "__main__":
    print("Moves, rows, masks, words, maximum exposure")
    for parameters in [(3, 1, True), (4, 1, True), (3, 2, False)]:
        print(example(*parameters))
