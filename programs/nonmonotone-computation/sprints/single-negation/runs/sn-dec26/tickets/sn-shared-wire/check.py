"""Finite circuit checks for the pivotal-set test. Python 3.12+, no packages."""

from itertools import combinations, combinations_with_replacement, product
from math import prod


def sub(x, y):
    return x & y == x


def bounds(w):
    lo = [x for x in w if all(y == x or not sub(y, x) for y in w)]
    hi = [x for x in w if all(y == x or not sub(x, y) for y in w)]
    return lo, hi


def median(x, y, z):
    return (x & y) | (x & z) | (y & z)


def incidence(n, w):
    """Count neighbor certificates and check both explicit vector formulas."""
    lo, hi = bounds(w)
    certs = 0
    left = [[y for y in hi if sub(x, y)] for x in lo]
    right = [[x for x in lo if sub(x, y)] for y in hi]
    for tops in product(*left):
        sigma = dict(zip(lo, tops))
        for bots in product(*right):
            tau = dict(zip(hi, bots))
            if any(not sub(tau[y], sigma[x]) for x in lo for y in hi if sub(x, y)):
                continue
            certs += 1
            for x in w:
                for side in (0, 1):
                    r = 0
                    for i in range(n):
                        bit = 1 << i
                        if side:
                            t = any(sub(p, x) and not (sigma[p] & bit) for p in lo)
                        else:
                            t = all(not sub(x, q) for q in hi if tau[q] & bit)
                        # On W, successors have D=1 and predecessors have A=0.
                        if (x | bit) in w and not (t and (x & ~bit) in w):
                            r |= bit
                    assert r in w
    return certs


def small(n):
    words = range(1 << n)
    pairs = [(x, y) for x in words for y in words if x != y and sub(x, y)]
    increasing = [a for a in product((0, 1), repeat=len(words))
                  if all(a[x] <= a[y] for x, y in pairs)]
    ties = [tuple(sum(v[x] << i for i, v in enumerate(t)) for x in words)
            for t in product(increasing, repeat=n)]
    pairs_checked = guard_checks = closed_sets = order_maps = 0
    seen = {}
    for a, d in product(increasing, repeat=2):
        if not all(l <= r for l, r in zip(a, d)):
            continue
        w = tuple(x for x in words if a[x] != d[x])
        lo, hi = bounds(w)
        pairs_checked += 1
        guards = []
        for g in increasing:
            f = [a[x] if g[x] else d[x] for x in words]
            if all(f[x] <= f[y] for x, y in pairs):
                guards.append((g, f))
        maj = all(median(*tr) in w for tr in combinations_with_replacement(w, 3))
        closed_sets += maj
        add = {x: sum(a[x | (1 << i)] << i for i in range(n)) for x in w}
        delete = {x: sum(d[x & ~(1 << i)] << i for i in range(n)) for x in w}
        full = (1 << n) - 1
        maps = {tuple(full ^ (add[x] | (t[x] & delete[x])) for x in w) for t in ties}
        order_maps += len(maps)
        some = False
        for values in maps:
            image = dict(zip(w, values))
            assert all(sub(p, image[p]) for p in lo)
            assert all(sub(image[q], q) for q in hi)
            closed = all(y in w for y in values)
            assert closed == (all(not a[image[p]] for p in lo) and
                              all(d[image[q]] for q in hi))
            some |= closed
            uniform = True
            for g, f in guards:
                guard_checks += 1
                endpoint = (all(g[p] or not g[image[p]] for p in lo) and
                            all(not g[q] or g[image[q]] for q in hi))
                # The common substitution can be set arbitrarily outside W.
                correct = all((a[x] if g[image.get(x, 0)] else d[x]) == f[x] for x in words)
                assert endpoint == correct
                uniform &= correct
            assert closed == uniform
        if w not in seen:
            seen[w] = incidence(n, w)
        assert some == bool(seen[w])
        if maj:
            for anchor, x in product(w, repeat=2):
                r = full ^ ((add[x] & anchor) | (delete[x] & ~anchor))
                assert r in w
    print(f"n={n}: {pairs_checked} ordered pairs, {len(seen)} pivotal sets, "
          f"{sum(not c for c in seen.values())} infeasible, {closed_sets} majority cases, "
          f"{len(ties)} tie vectors/pair, {order_maps} images, {guard_checks} guard checks")


def bands():
    for n, wt in ((3, 1), (4, 1), (5, 2)):
        w = [x for x in range(1 << n) if wt <= x.bit_count() <= wt + 1]
        lo, hi = bounds(w)
        edges = sum(sub(p, q) for p in lo for q in hi)
        assert all(sum(sub(p, q) and sub(z, q) for q in hi) <= 1
                   for p, z in combinations(lo, 2))
        assert (edges > len(w)) == (n > 3)
        print(f"weights {wt},{wt+1} on {n} bits: {len(w)} vertices, {edges} edges")


