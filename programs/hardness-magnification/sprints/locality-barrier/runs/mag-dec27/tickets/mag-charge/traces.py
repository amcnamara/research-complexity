"""Replay unions of physical requests, including multiple fan-outs and pinned contexts."""
from collections import Counter
from itertools import combinations, product


class Circuit:
    def __init__(self, n):
        self.n = n
        self.gates = {}

    def gate(self, kind, *wires):
        i = self.n + len(self.gates)
        assert all(0 <= j < i for j in wires)
        self.gates[i] = (kind, wires)
        return i

    def xor(self, x, y):
        a = self.gate("or", x, y)
        b = self.gate("and", x, y)
        return self.gate("and", a, self.gate("not", b))

    def trace(self, row):
        assert len(row) == self.n
        value = list(row)
        for kind, wires in self.gates.values():
            bits = [value[i] for i in wires]
            out = {"and": min(bits), "or": max(bits), "not": 1 - bits[0]}
            value.append(out[kind])
        root = len(value) - 1
        assert value[root] == 1
        live, requests = {root}, {}
        for i in reversed(self.gates):
            if i not in live:
                continue
            kind, wires = self.gates[i]
            if (kind, value[i]) in {("and", 0), ("or", 1)}:
                wires = [next(j for j in wires if value[j] == value[i])]
            live.update(wires)
            requests[i] = {(j, value[j]) for j in wires}
        return {(i, value[i]) for i in live}, requests

    def ledger(self, rows):
        demanded = set()
        requests = {i: set() for i in self.gates}
        for row in rows:
            states, reads = self.trace(row)
            demanded |= states
            for i in reads:
                requests[i] |= reads[i]
        a = {i: len(requests[i]) for i in self.gates}
        d = Counter(i for i, _ in demanded)
        raw = sum(d[i] for i in range(self.n))
        repeats = sum(a.values()) - len(set.union(*requests.values()))
        assert raw + sum(d[i] for i in a) + repeats == 1 + sum(a.values())
        return raw, {i: max(0, a[i] - d[i]) for i in a}


def check_split():
    c = Circuit(3)
    u = c.gate("and", 0, 1)
    c.xor(u, 2)
    anchors = [(1, 1, 0), (0, 1, 1), (1, 0, 1)]
    for pair in combinations(anchors, 2):
        assert max(c.ledger(pair)[1].values()) <= 1
    raw, use = c.ledger(anchors)
    assert raw == 6 and use[u] == 2
    print("three anchors: raw states =", raw, "single AND load =", use[u])


def check_parity(m, balanced):
    c = Circuit(m)

    def parity(xs):
        if len(xs) == 1:
            return xs[0]
        k = len(xs) // 2 if balanced else len(xs) - 1
        return c.xor(parity(xs[:k]), parity(xs[k:]))

    parity(list(range(m)))
    assert len(c.gates) == 4 * (m - 1)
    for x in product((0, 1), repeat=m):
        if sum(x) % 2:
            assert c.ledger([x])[0] == m
    load = Counter()
    for j in range(m):
        # Pin j to 1. The two constant settings of the other m-1 bits are accepted.
        low = tuple(int(i == j) for i in range(m))
        raw, use = c.ledger([low, (1,) * m])
        assert raw == 2 * m - 1 and max(use.values()) == 1
        load.update(use)
    full, _ = c.ledger([tuple(int(i == j) for i in range(m)) for j in range(m)]
                       + [(1,) * m])
    assert full == 2 * m
    assert sum(load.values()) >= m * (2 * m - 2) > len(c.gates)
    print("balanced" if balanced else "chain", m, "gates", len(c.gates),
          "uncorrected", m * (2 * m - 2), "max load", max(load.values()))


if __name__ == "__main__":
    check_split()
    for width in (3, 5, 7, 9):
        for shape in (False, True):
            check_parity(width, shape)
