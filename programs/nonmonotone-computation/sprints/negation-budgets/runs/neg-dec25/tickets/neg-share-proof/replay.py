"""Exact Boolean and integer checks for the two stated tournament selectors.

The bits of a Python integer index the orientations. No gate minimization, search
for circuits, linear program, or dependence on a third-party package.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial


def pair(a, b):
    return min(a, b), max(a, b)


class Circuit:
    def __init__(self, n):
        self.n = n
        self.labels = range(1, n + 1)
        self.edge = list(combinations(self.labels, 2))
        self.words = 1 << len(self.edge)
        self.all = (1 << self.words) - 1
        self.value = [0, self.all]
        self.ops = [("const",), ("const",)]
        self.data = {}
        self.neg = {}
        for t, e in enumerate(self.edge):
            stride = 1 << t
            self.data[e] = len(self.value)
            self.value.append((self.all // ((1 << stride) + 1)) << stride)
            self.ops.append(("input",))
        self.gate_start = len(self.ops)

    def gate(self, op, a, b=None):
        if op == "~" and a < 2:
            return 1 - a
        if op == "~" and a in self.neg:
            return self.neg[a]
        if op == "&" and 1 in (a, b):
            return b if a == 1 else a
        if op == "|" and 0 in (a, b):
            return b if a == 0 else a
        v = len(self.ops)
        if op == "~":
            self.neg[a] = v
            self.ops.append((op, a))
            self.value.append(self.all ^ self.value[a])
        else:
            self.ops.append((op, a, b))
            x, y = self.value[a], self.value[b]
            self.value.append(x & y if op == "&" else x | y)
        return v

    def meet(self, *wires):
        u = 1
        for v in wires:
            u = self.gate("&", u, v)
        return u

    def join(self, wires):
        u = 0
        for v in wires:
            u = self.gate("|", u, v)
        return u

    def win(self, a, b):
        p = self.data[pair(a, b)]
        return p if a > b else self.gate("~", p)

    def price(self, outputs):
        """Union of cones versus sum with multiplicity after full unfolding."""
        live = set(outputs)
        size = [0] * len(self.ops)
        counts = Counter()
        for i in range(len(self.ops) - 1, self.gate_start - 1, -1):
            if i in live:
                op, *children = self.ops[i]
                live.update(children)
                if op == "~" and children[0] < self.gate_start:
                    op = "input NOT"
                counts[op] += 1
        for i in range(self.gate_start, len(self.ops)):
            size[i] = 1 + sum(size[t] for t in self.ops[i][1:])
        return (counts.total(), sum(size[t] for t in outputs),
                counts["input NOT"], counts["~"], counts["|"])

    def build(self, base):
        """Base 3 is the first selector. Base 4 uses the twelve-cube partition."""
        n, V = self.n, self.labels
        first = {}
        high = {}
        old_star = {}
        for h in V:
            p = 1
            for k in range(1, h):
                first[k, h] = self.meet(p, self.win(k, h))
                p = self.meet(p, self.win(h, k))
            high[h] = p
        absent = {n: 1}
        for t in range(n, 1 if base == 3 else base, -1):
            absent[t - 1] = self.meet(absent[t], self.gate("~", high[t]))
        flags = {}
        if base == 3:
            jv = {j: self.meet(high[j], absent[j]) for j in V}
        defeats = {}
        for j in V:
            lead = 1
            for h in range(j + 1, n + 1):
                if base == 3:
                    defeats[j, h] = self.meet(jv[j], lead, self.win(h, j))
                else:
                    old_star[j, h] = self.meet(high[j], lead)
                lead = self.meet(lead, self.win(j, h))
            flags[j,] = self.meet(high[j], lead)
        for h in range(3, n + 1):
            for j in range(1, h):
                for k in range(1, h):
                    if j == k:
                        continue
                    if base == 3:
                        u = self.meet(defeats[j, h], first[k, h])
                    elif h <= 4:
                        other, = {1, 2, 3, 4} - {j, h, k}
                        u = self.meet(self.win(h, j), self.win(j, k), self.win(k, h),
                                      self.win(5-other, other), absent[4])
                    else:
                        u = self.meet(old_star[j, h], self.win(h, j),
                                      first[k, h], absent[h])
                    flags[j, h, k] = u
        if base == 3:
            hv = {h: self.join(defeats[j, h] for j in range(1, h)) for h in V}
            kv = {k: self.join(self.meet(hv[h], first[k, h])
                               for h in range(k+1, n+1)) for k in V}
            code = []
            for pos, vector in enumerate((jv, hv, kv)):
                for s in range(n.bit_length()):
                    u = self.join(vector[i] for i in V if i >> s & 1)
                    check = 0
                    for w, g in flags.items():
                        if pos < len(w) and w[pos] >> s & 1:
                            check |= self.value[g]
                    assert self.value[u] == check
                    code.append(u)
            print("  binary K, tree, literal NOT, inner NOT, OR", self.price(code))
        return flags

    def mask(self, cube):
        ans = self.all
        for a, b in cube:
            bit = self.value[self.data[pair(a, b)]]
            ans &= bit if a > b else self.all ^ bit
        return ans

    def expand(self, root, validity):
        """Equation (6) in reverse gate order. Sets identify repeated wires."""
        cur = Counter({frozenset([root]): 1})
        for i in range(root, self.gate_start - 1, -1):
            kind, *ts = self.ops[i]
            if kind == "~" and ts[0] < self.gate_start:
                continue
            nxt = Counter()
            for term, c in cur.items():
                if i not in term:
                    nxt[term] += c
                    continue
                u = term - {i}
                t = frozenset(ts)
                if kind == "&":
                    nxt[u | t] += c
                elif kind == "~":
                    nxt[u] += c
                    nxt[u | t] -= c
                else:
                    assert kind == "|"
                    for v in ts:
                        nxt[u | {v}] += c
                    nxt[u | t] -= c
            cur = nxt
        out = Counter()
        for term, c in cur.items():
            directed = set(validity)
            if 0 in term:
                continue
            for i in term - {1}:
                if i < self.gate_start:
                    a, b = self.edge[i - 2]
                    directed.add((b, a))
                else:
                    op, j = self.ops[i]
                    assert op == "~" and j < self.gate_start
                    directed.add(self.edge[j - 2])
            if all((v, u) not in directed for u, v in directed):
                out[frozenset(directed)] += c
        return {w: c for w, c in out.items() if c}

    def check_flags(self, flags, base):
        total = 0
        signed = positive = 0
        assert len(flags) == self.n + 2 * comb(self.n, 3)
        for label, wire in flags.items():
            y = self.value[wire]
            assert y and not total & y
            total |= y
            if len(label) == 1:
                h = self.n
                valid = {(label[0], t) for t in self.labels if t != label[0]}
            else:
                j, t, k = label
                h = max(base, t)
                valid = {(t, j), (j, k), (k, t)}
            assert y & ~self.mask(valid) == 0
            expansion = self.expand(wire, valid)
            assert len(expansion) == 2 ** (self.n-h)
            assert set(map(abs, expansion.values())) == {1}
            # The integer sum of squared residuals across the entire cube.
            terms = [(self.mask(term), c) for term, c in expansion.items()]
            terms.append((y, -1))
            assert sum(c * d * (a & b).bit_count()
                       for a, c in terms for b, d in terms) == 0
            signed += len(expansion)
            # Recover the common cube with all later blocks unspecified.
            common = set.intersection(*(set(w) for w in expansion))
            union = 0
            for failures in product(*(range(1, t) for t in range(h+1, self.n+1))):
                cells = set(common)
                for t, a in enumerate(failures, start=h+1):
                    cells.update((t, i) for i in range(1, a))
                    cells.add((a, t))
                cell = self.mask(cells)
                assert cell and not cell & union
                union |= cell
                positive += 1
            assert union == y
        assert total == self.all
        n = self.n
        expected = (2**(n+1) if base == 3 else 15 * 2**(n-3)) - n*n - 2
        assert signed == expected
        expected = n + sum(factorial(n-1)//factorial(i) for i in range(n-2))
        if base == 4:
            expected -= 2 * factorial(n-1)//3
        assert positive == expected
        counts = self.price(list(flags.values()))
        if base == 4:
            assert counts[3:] == (n-4, 0)
        print("  base", base, "one-hot K, tree, literal NOT, inner NOT, OR",
              counts, "signed, positive", signed, positive)

    def chain(self, flags):
        w = 0
        for i in self.labels:
            assert self.value[flags[i,]] >> w & 1
            for t in range(self.n, i, -1):
                w |= 1 << self.edge.index((i, t))
                label = (i, t, i+1) if t > i+1 else (t,)
                assert self.value[flags[label]] >> w & 1
        assert w == self.words - 1

    def check_residual(self):
        """Peel 5,6,... below the live block. Test every intermediate wire."""
        raw = [w for w in range(self.words)
               if all((w >> t & 1) == (a >= 5)
                      for t, (a, b) in enumerate(self.edge) if b >= 5)]
        assert len(raw) == 64
        for y in self.value:
            points = [x for x in raw if (y >> x) & 1]
            if not points:
                continue
            fixed = (1 << len(self.edge))-1
            for x in points:
                fixed &= ~(points[0] ^ x)
            assert points == [x for x in raw if not (points[0] ^ x) & fixed]


def main():
    for n in range(3, 7):
        print("vertices", n, "orientations", 1 << comb(n, 2))
        for base in range(3, min(n, 4)+1):
            c = Circuit(n)
            flags = c.build(base)
            c.check_flags(flags, base)
            if base == 3:
                c.chain(flags)
            else:
                c.check_residual()


if __name__ == "__main__":
    main()
