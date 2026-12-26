"""Exhaust all small global rank maps. Requires Python 3.10+."""
from itertools import product
from math import comb, log2


def audit(n, b):
    # -1 denotes both matchings present, 0 and 1 force a choice.
    words = sorted(product((-1, 0, 1), repeat=n), key=lambda x: x.count(-1))
    idx = {w: i for i, w in enumerate(words)}
    upper = [[idx[w[:i] + (-1,) + w[i+1:]] for i, a in enumerate(w) if a != -1]
             for w in words]
    lower = [[] for _ in words]
    for i, neighbours in enumerate(upper):
        for j in neighbours:
            lower[j].append(i)
    by_support = {}
    for v, w in enumerate(words):
        mask = tuple(i for i, a in enumerate(w) if a != -1)
        by_support.setdefault(mask, []).append(v)
    flips = [[idx[w[:i] + (1-a,) + w[i+1:]] for i, a in enumerate(w) if a != -1]
             for w in words]
    r = [0] * len(words)

    def check():
        cc = [-1] * len(words)
        for i in range(len(words)):
            if cc[i] != -1:
                continue
            cc[i] = i
            todo = [i]
            while todo:
                v = todo.pop()
                for u in upper[v] + lower[v]:
                    if cc[u] == -1 and r[u] == r[v]:
                        cc[u] = i
                        todo.append(u)
        largest = 0
        for support, vertices in by_support.items():
            sizes = {}
            internal = 0
            drop = 0
            for v in vertices:
                sizes[cc[v]] = sizes.get(cc[v], 0) + 1
                for other, parent in zip(flips[v], upper[v]):
                    if cc[v] == cc[other]:
                        internal += 1
                    else:
                        assert r[v] < r[parent] or r[other] < r[parent]
                    drop += r[parent] - r[v]
            local = max(sizes.values())
            largest = max(largest, local)
            assert internal <= len(vertices) * log2(local) + 1e-9
            assert internal + 2 * drop >= len(vertices) * len(support)
        k = (largest - 1).bit_length()
        assert (n-k) * (n-k+1) <= 4*n*(b-1)
        assert (n-log2(largest)) ** 2 <= 4*n*(b-1) + 1e-9
        return largest

    def visit(i):
        if i == len(words):
            yield check()
        else:
            base = max((r[j] for j in lower[i]), default=0)
            for value in range(base, b):
                r[i] = value
                yield from visit(i+1)

    results = list(visit(0))
    return len(results), min(results)


def guarded():
    # All words in one ball must use distinct site/slot pairs.
    count = 0
    for n in range(1, 10):
        for b in range(1, n+1):
            ranks = [(n-i)*b//(n+1) for i in range(n+1)]
            for j in range(1, n+1):
                a = ranks.index(ranks[j])
                h = (j-a)//2
                ball = [u for u in range(1 << j) if u.bit_count() <= h]
                assert len(ball) == sum(comb(j, t) for t in range(h+1))
                for u in ball:
                    for v in ball:
                        assert ranks[j-(u ^ v).bit_count()] == ranks[j]
                        count += 1
    return count


def unsigned_control():
    # Contract each fixed odd path. Order the four old edges 00,01,10,11.
    for x in range(16):
        matching = (x & 9 == 9 or x & 6 == 6)
        parts = [{i} for i in range(4)]
        for e in range(4):
            if x >> e & 1:
                ends = {e // 2, 2 + e % 2}
                joined = set.union(*(c for c in parts if c & ends))
                parts = [c for c in parts if not c & ends] + [joined]
        assert matching == all(len(c) % 2 == 0 for c in parts)


if __name__ == "__main__":
    for n, b in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 2)]:
        print(n, b, "maps, minimum largest class", audit(n, b))
    print("guarded pairs", guarded())
    unsigned_control()
    print("all 16 single-cell edge sets")
