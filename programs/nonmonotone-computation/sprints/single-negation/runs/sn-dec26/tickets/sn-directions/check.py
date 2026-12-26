"""Checks for transfer.md and lower.md. Python 3.12+, no external dependencies."""

from itertools import combinations, product

L = "ijabc"
R = "pirwt"
EL = ("ij", "ja", "ab", "bc", "ca")
ER = ("pi", "ir", "rw", "wt", "tr")
TAGS = "jabciprwt"


def subsets(items):
    for k in range(len(items) + 1):
        for t in combinations(items, k):
            yield frozenset(t)


def allowed(t, side, edges):
    return any((t & set(side)).issubset(edge) for edge in edges)


def legal(t, exact_p, exact_n):
    return bool((not exact_p or t & set("jabc")) and t & set(R)
                and allowed(t, L, EL) and (not exact_n or allowed(t, R, ER)))


def local_table():
    total = 0
    for left, right, g in [(True, False, True), (False, False, False),
                           (False, False, True), (False, True, False)]:
        valid = [t for t in subsets(TAGS) if legal(t, left, right)]
        for x in valid:
            add = set()
            if left:
                for k, v in zip("jabc", ("abc", "bi", "jci", "jai")):
                    if x.isdisjoint(v):
                        add.add(k)
            for k, v in zip("prwt", ("irwt", "pw", "pit", "pir")):
                if not right or x.isdisjoint(v):
                    add.add(k)
            if x.isdisjoint("abcrwt") and (not g or "p" not in x):
                add.add("i")
            assert legal(x & add, left, right)
            assert legal(x | add, left, right)
        total += len(valid)
    assert total == 539
    print("Tag rows across the four feasible modes:", total)


def cycles():
    # Choose one retained endpoint per edge. On a graph with one cycle,
    # the three triangle vertices exhaust their one extra place.
    for edges in (EL[1:], ER):
        passing = []
        for retained in product(*edges):
            rows = {v: {v} for v in "".join(edges)}
            for e, chosen in zip(edges, retained):
                for v in e:
                    rows[v].add(chosen)
            if all(len(s) <= 2 for s in rows.values()):
                passing.append("".join(retained))
                if edges == ER:
                    assert retained[0] == "i"
                else:
                    assert "a" in rows["j"]
        assert len(passing) == 2
        print("Endpoint choices for", edges, passing)


