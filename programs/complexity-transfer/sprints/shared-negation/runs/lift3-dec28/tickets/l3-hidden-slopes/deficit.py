"""Readout on cliques and on a socket graph with parallel label bits."""
from collections import Counter
from functools import lru_cache, reduce
from itertools import product, combinations
from random import Random
from detector import directions, hull, powerset

counts = Counter()
rng = Random(120729)


def bits(n):
    return tuple(i for i in range(n.bit_length()) if (n >> i) & 1)


def image(x, coordinates):
    return sum(1 << coordinates[j] for j in bits(x))


def parity(x):
    return x.bit_count() & 1


@lru_cache(None)
def hyperplanes(d, sub):
    return tuple(s for s in range(1, 1 << d) if
                 all(parity(s & x) or x in sub for x in range(1 << d)))


def read(edges, rows):
    m, n = len(edges), len(rows)
    cols = [tuple(e for e, endpoints in enumerate(edges) if v in endpoints)
            for v in range(n)]
    spaces = [directions(x) for x in rows]
    hyper = [hyperplanes(len(c), s) for c, s in zip(cols, spaces)]
    loss = [max(0, len(c)-len(s).bit_length()) for c, s in zip(cols, spaces)]
    unary = [int(j >= drop) for c, drop in zip(cols, loss) for j in range(len(c)-1)]
    # Explicit adjacency and positive transitive closure.
    ground = m
    reach = [1 << i for i in range(m+1)]
    options = [[] for _ in range(m)]
    for c, s, h in zip(cols, spaces, hyper):
        for z in s:
            if z and z.bit_count() <= 2:
                a = bits(image(z, c))
                i, j = (a[0], m) if len(a) == 1 else a
                reach[i] |= 1 << j
                reach[j] |= 1 << i
        for k, i in enumerate(c):
            options[i].append([image(mask, c) for mask in h if mask >> k & 1])
    for i in range(m+1):
        for j in range(m+1):
            if reach[j] >> i & 1:
                reach[j] |= reach[i]
    all_bits = (1 << m) - 1
    safe = all_bits
    avoid = [all_bits ^ (1 << i) for i in range(m)]
    for _ in range(m):
        new = 0
        nxt = list(avoid)
        for i, ends in enumerate(options):
            if (reach[i] >> ground or
                    all(any(not mask & ~safe for mask in end) for end in ends)):
                new |= 1 << i
            for end in ends:
                union = 0
                for mask in end:
                    intersection = all_bits
                    for u in bits(mask):
                        intersection &= avoid[u]
                    union |= intersection
                nxt[i] &= union
        safe, avoid = new, nxt
    touch = sum(1 << i for i, e in enumerate(edges) if any(loss[v] for v in e))
    bad = {i for i in range(m) if not (reach[i] >> ground) and reach[i] & touch}
    assert safe == all_bits - sum(1 << i for i in bad)
    marked = [int(bool(safe >> i & 1 or reach[i] & ((1 << i)-1))) for i in range(m)]
    reps = [i for i in range(m) if not marked[i]]
    signature = unary + marked
    assert len(signature)-sum(signature) == sum(loss)+len(reps)
    assert len(reps) <= sum(len(c) for c, d in zip(cols, loss) if d)
    for i in range(m):
        assert (safe >> i & 1) + sum(reach[i] >> j & 1 for j in reps) == 1
    if not all(rows):
        return False, signature
    clean = True
    for i in bits(safe):
        if reach[i] >> ground:
            continue
        assert avoid[i] == all_bits ^ reach[i]
        rhs = 0
        for c, row in zip(cols, rows):
            vals = {parity(reach[i] & image(z, c)) for z in row}
            assert len(vals) == 1
            rhs ^= next(iter(vals))
        if rhs:
            clean = False
        counts["clean starts"] += 1
    # Use direct addition on the remaining quotient, never selecting
    # different local points for different output components.
    parity_sum = {0}
    for c, row, l in zip(cols, rows, loss):
        vals = {sum(parity(reach[i] & image(z, c)) << i for i in reps)
                for z in hull(row)}
        assert l or len(vals) == 1
        parity_sum = {x ^ y for x in parity_sum for y in vals}
    counts["nonempty"] += 1
    counts["mixed"] += int(bool(reps and safe and any(
        i in bits(safe) and not (reach[i] >> m) for i in range(m))))
    return clean and (0 in parity_sum), signature


def direct(edges, rows):
    result = {0}
    for v, x in enumerate(rows):
        c = tuple(i for i, e in enumerate(edges) if v in e)
        choices = {image(z, c) for z in hull(x)}
        result = {a ^ b for a in result for b in choices}
    return 0 in result


def trials(edges, n, rounds):
    size = 1 << len([e for e in edges if 0 in e])
    for _ in range(rounds):
        rows = [frozenset(rng.sample(range(size), rng.choice(
                [1, 2, 2, 3, size//2, min(5, size), size]))) for _ in range(n)]
        f, sig = read(edges, rows)
        assert f == direct(edges, rows)
        v = rng.randrange(n)
        t = rng.randrange(size)
        old = rows[v]
        rows[v] = old ^ {t}
        g, other = read(edges, rows)
        assert g == direct(edges, rows)
        if t in old:
            f, g, sig, other = g, f, other, sig
        assert f <= g and all(i <= j for i, j in zip(sig, other))
        counts["one-port steps"] += 1


def logical():
    # Three sockets in a triangle with q=3. Compare one-hot minus
    # the reference label against odd supported tuple combinations.
    labels = range(3)
    pairs = tuple(product(labels, repeat=2))
    edges = [(0, 1)]*2 + [(0, 2)]*2 + [(1, 2)]*2
    enc = (0, 1, 2)
    allowed = {}
    for row in powerset(range(9)):
        projected = frozenset(enc[pairs[j][0]] + 4*enc[pairs[j][1]] for j in row)
        assert hull(projected) == frozenset(
            reduce(int.__xor__, t, 0)
            for t in powerset(projected) if len(t) % 2)
        marginals = set()
        for selected in powerset(row):
            if len(selected) % 2 == 0:
                continue
            x = y = 0
            for j in selected:
                a, b = pairs[j]
                x ^= 1 << a
                y ^= 1 << b
            marginals.add((x, y))
        allowed[row] = projected, marginals
    keys = list(allowed)
    for _ in range(3000):
        data = [allowed[rng.choice(keys)] for _ in range(3)]
        rows = [v[0] for v in data]
        a, b, c = [v[1] for v in data]
        yes = any(i == k and (j, l) in c for i, j in a for k, l in b)
        assert read(edges, rows)[0] == yes
        counts["permission tests"] += 1
    print("socket rows", len(keys))


if __name__ == "__main__":
    for n in (4, 5):
        trials(list(combinations(range(n), 2)), n, 4000)
    trials([(0, 1)]*2 + [(0, 2)]*2 + [(1, 2)]*2, 3, 1500)
    logical()
    print(dict(counts))
