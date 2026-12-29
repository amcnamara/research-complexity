"""Exhaustive finite checks on the synthetic functions. No external inputs."""

from collections import defaultdict
from functools import cache
from itertools import product
from math import comb


class Circuit:
    """Physical gates in insertion order. A truth table is indexed by words."""

    def __init__(self, n):
        self.n = n
        self.full = (1 << (1 << n)) - 1
        self.var = [sum(1 << x for x in range(1 << n) if x >> i & 1) for i in range(n)]
        self.nodes = []
        self.pos = [self.leaf(t) for t in self.var]
        self.neg = [self.leaf(t ^ self.full) for t in self.var]
        self.one, self.zero = self.leaf(self.full), self.leaf(0)

    def leaf(self, bits):
        self.nodes.append((bits, "", ()))
        return len(self.nodes) - 1

    def table(self, g):
        return self.nodes[g][0]

    def support(self, f):
        return sum(1 << i for i, mask in enumerate(self.var)
                   if (f ^ (f >> (1 << i))) & (self.full ^ mask))

    def gate(self, op, p, q):
        a, b = self.table(p), self.table(q)
        self.nodes.append((a & b if op == "&" else a | b, op, (p, q)))
        return len(self.nodes) - 1

    def fold(self, op, args):
        k = len(args) // 2
        if not k:
            return args[0]
        return self.gate(op, self.fold(op, args[:k]), self.fold(op, args[k:]))

    def path(self, order):
        """Four endpoint conditions per interval, dividing disjoint vertices."""
        def block(row):
            k = len(row) // 2
            if not k:
                i = row[0]
                return {(0, 0): self.neg[i], (1, 1): self.pos[i],
                        (0, 1): self.zero, (1, 0): self.zero}
            left, right = block(row[:k]), block(row[k:])
            return {(a, b): self.fold("|", [self.gate("&", left[a, u], right[v, b])
                                           for u, v in [(0, 0), (0, 1), (1, 0)]])
                    for a, b in product(range(2), repeat=2)}
        return self.fold("|", list(block(order).values()))

    def positive(self, orders, h):
        if h == 1:
            f = self.one
            for i, j in edges(orders):
                f = self.gate("|", self.gate("&", f, self.neg[i]),
                              self.gate("&", f, self.neg[j]))
            return f
        blocks = [self.path(p[i:i+h]) for p in orders for i in range(0, len(p)-1, h-1)]
        f = blocks[0]
        for g in blocks[1:]:
            f = self.gate("&", f, g)
        return f

    def profile(self, root):
        local, costs = {}, {}

        def visit(g):
            if g in costs:
                return costs[g]
            _, op, kids = self.nodes[g]
            if not op:
                costs[g] = (0, 0, 0)
            else:
                i, j = kids
                left, right = visit(i), visit(j)
                joint = self.support(self.table(i)) & self.support(self.table(j))
                local[g] = joint.bit_count() if op == "&" else 0
                costs[g] = tuple(max(u, v) + w for u, v, w in
                                 zip(left, right, (1, int(op == "&"), local[g])))
            return costs[g]

        d, a, w = visit(root)
        return len(costs), d, a, w, max(local.values(), default=0), sum(local.values())

    def pin(self, bits, domain, values):
        for i, mask in enumerate(self.var):
            if domain >> i & 1:
                if values >> i & 1:
                    bits &= mask
                    bits |= bits >> (1 << i)
                else:
                    bits &= self.full ^ mask
                    bits |= bits << (1 << i)
        return bits


def edges(orders):
    return [(i, j) for path in orders for i, j in zip(path, path[1:])]


