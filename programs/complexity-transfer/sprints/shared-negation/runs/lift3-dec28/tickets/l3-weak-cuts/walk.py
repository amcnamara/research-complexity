"""Integer checks for three linked lazy walks. No model of an unknown circuit."""

from collections import Counter
from itertools import product


def walks(graph, i, t):
    if t == 0:
        yield (i,), 1
        return
    for j in graph[i] + [i]:
        multiplicity = 6 - len(graph[i]) if j == i else 1
        for path, weight in walks(graph, j, t - 1):
            yield (i,) + path, weight * multiplicity


def kernel(graph, t):
    rows = []
    for i in range(len(graph)):
        row = Counter()
        for path, w in walks(graph, i, t):
            row[path[-1]] += w
        rows.append(row)
    assert all(sum(r.values()) == 6**t for r in rows)
    assert all(r[j] == s[i] for i, r in enumerate(rows) for j, s in enumerate(rows))
    return rows


def gadget():
    checks = 0
    for i, j, t in product(range(2), repeat=3):
        allowed = []
        for a, b, c, d in product(range(2), repeat=4):
            if a <= 1-i and b <= i and c <= 1-j and d <= j:
                if (a ^ b) == t and b == (c ^ d):
                    allowed.append(d)
        assert allowed == [t*i*j]
        checks += 1
    return checks


def experiment(t):
    # A 6-cycle with two chords. The core is the cube. Nonuniform
    # starts and a missing second walk are part of the test.
    data = [[(i+1) % 6, (i-1) % 6] for i in range(6)]
    for i in range(2):
        data[i].append(i+3)
        data[i+3].append(i)
    core = [[i ^ z for z in (1, 2, 4)] for i in range(8)]
    image = [3, 1, 6, 4, 0, 7]
    reverse = {y: x for x, y in enumerate(image)}
    k, h = kernel(data, t), kernel(core, t)
    n, m = len(data), len(core)
    norm = n * 6**(3*t)
    marginals = [[Counter() for _ in range(t+1)] for _ in range(3)]
    endpoints = Counter()
    valid = Counter()
    total = trials = 0
    for i in range(n):
        for a, wa in walks(data, i, t):
            for b, wb in walks(core, image[i], t):
                j = reverse.get(b[-1])
                tails = [((), 6**t)] if j is None else walks(data, j, t)
                for c, wc in tails:
                    w = wa*wb*wc
                    trials += 1
                    total += w
                    for visit, path in zip(marginals, (a, b, c)):
                        for f, x in zip(visit, path):
                            f[x] += w
                    if not c:
                        continue
                    endpoints[i, a[-1], j, c[-1]] += w
                    if 5 in b or i == a[-1] or j == c[-1] or set(a).intersection(c):
                        continue
                    used = sum(1 << x for x in set(a+c)) + sum(1 << (x+n) for x in set(b))
                    valid[i, a[-1], j, c[-1], used] += w
    assert total == norm
    for row in marginals:
        assert all(max(d.values()) * n <= norm for d in row)
    for i, u, j, v in product(range(n), repeat=4):
        assert endpoints[i, u, j, v] == k[i][u]*h[image[i]][image[j]]*k[j][v]
    # Collision of arbitrary times on the two data walks is controlled by
    # the largest core endpoint probability.
    for r, s in product(range(t+1), repeat=2):
        p, q = kernel(data, r), kernel(data, s)
        for i in range(n):
            mass = sum(p[i][x]*h[image[i]][image[j]]*q[j][x]
                       for j, x in product(range(n), repeat=2))
            assert mass <= max(h[image[i]].values()) * 6**(r+s)
    # Two opposite cells, with the other two cells pooled. Check each
    # possible single preceding valid attempt as a blocking set.
    good = obstacles = 0
    masks = {k[-1] for k in valid}
    for colors in product(range(3), repeat=n):
        freq = Counter()
        for (i, u, j, v, mask), weight in valid.items():
            if colors[i] == colors[u] == 1 and colors[j] == colors[v] == 2:
                freq[mask] += weight
        g = sum(freq.values())
        if g == 0:
            continue
        good += 1
        pressure = [sum(w for mask, w in freq.items() if mask >> x & 1)
                    for x in range(n+m)]
        assert sum(pressure) <= 3*(t+1)*g
        for mask in masks:
            before = sum(p for x, p in enumerate(pressure) if mask >> x & 1)
            survive = sum(w for a, w in freq.items() if not (a & mask))
            assert survive >= g-before
            if 2*before < g:
                assert 2*survive >= g
            obstacles += 1
    return trials, len(valid), good, obstacles


if __name__ == "__main__":
    print("coupled permissions", gadget())
    for length in (1, 2, 3):
        print("steps, attempts, valid records, colorings, blockers", length, *experiment(length))
