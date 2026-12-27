"""Finite audits of (1)-(12).  No sampling.  Run with Python 3 and assertions enabled."""
from collections import Counter
from itertools import combinations, product

STAR = 2
LETTERS = (0, 1, STAR)
BITS = (0, 1)
count = Counter()


def cell(a, b):
    if a == STAR:
        return None if b == STAR else b
    if b == STAR or a == b:
        return a
    return None


def complete(t, c):
    """None means omit. False means invalid. Otherwise return the forced tuple."""
    marked = t.count(STAR)
    if marked >= 2:
        return None
    if not marked:
        return t if sum(t) % 2 == c else False
    return tuple((c ^ (sum(t) % 2)) if x == STAR else x for x in t)


def plus(left, right):
    return {x ^ y for x in left for y in right}


class Game:
    def __init__(self, edges, charges):
        self.edges = tuple(edges)
        self.c = tuple(charges)
        self.V = range(len(self.c))
        self.E = range(len(self.edges))
        self.inc = [tuple(e for e in self.E if v in self.edges[e]) for v in self.V]
        self.index = [{e: j for j, e in enumerate(es)} for es in self.inc]
        self.tuples = [tuple(product(LETTERS, repeat=len(es))) for es in self.inc]
        self.rule = [{t: complete(t, self.c[v]) for t in self.tuples[v]} for v in self.V]
        self.top = {("h", v) for v in self.V} | {(e, b) for e in self.E for b in BITS}

    def read(self, a, v):
        return tuple(a[e] for e in self.inc[v])

    def is_good(self, a, v):
        return sum(self.read(a, v)) % 2 == self.c[v]

    def row(self, a):
        return [{self.read(a, v)} for v in self.V]

    def column(self, b):
        w = [set() for _ in self.V]
        for v in self.V:
            y = self.read(b, v)
            for t in self.tuples[v]:
                z = tuple(map(cell, t, y))
                if None not in z and sum(z) % 2 == self.c[v]:
                    w[v].add(t)
        return w

    def partials(self):
        for mask in product(BITS, repeat=len(self.V)):
            omit = {v for v in self.V if mask[v]}
            known = [e for e, (u, v) in enumerate(self.edges) if u not in omit or v not in omit]
            for vals in product(BITS, repeat=len(known)):
                a = dict(zip(known, vals))
                if all(v in omit or self.is_good(a, v) for v in self.V):
                    yield omit, a

    def raw(self, partial, negative):
        omit, a = partial
        w = {("h", v) for v in omit} | {(e, b ^ negative) for e, b in a.items()}
        return self.top - w if negative else w

    def down_to_ternary(self, s):
        out = [set() for _ in self.V]
        for v in self.V:
            for t in self.tuples[v]:
                if ("h", v) not in s and (STAR in t or sum(t) % 2 != self.c[v]):
                    continue
                if all((all(("h", u) in s for u in self.edges[e]) if b == STAR
                        else (e, b) in s) for e, b in zip(self.inc[v], t)):
                    out[v].add(t)
        return out

    def up_to_partial(self, w, require_match=True):
        """The C and F tests use only the original positive literals."""
        present = all(w)
        conflict = any(self.rule[v][a] is False for v in self.V for a in w[v])
        out = {("h", v) for v in self.V for a in w[v] if self.rule[v][a] is None}
        for e, (u, v) in enumerate(self.edges):
            j, k = self.index[u][e], self.index[v][e]
            found = False
            for a, b in product(w[u], w[v]):
                left, right = self.rule[u][a], self.rule[v][b]
                match = a[j] == b[k]
                found |= match
                if match and a[j] == STAR and left and right and left[j] != right[k]:
                    conflict = True
                if match or not require_match:
                    if left:
                        out.add((e, left[j]))
                    if right:
                        out.add((e, right[k]))
            present &= found
        return self.top if conflict else (out if present else set())

    def score(self, section):
        return sum({section[u][self.index[u][e]], section[v][self.index[v][e]]}
                   == {0, 1} for e, (u, v) in enumerate(self.edges)) % 2

    def local_flip(self, w):
        for v in self.V:
            for t, u in combinations(w[v], 2):
                changes = {0}
                for j, e in enumerate(self.inc[v]):
                    a, b = self.edges[e]
                    other = a if v == b else b
                    letters = {s[self.index[other][e]] for s in w[other]}
                    changes = {z ^ ({t[j], p} == {0, 1}) ^ ({u[j], p} == {0, 1})
                               for p in letters for z in changes}
                if 1 in changes:
                    return True
        return False

    def audit(self, sections=False):
        partials = list(self.partials())
        pos = [self.raw(x, False) for x in partials]
        neg = [self.raw(x, True) for x in partials]
        for (omit, a), p, q in zip(partials, pos, neg):
            pure = tuple(a.get(e, STAR) for e in self.E)
            lower, upper = self.down_to_ternary(p), self.down_to_ternary(q)
            assert all(s <= t for s, t in zip(self.row(pure), lower))
            assert all(s <= t for s, t in zip(upper, self.column(pure)))
            assert not any(p <= r for r in neg)
            count["partial assignments"] += 1
        for a in product(LETTERS, repeat=len(self.E)):
            row = self.row(a)
            assert self.score([self.read(a, v) for v in self.V]) == 0
            image = self.up_to_partial(row)
            assert any(s <= image for s in pos)
            col = self.column(a)
            image = self.up_to_partial(col)
            assert any(image <= s for s in neg)
            weak = self.up_to_partial(col, require_match=False)
            if not any(weak <= s for s in neg):
                count["omitting matching fails"] += 1
            assert not self.local_flip(col)
            if sections:
                for t in product(*col):
                    assert self.score(t) == 1
                    count["negative sections"] += 1
                if all(col):
                    for x in product(LETTERS, repeat=len(self.E)):
                        mixed = [s | t for s, t in zip(col, self.row(x))]
                        assert self.local_flip(mixed)
                        count["mixed positive extensions"] += 1
            count["ternary rows and columns each"] += 1

    def blowup(self):
        """Cycle per vertex, path spanning each cycle. Parallel edges are distinct."""
        groups, inside, charges, edges = [], [], [], []
        for v in self.V:
            n = max(3, len(self.inc[v]))
            base = len(charges)
            groups.append(list(range(base, base + n)))
            inside.append(list(range(len(edges), len(edges) + n)))
            charges.extend([self.c[v]] + [0] * (n - 1))
            edges.extend((base + i, base + (i + 1) % n) for i in range(n))
        start = len(edges)
        for e, (u, v) in enumerate(self.edges):
            edges.append((groups[u][self.index[u][e]], groups[v][self.index[v][e]]))
        target = Game(edges, charges)
        assert max(map(len, target.inc)) <= 3
        assert len(set(map(frozenset, edges))) == len(edges)

        def expand(source):
            omit, a = source
            skipped = {w for v in omit for w in groups[v]}
            b = {start + e: x for e, x in a.items()}
            for v in self.V:
                if v in omit:
                    continue
                last = 0
                for k in range(len(groups[v]) - 1, 0, -1):
                    if k < len(self.inc[v]):
                        last ^= a[self.inc[v][k]]
                    b[inside[v][k-1]] = last
            for e, (u, v) in enumerate(target.edges[:start]):
                if u not in skipped and e not in b:
                    b[e] = 0
            assert all(v in skipped or target.is_good(b, v) for v in target.V)
            return skipped, b

        def circuit(s):
            out = {("h", w) for v in self.V if ("h", v) in s for w in groups[v]}
            for e in self.E:
                out.update((start+e, x) for x in BITS if (e, x) in s)
            for v in self.V:
                last = {0}
                out.add((inside[v][-1], 0))
                for k in range(len(groups[v]) - 1, 0, -1):
                    if k < len(self.inc[v]):
                        last = plus(last, {x for x in BITS if (self.inc[v][k], x) in s})
                    out.update((inside[v][k-1], x) for x in last)
            return out

        table = []
        for p in self.partials():
            q = expand(p)
            assert target.raw(q, False) <= circuit(self.raw(p, False))
            assert circuit(self.raw(p, True)) <= target.raw(q, True)
            table.append((p, tuple(q[1].get(e, STAR) for e in target.E)))
            count["minor assignments"] += 1
        for ((s, a), x), ((t, b), y) in product(table, repeat=2):
            z = tuple(map(cell, x, y))
            assert None in z
            assert all(None in target.read(z, v) or target.is_good(z, v) for v in target.V)
            for e in target.E:
                if z[e] is not None:
                    continue
                if e >= start:
                    i = e - start
                    if x[e] == STAR:
                        assert all(u in s & t for u in self.edges[i])
                    else:
                        assert a[i] != b[i]
                else:
                    v = next(v for v in self.V if e in inside[v])
                    if x[e] == STAR:
                        assert v in s & t
                    else:
                        suffix = self.inc[v][inside[v].index(e)+1:]
                        assert sum(a[i] ^ b[i] for i in suffix) % 2 == 1
                count["decoded failed edges"] += 1
            count["cycle pairs"] += 1