class DAG:
    """Truth tables on all 14 raw bits, counting one gate per binary operation."""
    labels = "uhklm" + TAGS
    width = 1 << len(labels)
    full = (1 << width) - 1

    def __init__(self):
        self.raw = {c: self.column(i) for i, c in enumerate(self.labels)}
        self.gates = 0

    def column(self, i):
        return (self.full // ((1 << (1 << i)) + 1)) << (1 << i)

    def combine(self, op, args):
        self.gates += max(0, len(args)-1)
        ans = self.full if op == "&" else 0
        for x in args:
            ans = ans & x if op == "&" else ans | x
        return ans

    def meet(self, *args):
        return self.combine("&", args)

    def join(self, *args):
        return self.combine("|", args)

    def bits(self, cols):
        return [self.raw[c] for c in cols]

    def bad(self, side, edges):
        blocked = [self.meet(*self.bits(pair)) for pair in combinations(side, 2)
                   if not any(set(pair) <= set(edge) for edge in edges)]
        triples = [self.meet(*self.bits(tr)) for tr in combinations(side, 3)]
        return self.join(*blocked, *triples)

    def dnf(self, cols, mask):
        # Minimal true words for a monotone truth table.
        return self.join(*(self.meet(*(v for i, v in enumerate(self.bits(cols)) if x >> i & 1))
                           for x in range(1 << len(cols))
                           if mask >> x & 1 and all(not (mask >> (x ^ (1 << i)) & 1)
                                                    for i in range(len(cols)) if x >> i & 1)))

    def pivotal(self, yes, fail):
        # Pair positions h,k encode P and l,m encode N.
        v, f = self.dnf("uhk", yes), self.dnf("ulm", fail)
        start = self.gates
        cp, dp = self.join(*self.bits("hk")), self.meet(*self.bits("hk"))
        cn, dn = self.join(*self.bits("lm")), self.meet(*self.bits("lm"))
        low = self.meet(cp, self.join(dp, v), self.join(dp, *self.bits("jabc")),
                        self.join(*self.bits(R)))
        high = self.join(dn, self.meet(cn, f), self.bad(L, EL),
                         self.meet(cn, self.bad(R, ER)))
        # The H-output uses one AND and one OR, with the extra argument frozen.
        h0 = high
        h1 = self.join(high, self.meet(low, self.full))
        assert self.gates - start == 4*2 + 93
        return h1 & ~h0

    def zeroes(self, separator):
        # The separator is one of constant zero, input, constant one.
        g = [0, self.raw["u"], self.full][separator]
        start = self.gates
        dp = self.meet(*self.bits("hk"))
        cn = self.join(*self.bits("lm"))
        t = dict(u=dp, h=0, k=0, l=self.full, m=self.full)
        for key, args in zip("jabc", ("abc", "bi", "jci", "jai")):
            t[key] = self.join(dp, *self.bits(args))
        for key, args in zip("prwt", ("irwt", "pw", "pit", "pir")):
            t[key] = self.meet(cn, self.join(*self.bits(args)))
        t["i"] = self.join(*self.bits("abcrwt"), self.meet(self.raw["p"], g))
        assert self.gates - start == 2*2 + 28
        return [self.full ^ t[c] for c in self.labels]


def all_positive():
    return [m for m in range(1 << 8)
            if all(m >> (x | i) & 1 for x in range(8) if m >> x & 1 for i in (1, 2, 4))]


def ones(table, width):
    for j, v in enumerate(table.to_bytes(width // 8, "little")):
        while v:
            bit = v & -v
            yield 8*j + bit.bit_length()-1
            v ^= bit


def components(w, n):
    todo = set(w)
    count = 0
    while todo:
        count += 1
        stack = [todo.pop()]
        while stack:
            x = stack.pop()
            for i in range(n):
                y = x ^ (1 << i)
                if y in todo:
                    todo.remove(y)
                    stack.append(y)
    return count


def transfer():
    fs = all_positive()
    assert len(fs) == 20
    dag = DAG()
    n, size = len(dag.labels), dag.width
    packed = [dag.zeroes(g) for g in range(3)]
    zs = [[sum(1 << j for j, col in enumerate(cols) if col >> x & 1)
           for x in range(size)] for cols in packed]
    for table in zs:
        for x in range(size):
            assert all(table[x | (1 << j)] & ~table[x] == 0 for j in range(n))
    fixed = sum(1 << dag.labels.index(c) for c in "hkjp")
    toward = sum(1 << dag.labels.index(c) for c in "hk" + R)
    shared = 1 << dag.labels.index("i")
    feasible = formulas = checked = 0
    cases = {}
    for yes, fail in product(fs, repeat=2):
        wp = dag.pivotal(yes, fail)
        pos = {u for u in (0, 1) if any(yes >> (u + s) & 1 for s in (2, 4))}
        neg = {u for u in (0, 1) if any(not (fail >> (u + s) & 1) for s in (2, 4))}
        valid = [g for g in range(3) if all(g+u >= 2 for u in pos)
                 and all(g+u < 2 for u in neg)]
        assert bool(valid) == pos.isdisjoint(neg)
        feasible += bool(valid)
        key = wp
        if key not in cases:
            w = set(ones(wp, size))
            assert components(w, n) == 1 and {fixed, fixed+1} <= w
            for x in w:
                # Simultaneous individually feasible moves to a fixed word.
                image = x
                for j in range(n):
                    bit = 1 << j
                    if (x ^ toward) & bit and x ^ bit in w:
                        image ^= bit
                assert image in w
            good = []
            for g, table in enumerate(zs):
                if all(x & table[x] in w and x | table[x] in w for x in w):
                    good.append(g)
                    assert all(bool(shared & table[fixed | u]) == (g + u < 2)
                               for u in (0, 1))
            cases[key] = good, len(w)
        good, width = cases[key]
        assert valid == good
        formulas += len(valid)
        checked += width * len(valid)
    print("One data bit, one pair per bank:", len(fs)**2, "verifier pairs,",
          len(cases), "sets, all connected,", feasible, "separable,", formulas,
          "working formulas,", checked, "pivots by case and formula")
    print("Gate counts beyond input circuits:", 4*2 + 93, "for H,", 2*2 + 28, "for T")


def products():
    for q in range(1, 4):
        # q independent triples, then optionally q isolated-choice pairs.
        for pairs in (0, q):
            ws = [sum(t << (3*j) for j, t in enumerate(tr))
                  for tr in product(range(1, 7), repeat=q)]
            w = [x | sum(c << (3*q + 2*j) for j, c in enumerate(choices))
                 for choices in product((1, 2), repeat=pairs) for x in ws]
            assert components(w, 3*q + 2*pairs) == 2**pairs
    for x in range(1, 7):
        for z in (7 ^ ((x >> 1) | (x & 1) << 2), 7 ^ ((x << 1 & 7) | (x >> 2))):
            assert 0 < (x & z) and (x | z) < 7
    assert not any(all(0 < (b & x) and (b | x) < 7 for x in range(1, 7))
                   for b in range(8))
    print("Products through three triples and three pairs passed")


if __name__ == "__main__":
    local_table()
    cycles()
    transfer()
    products()
