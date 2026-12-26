"""Finite checks for raw-edge paths and the score-chain accounting."""
from itertools import combinations, product
from math import comb


def room(v):
    n, k, w, h = comb(v, 2), (v + 1) // 2, v // 2, v // 32
    b, s = n // 64, n // 2048
    a = k - h - 2
    c = comb(k, 2) + h * (w - h) + a
    free = a * (w - h - 1)
    assert a >= 2 * h and 2 * h < w
    assert c + s + b <= (n + 2) // 3 <= 2 * n // 3 <= c + free - b
    assert s <= h * h
    # A remaining disjoint edge has no greater probability of crossing.
    assert (h - 1)**2 * v * (v - 1) <= h**2 * (v - 2) * (v - 3)
    if v >= 1024:
        assert 2048 * h**2 >= v * (v - 1)
    return n, k, w, h, a, b, s


def inspect(g, banks):
    # A leaf is identified by a transcript. Different answers change the next read.
    row, reply = [], []
    for i in range(3):
        e = banks[(i + sum(reply)) % 3][sum(reply) % len(banks[0])]
        row.append(e)
        reply.append(int(e in g))
    return row, reply


def graphs(v):
    n, k, w, h, a, b, s = room(v)
    special, ordinary = range(h), range(h, h + a)
    first, second = range(h, 2*h), range(2*h, 3*h)
    outside = list(range(k, v))
    pool, low = outside[:w-h], outside[:h]
    banks = [list(product(special, low))[:s], list(product(first, low))[:s],
             list(product(first, second))[:s]]
    inc, pay, switch = banks
    base = set(combinations(range(k), 2)) | set(product(special, outside[h:]))
    base.update((x, pool[-1]) for x in ordinary)
    base.update(pay)
    slots = sorted(set(product(ordinary, pool[:-1])) - set(pay))
    count = 0
    d = max(1, s // 4)
    for t in ((n + 2) // 3, 2 * n // 3):
        extra = t - len(base) - b
        assert 0 <= extra <= len(slots) - 2*b
        for tag in (0, 1):
            anchor = base | set(slots[tag:2*b:2]) | set(slots[2*b:2*b+extra])
            path = inspect(anchor, banks)
            dirty = 0
            for start in range(s):
                change = False
                for i in range(d):
                    paid = {pay[(start+j) % s] for j in range(i)}
                    added = {inc[(start+j) % s] for j in range(i)}
                    yes = (anchor | added) - paid
                    no = (yes | {inc[(start+i) % s]}) - {switch[start]}
                    for g, rank, bit in ((yes, i, 1), (no, i+1, 0)):
                        assert len(g) == t
                        deg = [0] * v
                        for x, y in g:
                            deg[x] += 1
                            deg[y] += 1
                        assert min(deg[:k]) >= k-1 > max(deg[k:])
                        assert sum(y < k for x, y in g) == comb(k, 2) - 1 + bit
                        assert sum(max(0, j - (v-1-h)) for j in deg) == rank
                        if (anchor ^ g).isdisjoint(path[0]):
                            assert inspect(g, banks) == path
                        else:
                            change = True
                        count += 1
                dirty += int(change)
            assert 0 < dirty <= d * len(path[0])
    return count


def shifts():
    count = 0
    for s in range(1, 11):
        for d in range(1, s + 1):
            hits = [{(j - i) % s for i in range(width)}
                    for width in (d, d-1, 1) for j in range(s)]
            for r in range(4):
                for seen in combinations(range(3*s), r):
                    assert len(set().union(*(hits[j] for j in seen))) <= r*d
                    count += 1
    return count


if __name__ == "__main__":
    for order in range(128, 100001):
        room(order)
    print("orders", 100001 - 128)
    print("path sets", shifts())
    print("graph rows", sum(graphs(v) for v in (128,129,192,193,256,257)))
