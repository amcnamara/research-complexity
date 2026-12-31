"""Exact checks for the relabeling of single and pair fields. No cover is supplied."""

from collections import Counter
from itertools import combinations, product
from random import Random


def clip(x, w):
    assert w >= 0
    return max(-w, min(w, x))


def row_moves(row, i, widths):
    out = row.copy()
    for j, w in widths.items():
        h = clip(row[j] - row[i], w)
        out[i] += h
        out[j] -= h
    return out


def direction(p, old):
    return {frozenset(p[i] for i in key): v for key, v in old.items()}


def permute(p, old):
    return {key: old[frozenset(p[i] for i in key)] for key in old}


def relabel(k, price, p):
    ids = range(k)
    y = [price[frozenset([i])] for i in ids]
    norm = [max(abs(v) for key, v in price.items() if i in key) for i in ids]
    floor = sorted(norm, reverse=True)[p-1]
    b = [max(v, floor) for v in norm]
    start = b.copy()
    arrays = [(y, b), (y, b)]
    log = []
    cap = None
    for i in range(min(p, k-1)):
        tail = range(i, k)
        y, b = arrays[0]
        r = max(b[i:])
        key = {j: (2*k+j+1)*y[j] for j in tail}
        u = {j: 16*max(0, key[j] - max(key[l] for l in tail if l != j)) for j in tail}
        if cap is not None:
            u = {j: min(v, cap) for j, v in u.items()}
        assert sum(w > 0 for w in u.values()) <= 1
        cap = 2*max(0, max(u.values()) - 4*r)
        widths = [u, {j: max(0, v - 2*r) for j, v in u.items()}]
        arrays = [tuple(row_moves(a, i, w) for a in arr)
                  for arr, w in zip(arrays, widths)]
        log.append((i, r, widths))

    answers = []
    for side, (_, b) in enumerate(arrays):
        clean = all(all(w == 0 or w >= 2*r for w in widths[side].values())
                    for _, r, widths in log)
        tag = [sum(max(b[j:]) for j in range(i, k)) for i in ids]
        for i, r, widths in reversed(log):
            tag = row_moves(tag, i, {j: k*w for j, w in widths[side].items()})
        if clean:
            assert all(abs(tag[i]-tag[j]) >= max(start[i], start[j])
                       for i, j in combinations(ids, 2))

        # Adjacent insertion comparisons suffice for this finite check.
        # The theorem also allows a network with O(k log k) comparisons.
        labels = list(ids)
        f = price.copy()
        for h in range(1, k):
            for j in reversed(range(h)):
                diff = max(0, tag[j+1]-tag[j])
                tr = list(ids)
                tr[j], tr[j+1] = j+1, j
                renamed = permute(tr, f)
                f = {s: v+clip(renamed[s]-v, 4*diff) for s, v in f.items()}
                if diff:
                    labels[j], labels[j+1] = labels[j+1], labels[j]
                tag[j] += diff
                tag[j+1] -= diff
        if clean:
            assert f == permute(labels, price)
        answers.append((clean, f, labels))
    assert any(a[0] for a in answers)
    return answers


def tuples(pool):
    for size in range(1, len(pool)+1):
        for group in combinations(sorted(pool), size):
            yield (group,)
            for rest in tuples(pool-set(group)):
                yield (group,) + rest


def fields(k):
    return [frozenset(u) for n in (1, 2) for u in combinations(range(k), n)]


def center(k, groups):
    return {s: sum((1 if len(s) == 1 else -2) * 8**(len(groups)-1-j)
                   for j, g in enumerate(groups) if s.issubset(g))
            for s in fields(k)}


def controls():
    rng = Random(6611)
    modes = Counter()
    for p in (1, 2, 3):
        for y in product((-1, 0, 1), repeat=6):
            out = relabel(3, dict(zip(fields(3), y)), p)
            modes[tuple(a[0] for a in out)] += 1
    for k in range(2, 8):
        for _ in range(300):
            price = {s: rng.randint(-5, 5) * (1 if len(s) == 1 else rng.randrange(1, 130))
                     for s in fields(k)}
            out = relabel(k, price, rng.randrange(1, k+1))
            modes[tuple(a[0] for a in out)] += 1
    assert len(modes) == 3
    print("arbitrary prices by clean sides", sorted(modes.items()))

    k = 5
    count = trunc = 0
    for gs in tuples(set(range(k))):
        count += 1
        refs = []
        p = 0
        for g in gs:
            refs.append(tuple(range(p, p+len(g))))
            p += len(g)
        for h in range(1, len(gs)+1):
            out = relabel(k, center(k, gs[:h]), p)
            assert all(ok and f == center(k, refs[:h]) for ok, f, _ in out)
            trunc += 1
        pi = out[0][2]
        assert pi == out[1][2]
        assert all(set(pi[i] for i in r) == set(g) for r, g in zip(refs, gs))
        base = center(k, gs)
        pert = {s: 10000*v + rng.randrange(-9, 10) for s, v in base.items()}
        for ok, f, perm in relabel(k, pert, p):
            assert ok and perm == pi and f == permute(pi, pert)
    print("histories, truncations, signed perturbations", count, trunc, count)
    gs = ((0, 1), (2, 3))
    normals = []
    for test in (gs, gs[::-1]):
        pi = relabel(4, center(4, test), 4)[0][2]
        n = direction(pi, {s: -1 for s in fields(4) if s <= {0, 2}})
        normals.append(n)
        print("labels and nonzero base entries, one-based",
              [i+1 for i in pi], [sorted(i+1 for i in s) for s in n])
    assert normals[0] != normals[1]


if __name__ == "__main__":
    controls()
