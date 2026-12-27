"""Small deterministic checks of the ambiguity bounds and history example."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random


def rank(matrix):
    """Fraction-free elimination on integers after clearing each row."""
    from math import gcd, lcm
    basis = {}
    for row in matrix:
        scale = lcm(*(a.denominator for a in row))
        v = [int(a * scale) for a in row]
        for pivot in sorted(basis):
            if v[pivot]:
                b = basis[pivot]
                v = [x * b[pivot] - y * v[pivot] for x, y in zip(v, b)]
                divisor = gcd(*v)
                if divisor:
                    v = [x // divisor for x in v]
        if any(v):
            basis[next(j for j, x in enumerate(v) if x)] = v
    return len(basis)


def history(n):
    words = tuple(product((0, 1), repeat=n))
    nodes = []
    def gate(*label):
        nodes.append(label)
        return len(nodes) - 1
    terminal = [gate("T", s) for s in (0, 1)]
    states = terminal
    for i in reversed(range(n)):
        a = [gate("A", i, bit) for bit in (0, 1)]
        b = [gate("B", i, bit) for bit in (0, 1)]
        def branch(s, c):
            return gate("and", a[c], gate("and",
                        gate("or", b[0], states[s]), gate("or", b[1], states[s ^ c])))
        states = [gate("or", branch(s, 0), branch(s, 1)) for s in (0, 1)]

    def proof(w, alice):
        bits = []
        for label in nodes:
            op, i = label[:2]
            if op == "T":
                val = alice
            elif op == "A":
                val = not alice or w[i] == label[2]
            elif op == "B":
                val = not alice and w[i] != label[2]
            else:
                j = label[2]
                val = (bits[i] and bits[j]) if op == "and" else (bits[i] or bits[j])
            bits.append(val)
        seen = {states[0]}
        edges = set()
        for g in reversed(range(len(nodes))):
            if g in seen:
                assert bits[g] == alice
                if nodes[g][0] in ("and", "or"):
                    for h in nodes[g][1:]:
                        if bits[h] == alice:
                            edges.add((g, h))
                            seen.add(h)
        return bits, seen, edges

    left = [proof(u, True) for u in words]
    right = [proof(v, False) for v in words]
    matrix = []
    overlap = Counter()
    for u, (a, sa, ea) in zip(words, left):
        row = []
        for v, (b, sb, eb) in zip(words, right):
            g = states[0]
            while g not in terminal:
                chosen = [h for h in nodes[g][1:] if a[h] and not b[h]]
                assert len(chosen) == 1 and (g, chosen[0]) in ea & eb
                g = chosen[0]
            expected = sum(i * j for i, j in zip(u, v)) % 2
            assert g == terminal[expected]
            row.append((-1) ** expected)
            common = sa & sb
            m = len(common.intersection(terminal))
            incoming = Counter(h for _, h in ea & eb)
            assert m == 1 + sum(1 - incoming[h] for h in common if h != states[0])
            overlap[m] += 1
        matrix.append(row)
    assert rank(matrix) == 2 ** n
    assert overlap[2] > 0 and overlap[1] > 0
    print("joint reach", n, "rank", rank(matrix), "common terminals", dict(overlap))


def normalization(cover, xs, ys):
    def weight(j, x, y):
        a, b, _ = cover[j]
        return (j + 1) * (1 + x % 2) * (y + 1) if x in a and y in b else 0
    m = [[sum(weight(j, x, y) for j in range(len(cover))) for y in ys] for x in xs]
    r = rank(m)
    t = max(len(set(col)) for col in zip(*m))
    values = []
    for y, col in zip(ys, zip(*m)):
        heights = set(col)
        for z in col:
            inverse = sum(F(1, h) * prod(F(z - k, h - k) for k in heights if k != h)
                          for h in heights)
            assert inverse * z == 1
        values.append([F(1, z) for z in col])
    bound = comb(r + t - 1, t - 1)
    assert rank(values) <= bound
    total = sum(rank([[F(weight(j, x, y), z) for y, z in zip(ys, row)]
                      for x, row in zip(xs, m)]) for j in range(len(cover)))
    assert total <= len(cover) * bound


def check_protocol(cover, xs, ys, counts):
    labels = {c for _, _, c in cover}
    hull = {c: (set.union(*(a for a, b, k in cover if k == c)),
                set.union(*(b for a, b, k in cover if k == c))) for c in labels}

    def matches(x, y):
        return {k for a, b, k in cover if x in a and y in b}

    def maximum(rows, cols):
        return max(len(matches(x, y)) for x, y in product(rows, cols))

    cap = maximum(xs, ys)
    assert all(matches(x, y) for x, y in product(xs, ys))

    def restrict(rows, cols):
        return [(a & rows, b & cols, c) for a, b, c in cover if a & rows and b & cols]

    def answer(x, y):
        rows, cols = xs, ys
        while True:
            live = restrict(rows, cols)
            m = len(live)
            if m <= 2 * cap:
                counts["vector"] += 1
                return next(c for a, b, c in live if x in a and y in b)
            freq = Counter(c for _, _, c in live)
            heavy = next((c for c in freq if 2 * cap * freq[c] >= m), None)
            if heavy is not None:
                a, b = hull[heavy]
                counts["heavy"] += 1
                if x in a and y in b:
                    counts["extra legal"] += int(heavy not in matches(x, y))
                    return heavy
                rows = rows & a if x in a else rows - a
                cols = cols & b if y in b else cols - b
                assert len(restrict(rows, cols)) <= m - freq[heavy]
                continue
            k = maximum(rows, cols)
            lists = [[], []]
            for choice in combinations(live, k):
                if len({c for _, _, c in choice}) != k:
                    continue
                a = set.intersection(*(s for s, _, _ in choice))
                b = set.intersection(*(s for _, s, _ in choice))
                if not a or not b:
                    continue
                if 4 * sum(not (s & a) for s, _, _ in live) >= m:
                    lists[0].append(a)
                else:
                    assert 4 * sum(not (s & b) for _, s, _ in live) >= m
                    lists[1].append(b)
            # Use the exact transcript of the first report on each side.
            report = False
            for side, (word, old) in enumerate(((x, rows), (y, cols))):
                new = old
                for candidate in lists[side]:
                    if word in candidate:
                        new = new & candidate
                        report = True
                        break
                    new = new - candidate
                if side == 0:
                    rows = new
                else:
                    cols = new
                if report:
                    break
            assert x in rows and y in cols
            if report:
                counts["shrink"] += 1
                assert 4 * len(restrict(rows, cols)) <= 3 * m
            else:
                counts["drop"] += 1
                assert maximum(rows, cols) < k

    for x, y in product(xs, ys):
        c = answer(x, y)
        assert x in hull[c][0] and y in hull[c][1]


def covers():
    rng = Random(428)
    counts = Counter()
    xs, ys = set(range(4)), set(range(4))
    for trial in range(72):
        data = [({x}, {y}, (x + 2*y) % (trial % 7 + 1)) for x, y in product(xs, ys)]
        for _ in range(trial % 6):
            a = set(rng.sample(sorted(xs), rng.randint(1, 4)))
            b = set(rng.sample(sorted(ys), rng.randint(1, 4)))
            data.append((a, b, rng.randrange(10)))
        normalization(data, xs, ys)
        check_protocol(data, xs, ys, counts)
    # Only the first row can match two labels. The others may drop the maximum.
    data = [({i}, ys, i) for i in range(12)] + [({0}, ys, 12)]
    check_protocol(data, set(range(12)), ys, counts)
    assert all(counts[name] for name in ("heavy", "shrink", "vector", "drop", "extra legal"))
    print("label protocol", dict(counts))


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    for size in range(1, 6):
        history(size)
    covers()
