"""Exact omissions with shared NOTs. Replay the binary gate harness."""
from itertools import combinations, product
from collections import Counter, defaultdict
from check import build, illegal, cycle, realize


def key(k, w):
    return sum(1 << (k-i-1) for i in w)


def joint(k, edges):
    _, tag = build(k, edges)
    classes = defaultdict(list)
    for row in product([0, 1], repeat=k):
        x = frozenset(i for i in range(k) if row[i])
        classes[tag(x)].append(x)
    return max(classes.values(), key=len)


def join(k, edges, rows):
    fixed = frozenset({0} | {j for i, j in edges if i == 0})
    mode = Counter(x & fixed for x in rows).most_common(1)[0][0]
    payload = {x | fixed for x in rows if x & fixed == mode}
    assert len(payload) * (1 << len(fixed)) >= len(rows)
    seed = {fixed, frozenset(), frozenset(range(1, k))}
    for i in range(1, k):
        lo = frozenset(range(1, i))
        seed.add(lo | frozenset(j for j in range(i+1, k) if (i, j) not in edges))
        seed.add(lo | {i})
    assert len(seed) <= 2*k+1
    return seed, payload


def tests(k, edges, rows):
    seen = set()
    for x, y in combinations(sorted(rows, key=lambda w: key(k, w)), 2):
        assert not illegal(x, y, edges)
        i = min(x ^ y)
        assert i in y-x
        nxt = min((y-x)-{i}, default=k)
        seen.update((i, j) for j in x-y if j < nxt)
    assert seen == set(combinations(range(k), 2)) - edges
    assert all({i in x for x in rows} == {False, True} for i in range(k))
    return len(seen)


def gates(k, edges, rows, residue):
    seq = sorted(tuple(int(i in x) for i in range(k)) for x in rows)
    g = 3
    P = g*(len(seq)-1) + residue
    size = realize(P, g, seq, edges, exact=True)
    return P+1, size


def check_small():
    count = words = arcs = weights = double = 0
    for k in range(1, 7):
        pairs = list(combinations(range(k), 2))
        for z in range(1 << len(pairs)):
            e = {t for a, t in enumerate(pairs) if z >> a & 1}
            out = Counter(i for i, _ in e)
            inc = Counter(j for _, j in e)
            if any(t > 2 for d in (inc, out) for t in d.values()):
                continue
            double += any(inc[i] == out[i] == 2 for i in range(k))
            rows = joint(k, e)
            seed, payload = join(k, e, rows)
            arcs += tests(k, e, seed)
            tests(k, e, seed | payload)
            words += len(seed | payload)
            weights += gates(k, e, seed | payload, count % 3)[0]
            count += 1
    print("orders, double-role at full degree, rows, hits, weights",
          count, double, words, arcs, weights)


def check_large():
    nest = {(i, i+20) for i in range(12)} | {
        (12, 13), (14, 17), (15, 18), (16, 19), (15, 30)}
    for edges in [cycle(16), nest]:
        h, tag = build(32, edges)
        # One large joint class with both constrained and free bits.
        classes = defaultdict(list)
        for z in range(1 << 16):
            w = frozenset(i for a, i in enumerate(h) if z >> a & 1)
            classes[tag(w)].append(w)
        free = sorted(set(range(32)) - h.keys())[:6]
        rows = [x | frozenset(i for a, i in enumerate(free) if z >> a & 1)
                for x in max(classes.values(), key=len) for z in range(64)]
        seed, payload = join(32, edges, rows)
        assert len(seed | payload) >= 100
        keep = seed | set(sorted(payload-seed, key=lambda w: key(32, w))[:100-len(seed)])
        assert len(keep) == 100
        hits = tests(32, edges, keep)
        print("omissions, hits, weights and price through padding flags",
              len(edges), hits, *gates(32, edges, keep, 2))


if __name__ == "__main__":
    check_small()
    check_large()
