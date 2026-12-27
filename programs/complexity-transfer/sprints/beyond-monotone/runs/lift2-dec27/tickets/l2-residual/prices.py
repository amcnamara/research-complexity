"""Exhaustive point prices and sharp padding on small graphs."""
from itertools import combinations, product


def prices():
    sets = endpoints = tight = 0
    for h in range(1, 5):
        size = 1 << h
        planes = [
            sum(1 << z for z in range(size) if (z & d).bit_count() % 2)
            for d in range(size)
        ]
        for s in range(1, 1 << size):
            sets += 1
            t = s.bit_count()
            works = {d for d in range(1, size) if s & planes[d] in (0, s)}
            assert t * len(works) <= size - t
            for j in range(h):
                unit = 1 << j
                both = unit not in works
                paid = size * (1 + both) - 2 * t
                used = t * len(works - {unit})
                assert used <= paid
                endpoints += 1
                tight += used == paid
    print("local nonempty sets, endpoint prices, tight prices", sets, endpoints, tight)


def connected(n, edges):
    seen = {0}
    for _ in range(n):
        for u, v in edges:
            if u in seen or v in seen:
                seen.update((u, v))
    return len(seen) == n


def graphs():
    count = changed = 0
    cases = 0
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for flags in product(range(2), repeat=len(pairs)):
            edges = [e for bit, e in zip(flags, pairs) if bit]
            if not connected(n, edges):
                continue
            count += 1
            size = [1 << sum(u in e for e in edges) for u in range(n)]
            rate = min((size[u] + size[v]) // 2 for u, v in edges)
            pad = [max(0, rate - x) for x in size]
            changed += bool(sum(pad))
            loss = raw_loss = sum(size)
            for active in product(range(2), repeat=len(edges)):
                touch = {u for bit, e in zip(active, edges) if bit for u in e}
                for demands in range(1 << n):
                    if demands.bit_count() % 2 == 0:
                        continue
                    cases += 1
                    missing = [s // 2 if u in touch else s * (demands >> u & 1)
                               for u, s in enumerate(size)]
                    extra = sum(pad[u] for u, x in enumerate(missing) if x == size[u])
                    loss = min(loss, sum(missing) + extra)
                    raw_loss = min(raw_loss, sum(missing))
            assert loss == rate and raw_loss == min(size)
            w = sum(size) - n - rate
            assert w >= max(3 * n - 8, 4 * len(edges) - n - 4,
                            14 * (len(edges) - n - 1))
    print("connected graphs, using extra bits, normalized columns", count, changed, cases)


if __name__ == "__main__":
    prices()
    graphs()
