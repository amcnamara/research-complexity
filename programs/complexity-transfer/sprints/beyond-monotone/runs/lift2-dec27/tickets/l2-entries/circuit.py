"""Check all forced gates, guard implications, and a matched K4 example."""

from functools import cache
from itertools import combinations, product


class Gates:
    def __init__(self, inputs):
        self.input_count = inputs
        self.gates = []

    def put(self, kind, u, v):
        self.gates.append((kind, u, v))
        return self.input_count + len(self.gates) - 1

    def fold(self, kind, ids):
        u, *rest = ids
        for v in rest:
            u = self.put(kind, u, v)
        return u

    def run(self, inputs):
        val = list(inputs)
        assert len(val) == self.input_count
        for kind, u, v in self.gates:
            if kind == "or":
                val.append(val[u] | val[v])
            elif kind == "and":
                val.append(val[u] & val[v])
            else:
                assert kind == "not"
                val.append(1 - val[u])
        return tuple(val)


def at_most_one(gates, p):
    a = gates.put("or", p[0], p[1])
    b = p[0]
    for j in range(2, len(p)):
        b = gates.put("and", b, p[j-1])
        a = gates.put("or", gates.put("and", a, p[j]), b)
    return a


def cut(t):
    # Inputs are f, h, the conjunction H of all guards, p, d.
    gates = Gates(3 + 2*t)
    z = gates.put("not", 1, 1)
    terms = [gates.put("and", 0, 1)]
    for j in range(t):
        p, d = 3+j, 3+t+j
        a = gates.put("or", z, gates.put("and", 1, p))
        m = gates.put("or", gates.put("and", 0, p), gates.put("and", 2, d))
        terms.append(gates.put("and", a, m))
    out = gates.fold("or", terms)
    assert len(gates.gates) == 7*t+2

    @cache
    def exits(row, col):
        # At a monotone input to this part, some forward input is reachable.
        # At the cut output the traversal stops. Inspect both children on ties.
        x, y = gates.run(row), gates.run(col)
        assert x[out] == 1 and y[out] == 0
        possible = [int(a and not b) for a, b in zip(row, col)]
        for r, (_, u, v) in enumerate(gates.gates, start=gates.input_count):
            result = 0
            if x[r] and not y[r]:
                result = 2 if r == z else possible[u] | possible[v]
                assert result
            possible.append(result)
        return possible[out]

    return gates, exits


def bits(n):
    return product(range(2), repeat=n)


def abstract(t):
    gate, exits = cut(t)
    test = Gates(t)
    out = at_most_one(test, list(range(t)))
    assert len(test.gates) == 3*t-5
    pos, neg = set(), set()
    for p in bits(t):
        ok = int(sum(p) >= t-1)
        assert test.run(p)[out] == ok
        for d in bits(t):
            for h, g in bits(2):
                H = h & g & ok
                if h or any(p):
                    pos.add((1, h, H) + p + d)
                if not g or all(a != b for a, b in zip(p, d)):
                    neg.add((0, h, H) + p + d)
    assert all(gate.run(x)[-1] == 1 for x in pos)
    assert all(gate.run(y)[-1] == 0 for y in neg)
    forced = 0
    for x, y in product(pos, neg):
        p = x[3:3+t]
        diagonal = (not x[1] and sum(p) == 1 and y[2] and
                    y[3+p.index(1)] == 0)
        found = exits(x, y) == 2
        assert found == bool(diagonal)
        forced += found
    print("tags", t, "signature pairs", len(pos)*len(neg), "forced", forced)


def local_guard():
    checked = 0
    pairs = [[(r, r ^ (1 << i)) for r in range(16) if not (r >> i) & 1]
             for i in range(4)]
    for mask in range(16):
        for intercept in (0, 1):
            raw = sum(1 << r for r in range(16)
                      if (r & mask).bit_count() % 2 == intercept)
            sub = raw
            while True:
                for i in range(4):
                    sums = [((sub >> u) & 1) + ((sub >> v) & 1) for u, v in pairs[i]]
                    if min(sums):
                        if (mask >> i) & 1:
                            assert max(sums) == 1 and sub == raw
                        else:
                            assert raw == 65535
                    checked += 1
                if not sub:
                    break
                sub = (sub - 1) & raw
    print("star checks including all deletions", checked)


