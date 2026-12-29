"""Check actual within-color changes, the two failures, and physical arcs."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from random import Random
import sys

BASE = Path(__file__).resolve().parent.parent
sys.path.extend([str(BASE/'l3-prescribed-loss'), str(BASE/'l3-omitted-arcs')])
from packing import packing, groups, labels, color
from selector import realize


def product(k, edges):
    # Maximal product over disjoint internal blocks, allowing both ends to recur.
    v = [1]
    active = [0]*k
    pred = defaultdict(list)
    for i, j in edges:
        pred[j].append(i)
    for j in range(k):
        for i in pred[j]:
            active[i] += 1
        z, count = v[j], 0
        for i in reversed(range(j)):
            count += active[i]
            z = max(z, v[i]*(count+1))
        v.append(z)
    return v[-1]


def layer(k, pairs):
    pairs = tuple(sorted(pairs))
    f, prod = packing(k, pairs)
    lab = labels(pairs, groups(pairs, f))
    assert prod[-1] == product(k, pairs)
    def tag(x):
        return color(sum(1 << (len(pairs)-a-1) for a, (i, _) in enumerate(pairs)
                         if i in x), lab)
    return tag


def build(k, edges):
    out, inc = defaultdict(set), defaultdict(set)
    for i, j in edges:
        assert 0 <= i < j < k
        out[i].add(j)
        inc[j].add(i)
        assert max(len(out[i]), len(inc[j])) <= 2
    h = {}
    for i in sorted(out, reverse=True):
        avoid = {min(out[i])}
        for j in out[i]:
            avoid.update(inc[j] - {i})
        h[i] = min(set(range(4)) - {h[p] for p in avoid if p in h})
    assert all(len({h[i] for i in left}) == len(left) for left in inc.values())
    cases = [[] for _ in range(4)]
    for i, a in h.items():
        cases[a].append((i, min(out[i])))
    v = product(k, edges)
    assert all(product(k, p) <= v for p in cases)
    tests = [layer(k, p) for p in cases if p]
    return h, lambda x: tuple(f(x) for f in tests)


def illegal(x, y, edges):
    assert min(x ^ y) in y
    return {j for j in x-y if all((i, j) in edges for i in y-x if i < j)}


def collisions():
    a = {(i, i+6) for i in range(6)}
    b = {(i, j+6) for i, j in enumerate([1, 0, 5, 4, 3, 2])}
    m = {(i, i+20) for i in range(12)} | {(12, 13), (14, 17), (15, 18), (16, 19)}
    for k, e, f, x, y, j in [(12, a, b, {3, 4, 8}, {2, 5}, 8),
                              (32, m, {(15, 30)}, {11, 14, 30}, {10, 15}, 30)]:
        u, w = layer(k, e), layer(k, f)
        assert u(x) == u(y)
        assert k != 12 or w(x) == w(y)
        assert not illegal(x, y, e) and not illegal(x, y, f)
        assert illegal(x, y, e | f) == {j}
        h, col = build(k, e | f)
        assert len({h[i] for i in y-x}) == 2 and col(x) != col(y)
        print("bits, drop, separate color equalities, joint equality",
              k, j, u(x) == u(y), w(x) == w(y), col(x) == col(y))
        # Compare all start patterns in every fiber. The same test
        # excludes illegal comparisons after free bits are inserted.
        classes = defaultdict(list)
        starts = sorted(h, reverse=True)
        for z in range(1 << len(h)):
            x = {p for r, p in enumerate(starts) if z >> r & 1}
            classes[col(x)].append(x)
        checks = changed = 0
        for words in classes.values():
            for x, y in combinations(words, 2):
                i = min(x ^ y)
                assert i in y
                gains = y-x
                d = min(q for p, q in e | f if p == i)
                assert any(i < p < d and h[p] == h[i] for p in gains)
                checks += 1
                changed += len({h[p] for p in gains}) > 1
        print("classes, largest, comparisons, multiple gaining colors",
              len(classes), max(map(len, classes.values())), checks, changed)
        if k == 32:
            assert checks

    # Multiple changing color classes in the same comparison.
    h, col = build(32, cycle(16))
    classes = defaultdict(list)
    for z in range(1 << 16):
        x = {15-a for a in range(16) if z >> a & 1}
        classes[col(x)].append(x)
    checks = changed = 0
    for words in classes.values():
        for x, y in combinations(words, 2):
            i = min(x ^ y)
            assert i in y and any(i < p and h[p] == h[i] for p in y-x)
            checks += 1
            changed += len({h[p] for p in y-x}) > 1
    assert changed
    print("cycle classes, largest, comparisons, multiple gaining colors",
          len(classes), max(map(len, classes.values())), checks, changed)


def cycle(r):
    return {(i, r+j) for j in range(r) for i in (j, (j+1) % r)}


def scaling():
    rng = Random(1229)
    for r in (8, 32, 128, 512):
        edges = cycle(r)
        h, _ = build(2*r, edges)
        assert product(2*r, edges) == 1+2*r and len(set(h.values())) == 2
        p, q = list(range(2*r)), list(range(2*r))
        rng.shuffle(p)
        rng.shuffle(q)
        m = {tuple(sorted(z)) for s in (p, q) for z in zip(s[::2], s[1::2])}
        h, _ = build(2*r, m)
        print("r, cycle product, random union colors", r, 1+2*r, len(set(h.values())))


if __name__ == "__main__":
    collisions()
    scaling()