def expand(c, root, drop, high):
    """Test two choices of split order and both pin retention conventions."""
    states, entries = {}, defaultdict(set)
    dep = cache(c.support)
    pin = cache(c.pin)

    def descend(g, mask, val):
        if drop:
            mask &= dep(c.table(g))
            val &= mask
        f = pin(c.table(g), mask, val)
        entries[g].add(f)
        return visit(g, mask, val)

    def visit(g, mask, val):
        key = (g, mask, val)
        if key in states:
            return states[key][0]
        bits, op, kids = c.nodes[g]
        f = pin(bits, mask, val)
        assert not dep(f) & mask
        if not op:
            states[key] = (f, 0, "", (), 0)
            return f
        i, j = kids
        raw = dep(c.table(i)) & dep(c.table(j))
        share = dep(pin(c.table(i), mask, val)) & dep(pin(c.table(j), mask, val))
        assert not (share & ~raw) and not (share & mask)
        if op == "&" and share:
            b = 1 << (share.bit_length()-1) if high else share & -share
            idx = b.bit_length()-1
            lo, hi = visit(g, mask | b, val), visit(g, mask | b, val | b)
            assert not (dep(lo) | dep(hi)) & b
            op, flag = "split", c.var[idx]
            assert (lo & (flag ^ c.full)) | (hi & flag) == f
            children = ((g, mask | b, val), (g, mask | b, val | b))
        else:
            lo, hi = descend(i, mask, val), descend(j, mask, val)
            assert (lo & hi if op == "&" else lo | hi) == f
            if op == "&":
                assert not dep(lo) & dep(hi)
            flag = 0
            children = []
            for child in kids:
                dom = mask & dep(c.table(child)) if drop else mask
                children.append((child, dom, val & dom))
        rank = max(states[t][1] for t in children) + (2 if op == "split" else 1)
        states[key] = (f, rank, op, (lo, hi), flag)
        return f

    out = descend(root, 0, 0)
    chosen = {}
    for f, height, op, args, flag in states.values():
        if f not in chosen or height < chosen[f][0]:
            chosen[f] = (height, op, args, flag)
    # Redirect each edge to the lowest-height producer of its truth table.
    evaluated = {}
    for f, (height, op, args, flag) in sorted(chosen.items(), key=lambda x: x[1][0]):
        if not op:
            assert f in {0, c.full, *c.var, *(t ^ c.full for t in c.var)}
            evaluated[f] = f
            continue
        assert all(chosen[t][0] < height for t in args)
        a, b = (evaluated[t] for t in args)
        if op == "split":
            v = (a & (flag ^ c.full)) | (b & flag)
        else:
            v = a & b if op == "&" else a | b
        assert v == f
        evaluated[f] = v
    size, depth, _, w, _, _ = c.profile(root)
    cap = max(t[1].bit_count() for t in states)
    assert cap <= w and evaluated[out] == c.table(root)
    assert chosen[out][0] <= depth + 2*w
    assert len(states) <= size * sum(2**j * comb(c.n, j) for j in range(cap+1))
    return (len(states), len(chosen), cap), entries


def templates():
    orders = [tuple(range(6)), (0, 3, 2, 5, 4, 1)]
    n = 6
    tests, runs = 0, 0
    for h in range(1, n+1):
        c = Circuit(n+3)
        f = c.positive(orders, h)
        bad = c.fold("|", [c.gate("&", c.pos[i], c.pos[j]) for i, j in edges(orders)])
        assert c.table(f) ^ c.table(bad) == c.full
        a, b, z = c.pos[n:]
        eq = c.gate("|", c.gate("&", a, z), c.gate("&", c.neg[n], c.neg[n+2]))
        ne = c.gate("|", c.gate("&", a, c.neg[n+2]), c.gate("&", c.neg[n], z))
        for choose_a in (False, True):
            yes, no = (c.gate("&", f, eq), c.gate("|", bad, ne)) if choose_a else (f, bad)
            out = c.gate("|", c.gate("&", yes, b), c.gate("&", no, a))
            size, d, ad, w, peak, aggregate = c.profile(out)
            assert peak <= h and w <= min(ad*h, aggregate)
            for x in range(1 << (n+3)):
                u, v, t = (x >> i & 1 for i in range(n, n+3))
                ok = all(not ((x >> i & 1) and (x >> j & 1)) for i, j in edges(orders))
                expected = u if not ok or (choose_a and u != t) else v
                assert (c.table(out) >> x & 1) == expected
                tests += 1
        p = Circuit(n)
        root = p.positive(orders, h)
        stats = []
        for drop, high in product(range(2), repeat=2):
            row, _ = expand(p, root, drop, high)
            stats.append(row)
            runs += 1
        print(f"h={h} positive profile {p.profile(root)} expansion range {min(stats)} {max(stats)}")
    print("colour tests", tests, "expansions", runs)