def matched():
    hard = list(combinations(range(4), 2))
    outer = list(combinations(range(4, 8), 2))
    matching = [(w, w+4) for w in range(4)]
    edges = hard + outer + matching
    tree = matching + [e for e in outer if 4 in e]
    tags = [e for e in outer if e not in tree]
    v, t = 8, len(tags)
    inc = [[e for e in edges if w in e] for w in range(v)]
    assert t == 3 and all(len(s) == 4 for s in inc)
    upper, exits = cut(t)
    gates = Gates(16*v)
    p, d, q = [], [], []
    for e in tags:
        w = e[0]
        r = 16*w + (1 << inc[w].index(e))
        p.append(r)
        d.append(r ^ (1 << inc[w].index((w-4, w))))
        q.append(gates.fold("or", [k for k in range(16*w,16*w+16) if k != r]))
    h = gates.fold("and", q)
    guard = []
    for e in tree:
        for w in e:
            bit = 1 << inc[w].index(e)
            for r in range(16):
                if r & bit == 0:
                    guard.append(gates.put("or", 16*w+r, 16*w+r+bit))
    held = gates.fold("and", [h, gates.fold("and", guard), at_most_one(gates, p)])
    assert len(gates.gates) + len(upper.gates) == 32*v + 25*t - 35

    def signature(word, f):
        val = gates.run((word >> k) & 1 for k in range(16*v))
        return (f,) + tuple(val[k] for k in [h, held, *p, *d])

    def row(selected):
        return sum(1 << (16*w + sum(1 << k for k, e in enumerate(inc[w])
                                    if e in selected)) for w in range(v))

    def column(table):
        word = 0
        for w in range(v):
            for r in range(16):
                parity = sum(table[e][(r >> k) & 1] for k, e in enumerate(inc[w])) % 2
                word |= int(parity == (w == 0)) << (16*w+r)
        return word

    rows = []
    for a in bits(6):
        active = {e for e, b in zip(hard, a) if b}
        for i, tag in enumerate(tags):
            x = row(active | {tag})
            sig = signature(x, 1)
            assert sig[1:3] == (0, 0)
            assert sig[3:6] == tuple(int(j == i) for j in range(t))
            rows.append((i, x, sig, a))
    hits = 0
    total = 0
    active_mask = (1 << 64) - 1
    for data in product(list(bits(2)), repeat=6):
        table = dict(zip(hard, data))
        expected = {}
        for _, x, _, a in rows:
            if a in expected:
                continue
            selected = [b[u] for b, u in zip(data, a)]
            defects = [w for w in range(4)
                       if sum(b for b, e in zip(selected, hard) if w in e) % 2 != (w == 0)]
            assert len(defects) % 2
            expected[a] = x & sum(65535 << (16*w) for w in defects)
        for j, tag in enumerate(tags):
            for e in outer + matching:
                table[e] = (0, int(e in tree or e == tag))
            y = column(table)
            sig = signature(y, 0)
            assert sig[1:3] == (1, 1)
            assert sig[3:6] == tuple(int(i != j) for i in range(t))
            for i, x, left, a in rows:
                assert (exits(left, sig) == 2) == (i == j)
                diff = x & ~y
                assert diff & active_mask == expected[a]
                if i == j:
                    assert diff & (1 << p[i]) and (diff >> 64).bit_count() == 2
                    hits += 1
                else:
                    assert diff >> 64 == 0
                total += 1
    print("matched pairs", total, "diagonal", hits, "crossed", total-hits,
          "extra gates", len(gates.gates) + len(upper.gates))


if __name__ == "__main__":
    for count in range(2, 5):
        abstract(count)
    local_guard()
    matched()