def histories():
    for side in ("A", "D"):
        def g1(x):
            return x == 3 if side == "A" else x != 0

        def g2(x, u):
            return g1(x) and u if side == "A" else g1(x) or u

        def a(x):
            return False if side == "A" else x == 3

        def d(x):
            return x != 0 if side == "A" else True

        def region(u):
            return [x for x in range(4) if a(x) != d(x) and g1(x) != u]

        for u in (0, 1):
            w = region(u)
            assert all(median(*tr) in w for tr in product(w, repeat=3))
        failures = []
        for x in range(4):
            u = not g1(x)
            w = region(u)
            b = min(w, default=0)
            expected = a(x) if g2(x, u) else d(x)
            assert expected == (x != 0 if side == "A" else x == 3)
            for omit in (False, True):
                r = 0
                for bit in (1, 2):
                    plus, minus = x | bit, x & ~bit
                    blocked = a(plus) or (not omit and u and g1(plus))
                    allowed = d(minus) and (omit or u or g1(minus))
                    if not (blocked if b & bit else allowed):
                        r |= bit
                got = a(x) if g2(r, u) else d(x)
                if not omit:
                    assert got == expected
                elif got != expected:
                    failures.append((x, r))
        assert failures == [(2, 3 if side == "A" else 0)]
        print(f"omitted history check at {side}: {failures}")


class Gates:
    """Explicit numbered gates and bit-parallel evaluation of the whole cube."""

    def __init__(self, n):
        self.n = n
        self.mask = (1 << (1 << n)) - 1
        self.values = [self.mask // ((1 << (1 << i)) + 1) << (1 << i) for i in range(n)]
        self.gates = []

    def make(self, op, left, right):
        self.gates.append((op, left, right))
        a, b = self.values[left], self.values[right]
        self.values.append(a & b if op == "&" else a | b if op == "|" else self.mask ^ a)
        return len(self.values) - 1

    def both(self, left, right):
        return self.make("&", left, right)

    def any(self, left, right):
        return self.make("|", left, right)

    def combine(self, op, wires):
        first, *rest = wires
        for y in rest:
            first = op(first, y)
        return first


def grid(m, k, rejoin):
    v = m * m
    edges = [(i, j) for i, j in combinations(range(v), 2)
             if (i // m == j // m and j == i+1) or j == i+m]
    e = len(edges)
    n = 2*v + 3*k
    pairs = [(2*i, 2*i+1) for i in range(v)]
    triples = [tuple(range(i, i+3)) for i in range(2*v, n, 3)]
    tables = []
    for source in (True, False):
        dag = Gates(n)
        land, lor = dag.both, dag.any
        meet = lambda x: dag.combine(land, x)
        join = lambda x: dag.combine(lor, x)
        d = meet([lor(*p) for p in pairs])
        c = join([land(*p) for p in pairs])
        if k:
            occupied = meet([join(tr) for tr in triples])
            full = join([meet(tr) for tr in triples])
            d, c = land(d, occupied), lor(c, full)
        if source:
            g = join([land(pairs[i][1], pairs[j][1]) for i, j in edges])
            if k:
                g = lor(full, land(occupied, g))
            z = dag.make("!", g, g)
        else:
            # Dual guard. The cyclic permutation exchanges the triple tests.
            z = meet([lor(pairs[i][0], pairs[j][0]) for i, j in edges])
            if k:
                z = land(occupied, lor(full, z))
        branch, merge = (land, lor) if rejoin == "OR" else (lor, land)
        left, right = [branch(z, p) for p in pairs[0]]
        out = land(d, lor(c, merge(left, right)))
        assert sum(op == "!" for op, _, _ in dag.gates) == int(source)
        assert sum(z in (x, y) for _, x, y in dag.gates) == 2
        size = 4*v + 6*k + 2*e + (4 if k else 2)
        assert len(dag.gates) == size + int(source)
        val = dag.values
        pivot = val[d] & ~val[c]
        if source:
            assert all(pivot & ~val[g] & val[p] for p in pairs[0])
        else:
            assert pivot & (val[z] ^ tables[0][1]) == 0
        tables.append((val[out], val[z]))
    assert tables[0][0] == tables[1][0]
    # For each coordinate, packing the words in integer order pairs x with x+i.
    f = tables[0][0]
    for i in range(n):
        assert (f & ~val[i]) & ~(f >> (1 << i)) == 0
    print(f"{m}x{m}, {k} triples, {rejoin}: {1 << n} words, {size}+NOT to {size}")


def boxes():
    # Local results for the cyclic selector and every constant orientation b.
    for x in range(1, 7):
        cyclic = (x >> 1) | ((x & 1) << 2)
        image = sum(bit for bit in (1, 2, 4)
                    if (x | bit) != 7 and (not (cyclic & bit) or not (x & ~bit)))
        assert image == 7 ^ cyclic and 0 < image < 7
    allowed = []
    for b in range(8):
        letters = []
        for i in range(3):
            p, q = 1 << i, 7 ^ (1 << ((i+1) % 3))
            assert sub(p, q)
            if (p | b) != 7 and (q & b):
                letters.append(i)
        assert len(letters) == (2 if b not in (0, 7) else 0)
        allowed.append(letters)
    print("allowed letters for the 8 anchors:", allowed)
    # All products on four triples. 8^4 patterns, each tested at all 3^4 letters.
    total = 0
    for settings in product(range(8), repeat=4):
        hits = 0
        for letters in product(range(3), repeat=4):
            low = all((b | (1 << i)) != 7 for b, i in zip(settings, letters))
            high = all(b & (7 ^ (1 << ((i+1) % 3))) for b, i in zip(settings, letters))
            hits += low and high
        assert hits == prod(len(allowed[b]) for b in settings)
        total += hits
    assert total == 12**4
    print(f"four triples: {24**4} tests, {total} drops")


if __name__ == "__main__":
    for count in range(1, 4):
        small(count)
    bands()
    histories()
    for side, blocks in ((2, 0), (2, 1), (2, 2), (2, 3), (3, 0)):
        for rejoin in ("OR", "AND"):
            grid(side, blocks, rejoin)
    boxes()