def audit_degree():
    base = Game(combinations(range(4), 2), (1, 0, 0, 0))
    for x in product(LETTERS, repeat=6):
        # Independent wildcard edge variables, as in (6).
        A = [e for e in base.E if x[e] == STAR]
        tri = [v for v in base.V if all(e in A for e in base.inc[v])]
        survived = set()
        for y in product(LETTERS, repeat=6):
            z = tuple(map(cell, x, y))
            if None in z:
                continue
            hits = [v for v in base.V if STAR not in base.read(y, v) and not base.is_good(y,v)]
            if hits:
                assert not base.is_good(z, hits[0])
                count["compatible hits"] += 1
            else:
                assert all(base.is_good(z, v) for v in tri)
                survived.add(tuple(z[e] for e in A))
                count["compatible no-hit pairs"] += 1
        assert len(survived) * (1 << max(len(tri)-1, 0)) <= (1 << len(A))
        if len(tri) == 4:
            assert not survived


def main():
    assert __debug__
    for a, b, y in product(LETTERS, repeat=3):
        z, w = cell(a, y), cell(b, y)
        if z is not None and w is not None:
            assert z ^ w == ({a, b} == {0, 1})
    for n in (2, 3, 4):
        for charge in product(BITS, repeat=n):
            if sum(charge) % 2:
                game = Game(combinations(range(n), 2), charge)
                game.audit(sections=(n <= 3))
                if sum(charge) == 1 and charge[0]:
                    game.blowup()
    Game([(0, 1)] * 5, [1, 0]).blowup()
    Game([(0, 1), (0, 2), (0, 3), (1, 2), (2, 4)], [0, 1, 1, 0, 1]).audit()
    assert count["omitting matching fails"] > 0
    audit_degree()
    big = Game(combinations(range(5), 2), (1, 0, 0, 0, 0))
    y = tuple(STAR if (i-j) % 5 in (1, 4) else 0 for i, j in big.edges)
    bad = big.up_to_partial(big.column(y))
    assert all(("h", v) in bad for v in big.V)
    assert not any(bad <= big.raw(x, True) for x in big.partials())
    print("degree four counterexample confirmed")
    for label, val in sorted(count.items()):
        print(f"{label} = {val}")


if __name__ == "__main__":
    main()
