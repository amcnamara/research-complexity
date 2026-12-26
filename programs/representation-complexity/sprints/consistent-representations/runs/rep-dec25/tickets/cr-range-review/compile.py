"""Compile compatible amplitudes and their self-products on actual small trees.

All coefficients are formal integer combinations of square-root monomials.
Even equal roots may get distinct names. Only R_i**2 = value_i is used.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import prod
from random import Random

from cuts import coarse, comb_tree, cut_plan, tree


stats = Counter()
ONE = {0: 1}
NEG = {0: -1}


def number(x):
    return {0: x} if x else {}


def add(terms):
    out = Counter()
    for term in terms:
        out.update(term)
    return {m: v for m, v in out.items() if v}


class Circuit:
    def __init__(self):
        self.value = {}
        self.gates = []
        self.splits = {}
        self.pairs = {}

    def root(self, x):
        assert x >= 0
        if x == 0:
            stats["zero roots"] += 1
            return {}
        bit = 1 << len(self.value)
        self.value[bit] = x
        return {bit: 1}

    def times(self, a, b):
        if not a or not b:
            return {}
        if a == ONE:
            return b
        if b == ONE:
            return a
        out = Counter()
        for i, x in a.items():
            for j, y in b.items():
                common, z = i & j, x*y
                while common:
                    bit = common & -common
                    z *= self.value[bit]
                    common -= bit
                out[i ^ j] += z
        return {m: v for m, v in out.items() if v}

    def insert(self, scope, op, kids, weights=()):
        self.gates.append((scope, op, kids, weights))
        return len(self.gates)-1

    def unary(self, bit, values):
        return self.insert(frozenset([bit]), "U", (), values)

    def total(self, rows):
        kids = tuple(k for k, _ in rows)
        scope = self.gates[kids[0]][0]
        assert all(self.gates[k][0] == scope for k in kids)
        return self.insert(scope, "S", kids, tuple(w for _, w in rows))

    def mul(self, i, j):
        x, y = self.gates[i][0], self.gates[j][0]
        assert x and y and x.isdisjoint(y)
        assert self.splits.setdefault(x | y, (x, y)) == (x, y)
        return self.insert(x | y, "P", (i, j))

    def table(self, bits, values):
        # The same left-associated tree works for every conditioning.
        rows = []
        for letters, value in values:
            gate = None
            for bit, v in zip(bits, letters, strict=True):
                atom = self.unary(bit, (1-v, v))
                gate = atom if gate is None else self.mul(gate, atom)
            rows.append((gate, self.root(value)))
        return self.total(rows)

    def multiply(self, i, j):
        """Same-scope multiplication is a compiler call, never a product gate."""
        if (i, j) in self.pairs:
            return self.pairs[i, j]
        a, p, left, v = self.gates[i]
        b, q, right, w = self.gates[j]
        assert a == b
        if p == q == "S":
            g = self.total([(self.multiply(k, l), self.times(y, z))
                            for k, y in zip(left, v) for l, z in zip(right, w)])
        elif p == "S":
            stats["mixed pairs"] += 1
            g = self.total([(self.multiply(k, j), y) for k, y in zip(left, v)])
        elif q == "S":
            stats["mixed pairs"] += 1
            g = self.total([(self.multiply(i, l), z) for l, z in zip(right, w)])
        elif p == q == "P":
            x, y = left
            u, z = right
            g = self.mul(self.multiply(x, u), self.multiply(y, z))
        else:
            assert p == q == "U"
            bit, = a
            g = self.unary(bit, tuple(y*z for y, z in zip(v, w)))
        self.pairs[i, j] = g
        return g

    def counts(self, out):
        todo, seen = list(out), set()
        edges = 0
        while todo:
            g = todo.pop()
            if g in seen:
                continue
            seen.add(g)
            kids = self.gates[g][2]
            edges += len(kids)
            todo.extend(kids)
        return len(seen), edges

    def run(self, data, out, final):
        @cache
        def val(i):
            scope, op, kids, weights = self.gates[i]
            if op == "U":
                bit, = scope
                return number(weights[data[bit]])
            if op == "P":
                return self.times(val(kids[0]), val(kids[1]))
            return add(self.times(val(g), w) for g, w in zip(kids, weights))
        direct = add(self.times(val(g), val(g)) for g in out)
        stats["words with multiterm amplitude"] += any(len(val(g)) > 1 for g in out)
        compiled = val(final)
        assert direct == compiled
        return compiled


def scale(c, A, root):
    if isinstance(A, int):
        return root*A
    weight = c.root(root)
    return [{j: c.total([(g, weight)]) for j, g in row.items()} for row in A]


def repeat(A, n):
    m = len(A)
    assert n % m == 0
    return [{j+d: x for j, x in row.items()} for d in range(0, n, m) for row in A]


def join(c, A, B):
    if isinstance(A, int):
        return scale(c, B, A)
    if isinstance(B, int):
        return scale(c, A, B)
    if len(A) != len(B):
        stats["unequal orders"] += 1
    n = max(len(A), len(B))
    A, B = repeat(A, n), repeat(B, n)
    out = []
    for row in A:
        terms = {}
        for j, a in row.items():
            for k, b in B[j].items():
                terms.setdefault(k, []).append((c.mul(a, b), ONE))
        out.append({k: c.total(z) for k, z in terms.items()})
    return out


def plus(c, A, B):
    if isinstance(A, int):
        assert isinstance(B, int)
        return A+B
    m, n = len(A), len(B)
    d = m*n
    out = [{} for _ in range(2*d)]
    for i in range(m):
        for j in range(n):
            row = i*n+j
            for k, g in A[i].items():
                col = k*n+j
                out[row][col] = g
                out[d+col][d+row] = g
            for k, g in B[j].items():
                col = i*n+k
                out[row][d+col] = g
                out[d+col][row] = c.total([(g, NEG)])
    return out

def bindings(keys, domains):
    keys = sorted(keys)
    for row in product(*(domains[k] for k in keys)):
        yield dict(zip(keys, row))


def test(ch, T, b, path, old, mode):
    rng = Random(1234+T+len(ch))
    c = Circuit()
    root = max(ch)
    bits = [v for v in ch if not ch[v]]
    links = {v: tuple(ch[v])+((v,) if v != root else ()) for v in ch}
    dims = {v: range(1+v%3 if mode == "varied" else 2) for v in ch if v != root}
    pool = (0, 1, 1, 3, 5, 2**192)
    entries = {}
    for v in ch:
        for u in product(*(dims[e] for e in links[v])):
            for letter in (None,) if ch[v] else (0, 1):
                x = rng.choice(pool)
                if mode == "zero" and v == root:
                    x = 0
                if mode == "tied":
                    x = 2
                if mode == "rare" and v == bits[0] and letter == 0:
                    x = 0
                entries[v, u, letter] = x

    def expected(data):
        # Independent bottom-up contraction, without the two partitions.
        messages = {}
        for v, kids in ch.items():
            y = Counter()
            for choice in product(*(dims[e] for e in links[v])):
                m = entries[v, choice, data.get(v)]
                y[choice[-1] if v != root else None] += m*prod(
                    messages[k][j] for k, j in zip(kids, choice))
            messages[v] = y
        return messages[root][None]

    parts, outer = coarse(ch, T)
    plans = [cut_plan(ch, p, b, path, old) for p in parts]
    def make(plan, pin):
        if isinstance(plan, set):
            local = [v for v in bits if v in plan]
            inside = {e for v in plan for e in ch[v] if e in plan}
            if not local:
                stats["scalar contractions"] += 1
            def value(word):
                data = dict(zip(local, word))
                return sum(prod(entries[v, tuple(assignment[e] for e in links[v]), data.get(v)]
                                for v in plan)
                           for settings in bindings(inside, dims)
                           for assignment in (pin | settings,))
            if not local:
                return value(())
            return [{0: c.table(local, [(x, value(x)) for x in product((0, 1), repeat=len(local))])}]
        edge, left, right = plan
        assert edge not in pin
        A = None
        for v in dims[edge]:
            new = pin | {edge: v}
            term = join(c, make(left, new), make(right, new))
            A = term if A is None else plus(c, A, term)
        return A

    out = []
    for pin in bindings(outer, dims):
        M = make(plans[0], pin)
        for other in plans[1:]:
            M = join(c, M, make(other, pin))
        # Keep structural zero entries as actual full-scope gates.
        for row in M:
            out.append(row[0] if 0 in row else c.total([(M[0][0], {})]))
        stats["largest order"] = max(stats["largest order"], len(M))
    assert all(c.gates[i][0] == frozenset(bits) for i in out)
    G, A = c.counts(out)
    final = c.total([(c.multiply(g, g), ONE) for g in out])
    assert len(c.splits) == len(bits)-1
    _, E = c.counts([final])
    assert E <= (G+A)**2+len(out)
    stats["circuits"] += 1
    stats["outputs"] += len(out)
    stats["amplitude edges"] += A
    stats["compiled edges with final links"] += E
    stats["peak compiled edges"] = max(stats["peak compiled edges"], E)
    for word in product((0, 1), repeat=len(bits)):
        data = dict(zip(bits, word))
        target = expected(data)
        assert c.run(data, out, final) == number(target)
        stats["words"] += 1
        stats["zeros"] += target == 0


def control():
    # Omitting the tensor copies can preserve individual column norms
    # but fail when a later disjoint factor mixes the columns.
    A, B = ((0, -1), (1, 0)), ((1, 0), (0, -1))
    C = [a+b for a, b in zip(A, B)]
    C += [tuple(-v for v in b)+a for b, a in zip(zip(*B), zip(*A))]
    H = ((1, 0, 0, 1), (0, 1, 1, 0), (0, 1, -1, 0), (1, 0, 0, -1))
    assert all(sum(t*t for t in v) == 2 for v in zip(*C))
    assert all(sum(x*y for x, y in zip(u, v)) == 2*(i == j)
               for i, u in enumerate(zip(*H)) for j, v in enumerate(zip(*H)))
    assert all(sum(x*v[0] for x, v in zip(row, H)) == 0 for row in C)


def run():
    control()
    pair = ((), ())
    four = (pair, pair)
    cases = [
        (tree(pair), 8, 3, False),
        (tree(four), 3, 2, False),
        (tree(four), 11, 3, False),
        (tree((four, pair)), 9, 4, False),
        (tree((four, four)), 5, 3, False),
        (comb_tree(6), 6, 3, True),
        (comb_tree(7, True), 14, 4, True),
    ]
    for idx, (ch, T, b, path) in enumerate(cases):
        for old in (True, False):
            for mode in ("dense", "rare", "tied", "zero", "varied"):
                if mode == "varied" and idx >= 3:
                    continue
                test(ch, T, b, path, old, mode)
    assert min(stats["mixed pairs"], stats["words with multiterm amplitude"],
               stats["zeros"], stats["scalar contractions"], stats["unequal orders"]) > 0
    print(dict(sorted(stats.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
