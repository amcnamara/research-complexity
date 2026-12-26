"""All-input replay of (5),(6),(9),(10),(17),(18) using binary positive gates.

Bits of Python integers encode parallel truth-table evaluations. Only
positive gate constructors are available to either simulation.
"""
from functools import cache, reduce
from itertools import combinations, product
from math import comb


class Circuit:
    def __init__(self, m, e, target):
        n = 2*m
        self.m, self.e, self.target = m, e, target
        self.groups = tuple(range(m))
        self.val = [0, (1 << (1 << n)) - 1]
        for i in range(n):
            self.val.append(sum(1 << x for x in range(1 << n) if (x >> i) & 1))
        self.x = tuple(range(2, n+2))
        self.sites = set()
        self.ops = {}

    def gate(self, both, u, v):
        u, v = sorted((u, v))
        if u == v:
            return u
        if u <= 1:
            return v if bool(u) == both else u
        key = both, u, v
        if key not in self.ops:
            self.ops[key] = len(self.val)
            x, y = self.val[u], self.val[v]
            self.val.append((x & y) if both else (x | y))
        return self.ops[key]

    def meet(self, u, v):
        return self.gate(True, u, v)

    def join(self, u, v):
        return self.gate(False, u, v)

    def every(self, wires):
        return reduce(self.meet, wires, 1)

    def some(self, wires):
        return reduce(self.join, wires, 0)

    def parity(self, w, groups, dual=False):
        on, off = (0, 1) if dual else (1, 0)
        mul, add = (self.join, self.meet) if dual else (self.meet, self.join)
        for i in groups:
            u, v = w[2*i:2*i+2]
            on, off = (add(mul(u, on), mul(v, off)),
                       add(mul(u, off), mul(v, on)))
        return on, off

    def few_holes(self, w, groups, depth, dual=False):
        yes, no = (0, 1) if dual else (1, 0)
        mul, add = (self.join, self.meet) if dual else (self.meet, self.join)
        row = [yes] * depth
        for i in groups:
            occupied = add(*w[2*i:2*i+2])
            row = [add(row[j-1] if j else no, mul(old, occupied))
                   for j, old in enumerate(row)]
        return row

    def guard(self, w, dual=False):
        mul, add = (self.join, self.meet) if dual else (self.meet, self.join)
        collision = reduce(add, (mul(*w[2*i:2*i+2]) for i in self.groups))
        row = self.few_holes(w, self.groups, self.e, dual)
        even, _ = self.parity(w, self.groups[1:], dual)
        return add(collision, add(mul(w[0], row[-1]), mul(row[0], even)))

    def f(self, w):
        if self.target == "R":
            return w[1]
        if self.target == "collision":
            return self.some(self.meet(*w[2*i:2*i+2]) for i in self.groups)
        return self.few_holes(w, self.groups, 1)[0]

    def A(self, w):
        self.sites.add(w)
        return self.meet(self.f(w), self.guard(w))

    def B(self, w):
        self.sites.add(w)
        return self.join(self.f(w), self.guard(w))

    def forces(self):
        return self.every(self.A(self.x[:2*i] + (1, 1) + self.x[2*i+2:])
                          for i in self.groups)

    def repaired(self, depth):
        @cache
        def state(used):
            w = tuple(0 if (used >> i) & 1 else bit for i, bit in enumerate(self.x))
            root = self.B(w)
            if used.bit_count() == depth:
                return root
            child = tuple(1 if (used >> i) & 1 else state(used | (1 << i))
                          for i in range(2*self.m))
            return self.meet(root, self.guard(child, True))

        return self.meet(self.join(self.A(self.x), state(0)), self.forces())

    def colored(self, k):
        # Use one explicit coloring per k-set for this small replay.
        n = 2*self.m
        near, no_dual = [], []
        for anchors in combinations(self.groups, k):
            color = [anchors.index(i) if i in anchors else 0 for i in self.groups]
            parts = [[i for i in self.groups if color[i] == j] for j in range(k)]
            allowed = self.every(self.few_holes(self.x, part, 2)[1] for part in parts)
            # Direct leave-one-out parity, using the same gates wherever possible.
            rails = [self.parity(self.x, [t for t in parts[color[i]] if t != i])
                     for i in self.groups]
            tests, erased = [], []
            for h in range(self.e):
                for skip in combinations(self.groups, h):
                    for sig in product((0, 1), repeat=k):
                        u = tuple(self.x[i] if i//2 in skip else self.join(
                            self.x[i], rails[i//2][sig[color[i//2]] ^ (i % 2)])
                            for i in range(n))
                        z = tuple(1 if i//2 in skip else u[i ^ 1] for i in range(n))
                        a = self.A(u)
                        tests.append(self.join(a, self.guard(z, True)))
                        erased.append(a)
            near.append(self.meet(allowed, self.every(tests)))
            no_dual.append(self.meet(allowed, self.every(erased)))
        many = []
        r = k // (self.e-1)
        for part in range(r):
            for group in combinations(self.groups[part::r], self.e):
                w = tuple(0 if i//2 in group else bit for i, bit in enumerate(self.x))
                many.append(self.B(w))
        many = self.some(many)
        fixed = self.meet(self.B(self.x), self.forces())

        def top(wire):
            return self.join(self.A(self.x), self.meet(fixed, self.join(many, wire)))

        return top(self.some(near)), top(self.some(no_dual))


def independent(x, m, e):
    cols = [(x >> (2*i)) & 3 for i in range(m)]
    holes = cols.count(0)
    return 3 in cols or bool(x & 1 and holes < e) or (
        not holes and cols[1:].count(2) % 2 == 0)


def check(m, e, k, target):
    full = (1 << (2*m)) - 1
    g = [independent(x, m, e) for x in range(full+1)]
    expect = sum(1 << x for x in range(full+1)
                 if (x & 2 if target == "R" else
                     any((x >> (2*i)) & 3 == 3 for i in range(m)) if target == "collision" else
                     all(x & (3 << (2*i)) for i in range(m))))
    c = Circuit(m, e, target)
    assert c.val[c.guard(c.x)] == sum(1 << x for x in range(full+1) if g[x])
    assert len(c.ops) <= (2*e+9)*m-3
    assert c.val[c.guard(c.x, True)] == sum(1 << x for x in range(full+1) if not g[full ^ x])
    bits = [1 << i for i in range(2*m)]
    ones = sum(g[x] and not any(g[x ^ i] for i in bits if x & i) for x in range(full+1))
    zeros = sum(not g[x] and all(g[x | i] for i in bits if not x & i) for x in range(full+1))
    assert ones == m + comb(m-1, e-1) * 2**(m-e) + 2**(m-2)
    assert zeros == comb(m-1, e) * 2**(m-e-1) + 2**(m-1)

    def run(depth=None):
        dag = Circuit(m, e, target)
        if depth is None:
            node, other = dag.colored(k)
            errors = (dag.val[other] ^ expect).bit_count()
        else:
            node = dag.repaired(depth)
            assert len(dag.sites) == m + sum(comb(2*m, i) for i in range(depth+1))
            errors = None
        value = dag.val[node]
        assert len(dag.ops) == len(dag.val) - 2*m - 2
        return (value ^ expect).bit_count(), len(dag.sites), errors

    bad, repair_sites, _ = run(e)
    short, _, _ = run(e-1)
    fail, color_sites, omit = run()
    assert bad == fail == 0
    print(m, e, k, target, ones, zeros, repair_sites, color_sites, bad, fail, short, omit)
    return short, omit


if __name__ == "__main__":
    print("m e k target min max repair-sites color-sites repair-errors color-errors short no-dual")
    errors = [check(m, e, k, target) for m, e, k in [(4, 2, 2), (5, 2, 3), (6, 3, 4)]
              for target in ("R", "full", "collision")]
    assert all(any(row[i] for row in errors) for i in (0, 1))
