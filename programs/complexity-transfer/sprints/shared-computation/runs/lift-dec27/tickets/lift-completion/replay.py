"""Exact small instances of the signed comparison and public wire cuts."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

N = 6
WORDS = tuple(product((-1, 1), repeat=N))
GATES = [(sign, i) for i in range(N) for sign in (-1, 1)]


def binary(op, u, v):
    GATES.append((op, u, v))
    return len(GATES) - 1


def parity(positions):
    """Both parity rails at an intermediate step feed a pair of gates."""
    i, *rest = positions
    even, odd = 2 * i, 2 * i + 1
    for i in rest:
        zero, one = 2 * i, 2 * i + 1
        new_even = binary("or", binary("and", even, zero), binary("and", odd, one))
        odd = binary("or", binary("and", even, one), binary("and", odd, zero))
        even = new_even
    return even


def values(word):
    bits = []
    for gate in GATES:
        if len(gate) == 2:
            a, i = gate
            bits.append(word[i] in (0, a))
        else:
            op, u, v = gate
            bits.append((bits[u] and bits[v]) if op == "and" else (bits[u] or bits[v]))
    return bits


def circuit(kind):
    del GATES[2 * N:]
    if kind == "union":
        return binary("or", parity([0, 1, 2]), parity([1, 2, 3]))
    if kind == "product":
        return binary("and", parity([0, 1, 2]), parity([3, 4, 5]))
    assert kind == "five"
    return parity([0, 1, 2, 3, 4])


def weight(kind, x):
    def even(*indices):
        return sum(x[i] == 1 for i in indices) % 2 == 0
    if kind == "union":
        return 2 * even(0, 1, 2) + even(1, 2, 3)
    if kind == "product":
        return int(even(0, 1, 2) and even(3, 4, 5))
    return int(even(0, 1, 2, 3, 4))


def masks(h):
    return tuple(combinations(range(N), h))


def star(x, mask):
    return tuple(0 if i in mask else v for i, v in enumerate(x))


def mon(word, sites):
    return prod(word[i] for i in sites)


def systems(kind, k, h):
    rows = Counter({x: weight(kind, x) for x in WORDS if weight(kind, x)})
    if kind == "union":
        assert len(rows) == 48 and len(set(rows.values())) == 3
    for level in range(1, k + 1):
        for s in masks(level):
            assert sum(a * mon(x, s) for x, a in rows.items()) == 0
    cols = tuple(sorted({star(x, j) for x in WORDS for j in masks(h)}))
    assert len(cols) == comb(N, h) * 2 ** (N - h)
    return rows, cols


def cuts(root):
    """Enumerate every set of bit classes, including the empty cut."""
    levels = []
    edges = []
    for gate, label in enumerate(GATES[:root + 1]):
        if len(label) == 2:
            levels.append(0)
            continue
        _, u, v = label
        levels.append(1 + max(levels[u], levels[v]))
        for child in (u, v):
            bit = (levels[gate] ^ levels[child]).bit_length() - 1
            edges.append((gate, child, bit))
    ell = levels[root].bit_length()
    for select in range(2 ** ell):
        deleted = {(g, c) for g, c, b in edges if select & (1 << b)}
        marked = tuple(sorted({root} | {c for g, c in deleted}))
        remaining = []
        for g in range(root + 1):
            remaining.append(1 + max((remaining[c] for a, c, _ in edges
                                      if a == g and (a, c) not in deleted), default=0))
        assert max(remaining) <= 2 ** (ell - select.bit_count())
        yield marked, deleted, max(remaining)


def partition(rows, bad, vals, marked, deleted, length):
    classes = defaultdict(set)
    for x, y in product(rows, bad):
        a, b = vals[x], vals[y]
        i = next(j for j, g in enumerate(marked) if a[g] and not b[g])
        gate = marked[i]
        path = []
        while len(GATES[gate]) == 3:
            op, u, v = GATES[gate]
            first = a[u] if op == "or" else not b[u]
            child = u if first else v
            assert (gate, child) not in deleted and a[child] and not b[child]
            path.append(first)
            gate = child
        assert len(path) < length
        key = i, tuple(a[g] for g in marked[:i]), tuple(path), gate
        classes[key].add((x, y))
    assert len(classes) <= (2 ** len(marked) - 1) * 2 ** (length - 1)
    assert sum(map(len, classes.values())) == len(rows) * len(bad)
    for key, pairs in classes.items():
        left = {x for x, _ in pairs}
        right = {y for _, y in pairs}
        assert len(pairs) == len(left) * len(right)
        a, i = GATES[key[-1]]
        assert all(x[i] == a and y[i] == -a for x, y in pairs)
        yield i, left, right


def run(kind, k, h):
    root = circuit(kind)
    rows, cols = systems(kind, k, h)
    vals = {x: values(x) for x in set(WORDS).union(cols)}
    assert all(vals[x][root] == bool(weight(kind, x)) for x in WORDS)
    bad = tuple(y for y in cols if not vals[y][root])
    beta = F(len(bad), len(cols))
    d = k // 2
    sets = [s for level in range(d + 1) for s in masks(level)]
    total = sum(rows.values()) * len(cols)

    def survival(j):
        return F(comb(N - j, h), comb(N, h))

    for s in sets:
        assert sum(mon(y, s) ** 2 for y in cols) == len(cols) * survival(len(s))
        if s:
            assert sum(mon(y, s) for y in cols) == 0
    partitions = [list(partition(rows, bad, vals, *cut)) for cut in cuts(root)]
    checked = 0
    for w in ([1] * (d + 1) + [0], list(range(d + 1, -1, -1))):
        den = w[0]
        delta2 = max(F((w[j] - w[j + 1]) ** 2, 2 * den ** 2) * survival(j + 1)
                     for j in range(d + 1))
        for parts in partitions:
            signed = F(0)
            for i, left, right in parts:
                coeff = {s: sum(rows[x] * mon(x, s) for x in left)
                         * sum(mon(y, s) for y in right) for s in sets}
                whole = sum(w[len(s)] * coeff[s] for s in sets)
                paired = sum((w[len(s)] - w[len(s) + 1]) * coeff[s]
                             for s in sets if i not in s)
                assert whole == paired
                z = F(whole, total * den)
                mass = F(sum(rows[x] for x in left) * len(right), total)
                assert z * z <= delta2 * mass
                signed += z
                checked += 1
            assert signed == beta and beta <= delta2 * len(parts)

    fixed = [sum(vals[star(x, j)][root] for x in WORDS) for j in masks(h)]
    adaptive = sum(any(vals[star(x, j)][root] for j in masks(h)) for x in WORDS)
    assert F(adaptive, len(WORDS)) >= F(max(fixed), len(WORDS)) >= 1 - beta
    assert F(sum(fixed), len(WORDS) * len(fixed)) == 1 - beta
    if kind == "product" and h == 1:
        assert max(fixed) == len(WORDS) // 2 and adaptive == 3 * len(WORDS) // 4
    print(kind, "stars", h, "reject", beta, "adaptive", F(adaptive, len(WORDS)),
          "cuts", len(partitions), "leaf checks", checked)
    return checked


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    print("Total leaf checks", sum(run(kind, k, h)
          for kind, k in (("product", 2), ("union", 2), ("five", 4))
          for h in range(4)))
