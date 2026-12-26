"""Audit symbolic edge labels and prescribed record choices.
No graph decision procedure is needed. Indices of data vertices start at zero.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt

checks = Counter()


def pair(i, j):
    assert i != j
    return (min(i, j), max(i, j))


class Layout:
    def __init__(self, u, j):
        self.u, self.j = u, j
        self.k, self.L = (u+1)//2, isqrt(j-1)+1
        self.parts, self.names, self.settings = {}, [], []

        def add(part, choice, values):
            key = len(self.names)
            self.names.append((part, choice))
            self.settings.append(values)
            self.parts.setdefault(part, {})[choice] = key

        for axis in ("row", "col"):
            for i in range(self.L):
                add(axis, i, {axis: i})
        for x in range(u):
            for side, axis in (("l", "row"), ("r", "col")):
                add((side, x), None, {x: 0})
                for i in range(self.L):
                    add((side, x), i, {x: 1, axis: i})

        p = (u-1).bit_length()
        words = [[i if i < u else None] for i in range(1 << p)]
        self.adders = []
        for level in range(1, p+1):
            nxt = []
            for l, r in zip(words[::2], words[1::2]):
                out, carry = [], None
                for q, (x, y) in enumerate(zip(l, r)):
                    part = ("add", len(self.adders))
                    inputs = (x, y, carry)
                    s, carry = (part, "s"), (part, "c")
                    for a, b, c in product((0, 1), repeat=3):
                        if any(w is None and val for w, val in zip(inputs, (a, b, c))):
                            continue
                        hi, low = divmod(a+b+c, 2)
                        if level == p and low != (self.k >> q & 1):
                            continue
                        if level == p and q == p-1 and hi != (self.k >> p & 1):
                            continue
                        setting = dict(zip(inputs, (a, b, c)))
                        setting.pop(None, None)
                        setting.update({s: low, carry: hi})
                        add(part, (a, b, c), setting)
                    self.adders.append((part, inputs))
                    out.append(s)
                nxt.append(out + [carry])
            words = nxt

        self.z, self.b = len(self.names), len(self.parts)
        cnt = 2*(1 << p)-p-2
        assert len(self.adders) == cnt
        assert self.b == 2+2*u+cnt and all(self.parts.values())
        assert 2 <= self.b <= self.z <= 2*self.L*(u+1)+2*u+8*cnt <= 40*self.L*u

        # Materialize every undirected core position once. A tag is a data
        # wire, an enable position or a constant. No slot order is inferred
        # from which pairs are useful for some input.
        self.edges = {}
        for a, b in combinations(range(self.z), 2):
            (m, x), (n, y) = self.names[a], self.names[b]
            left, right = self.settings[a], self.settings[b]
            ok = m != n and all(left[w] == right[w] for w in left.keys() & right.keys())
            label = int(ok)
            if (m, n) == ("row", "col"):
                cell = self.L*x+y
                label = ("on", cell) if cell < j else 0
            elif (m[0], n[0]) == ("l", "r") and m[1] < n[1] and x is not None and y is not None:
                assert ok
                cell = self.L*x+y
                label = ("bit", cell, m[1], n[1]) if cell < j else 0
            self.edges[a, b] = label
        checks["core_positions"] += len(self.edges)

    def inventory(self):
        P, E, L = self.parts, self.edges, self.L
        for cell in range(L*L):
            a, b = divmod(cell, L)
            on = E[pair(P["row"][a], P["col"][b])]
            assert on == (("on", cell) if cell < self.j else 0)
            for x, y in combinations(range(self.u), 2):
                bit = E[pair(P["l", x][a], P["r", y][b])]
                assert bit == (("bit", cell, x, y) if cell < self.j else 0)
                assert E[pair(P["l", y][a], P["r", x][b])] == 1
            for x in range(self.u):
                for l, r in product(P["l", x], P["r", x]):
                    eq = E[pair(P["l", x][l], P["r", x][r])]
                    assert eq == ((l is None) == (r is None))
                    if l is not None:
                        assert E[pair(P["row"][a], P["l", x][l])] == (a == l)
                    if r is not None:
                        assert E[pair(P["col"][b], P["r", x][r])] == (b == r)
        counts = Counter(E.values())
        assert sum(counts.values()) == comb(self.z, 2)
        assert all(n == 1 for k, n in counts.items() if k not in (0, 1))
        assert len(counts) == 2+self.j*(1+comb(self.u, 2))

    def records(self, mask):
        # Follow the deterministic record for a supplied membership word.
        # Only the final output restrictions can remove it.
        values = {i: mask >> i & 1 for i in range(self.u)}
        taken = []
        for part, inputs in self.adders:
            rec = tuple(0 if w is None else values[w] for w in inputs)
            if rec not in self.parts[part]:
                return None
            v = self.parts[part][rec]
            taken.append(v)
            values.update(self.settings[v])
        return taken

    def prescribed(self, mask, cell, l_change=None, r_change=None):
        # Exact required labels for the indicated membership and selector.
        rec = self.records(mask)
        assert rec is not None
        a, b = divmod(cell, self.L)
        P = self.parts
        chosen = [P["row"][a], P["col"][b]] + rec
        for x in range(self.u):
            yes = mask >> x & 1
            l = (l_change or {}).get(x, a)
            r = (r_change or {}).get(x, b)
            chosen.extend((P["l", x][l if yes else None], P["r", x][r if yes else None]))
        assert len(chosen) == self.b == len({self.names[v][0] for v in chosen})
        return Counter(self.edges[pair(x, y)] for x, y in combinations(chosen, 2))

    def words(self):
        for mask in range(1 << self.u):
            assert (self.records(mask) is not None) == (mask.bit_count() == self.k)
            checks["membership_words"] += 1
            if mask.bit_count() != self.k:
                continue
            members = [x for x in range(self.u) if mask >> x & 1]
            for cell in range(self.L**2):
                labels = self.prescribed(mask, cell)
                if cell >= self.j:
                    assert labels[0] > 0
                    checks["holes"] += 1
                    continue
                want = Counter([("on", cell)] +
                               [("bit", cell, a, b) for a, b in combinations(members, 2)])
                want[1] = comb(self.b, 2) - sum(want.values())
                assert labels == want
                checks["supports"] += 1

    def stages(self):
        # High data positions for prescribed examples, including disabled
        # graphs. Compare the whole edge sets using symmetric differences.
        z, j, u = self.z, self.j, self.u
        E = self.edges
        fixed = {e for e in E if E[e] == 1}
        pos = {tag: e for e, tag in E.items() if tag not in (0, 1)}
        allbits = {tag for tag in pos if tag[0] == "bit"}
        possible = list(combinations(range(self.k), 2))
        words = [set(), allbits, {w for w in allbits if sum(w[1:]) % 2}]
        if possible:
            for winner in range(j):
                # Each earlier copy has exactly one missing edge among the
                # first k vertices and no other edges. The winner has just
                # that k-clique. Every later copy is full.
                words.append({w for w in allbits if w[1] > winner or
                              (w[3] < self.k and (w[1] == winner or
                               w[2:] != possible[w[1] % len(possible)]))})
        # Follow just the prescribed first k names through activation.
        # Keep the indicator of the empty data requirement when k=1.
        req = []
        for cell in range(j):
            tags = self.prescribed((1 << self.k)-1, cell)
            assert not tags[0]
            req.append({pos[t] for t in tags if t != 1})
        threshold = 80*self.L*u
        for v in (threshold, threshold+1):
            B = (v+1)//2
            extra = B-self.b
            assert 0 <= extra <= v-z and self.z <= v//2
            pad = comb(extra, 2) + extra*z
            C = len(fixed)+pad+1
            for case, bits in enumerate(words):
                prev = None
                for i in range(j):
                    high = fixed | {pos[t] for t in bits} | {pos["on", p] for p in range(i+1)}
                    assert len(high)+pad == C+len(bits)+i
                    if prev is not None:
                        assert high-prev == {pos["on", i]} and not prev-high
                    if case >= 3 or self.k == 1:
                        first = case-3 if self.k > 1 else 0
                        for p, need in enumerate(req):
                            assert (need <= high) == (first <= p <= i)
                            checks["activation"] += 1
                    prev = high
                    checks["stages"] += 1


def mixed_controls():
    # On enabled copies 0 and 1, the only nonisolated data vertices
    # are 0,1,2. Each lacks a different edge. Disabled copies are full.
    g = Layout(5, 4)
    missing = {("bit", 0, 1, 2), ("bit", 1, 0, 1)}
    for cell in (0, 1):
        assert missing.intersection(g.prescribed(7, cell))
    for cell in (2, 3):
        assert ("on", cell) in g.prescribed(7, cell)
    for wrong, extra in ((g.prescribed(7, 0, r_change={2: 1}), 1),
                         (g.prescribed(7, 0, l_change={1: 1}), 2)):
        # All required data labels would pass, including the borrowed one.
        # Constant consistency edges alone block the attempted mixture.
        assert not missing.intersection(wrong)
        assert ("on", 0) in wrong and any(t[:2] == ("bit", extra)
                                         for t in wrong if isinstance(t, tuple))
        assert wrong[0] > 0
        checks["blocked_mixtures"] += 1


if __name__ == "__main__":
    for u, j in product(range(2, 11), (1, 2, 3, 4, 5, 8, 9, 10)):
        g = Layout(u, j)
        g.inventory()
        g.words()
        g.stages()
        checks["layouts"] += 1
    mixed_controls()
    print(dict(checks))