def controls():
    k = 4
    c = Circuit(2*k)
    q = c.fold("&", [c.gate("|", c.neg[i], c.neg[i+k]) for i in range(k)])
    f = q
    for j in range(k):
        f = c.gate("|", c.gate("&", c.pos[j], f), c.gate("&", c.neg[j], f))
    assert c.table(f) == c.table(q)
    assert c.profile(q)[4] == 0 and c.profile(f)[4] == 1
    for drop, high in product(range(2), repeat=2):
        _, entries = expand(c, f, drop, high)
        assert len(entries[q]) == 2**k
    # Copies are independent physical positions until restricted to the diagonal.
    p, second = tuple(range(k)), (0, 3, 2, 1)
    r = tuple(i + k for i in second)
    duplicate = c.gate("&", c.path(p), c.path(r))
    direct = c.gate("&", c.path(p), c.path(second))
    assert c.profile(direct)[4] == k
    assert c.profile(duplicate)[4] == 0
    for x in range(1 << k):
        good = int(all(not ((x >> i & 1) and (x >> j & 1)) for i, j in edges([p, second])))
        assert (c.table(duplicate) >> (x | (x << k)) & 1) == good
        assert (c.table(direct) >> x & 1) == good

    # The child at the OR mentions x but depends only on y.
    x, y = c.pos[:2]
    child = c.gate("|", c.gate("&", x, y), c.gate("&", c.neg[0], y))
    top = c.gate("&", child, x)
    repeated = c.gate("&", x, top)
    assert c.profile(top)[4] == 0 and c.profile(repeated)[4] == 1
    for drop in (False, True):
        expand(c, repeated, drop, False)
        conflict = c.gate("&", x, c.neg[0])
        assert not c.support(c.table(conflict)) and c.profile(conflict)[4] == 1
        expand(c, conflict, drop, True)
    print("shared-gate residuals", 2**k, "duplicate and cancellation controls passed")


def variable_names():
    n = 3
    width = (5*n-2).bit_length()
    c = Circuit(n + 2*width)

    def eq(index, slot):
        start = n + slot*width
        return c.fold("&", [(c.pos if (3+index) >> j & 1 else c.neg)[start+j]
                            for j in range(width)])

    left, right = ([eq(i, slot) for i in range(n)] for slot in [0, 1])
    prefix_gate = c.gate("|", c.neg[0], c.neg[1])
    hit = [c.gate("|", left[i], right[i]) for i in range(n)]
    update = c.fold("|", [c.gate("&", c.gate("&", prefix_gate, c.neg[i]), hit[i])
                          for i in range(n)])
    violation = c.one
    for name in (left, right):
        violation = c.fold("|", [c.gate("&", c.gate("&", violation, c.pos[i]), name[i])
                                 for i in range(n)])
    assert c.profile(update)[4] == c.profile(violation)[4] == 1
    count = 0
    for x, i, j in product(range(1 << n), range(n), range(n)):
        if i == j:
            continue
        y = x | ((3+i) << n) | ((3+j) << (n+width))
        both = (x >> i & 1) and (x >> j & 1)
        assert (c.table(violation) >> y & 1) == both
        assert (c.table(update) >> y & 1) == int((x & 3) != 3 and not both)
        count += 1
    print("variable-name rows", count)


if __name__ == "__main__":
    templates()
    controls()
    variable_names()
