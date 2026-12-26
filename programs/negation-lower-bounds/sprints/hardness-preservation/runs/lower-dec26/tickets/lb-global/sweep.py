"""Replay the addressed comparison and inverse on binary DAGs. Python 3.12."""
from itertools import combinations_with_replacement, product


class DAG:
    """Free wires 0, 1, then inputs. Charge each call to gate once."""

    def __init__(self, n):
        self.n = n
        self.inputs = list(range(2, n + 2))
        self.gates = []
        self.out = 0

    def gate(self, op, a, b=0):
        k = self.n + 2 + len(self.gates)
        assert 0 <= a < k and 0 <= b < k
        self.gates.append((op, a, b))
        return k

    def count(self, op):
        return sum(token == op for token, _, _ in self.gates)

    def run(self, x):
        assert len(x) == self.n
        vals = [0, 1, *x]
        rank = 0
        for op, i, j in self.gates:
            if op == "~":
                rank = 2 * rank + vals[i]
                bit = 1 - vals[i]
            elif op == "&":
                bit = vals[i] & vals[j]
            else:
                assert op == "|"
                bit = vals[i] | vals[j]
            vals.append(bit)
        return rank, vals[self.out]

    def copy(self, src, wires):
        assert len(wires) == src.n
        vals = [0, 1, *wires]
        for op, i, j in src.gates:
            vals.append(self.gate(op, vals[i], vals[j]))
        return vals[src.out]


def address(src):
    q = src.count("~")
    c = DAG(src.n + q + 1)
    z = c.inputs[src.n:-1]
    p = []
    wires = [0, 1, *c.inputs[:src.n]]
    for op, i, j in src.gates:
        if op == "~":
            out = z[len(p)]
            p.append(wires[i])
        else:
            out = c.gate(op, wires[i], wires[j])
        wires.append(out)
    y = c.gate("|", wires[src.out], c.inputs[-1])
    for u, v in reversed(list(zip(p, z, strict=True))):
        either, both = c.gate("|", u, v), c.gate("&", u, v)
        y = c.gate("|", both, c.gate("&", either, y))
    c.out = y
    assert not c.count("~") and len(c.gates) == len(src.gates) + 3*q + 1
    return c


def decode(c, n):
    d = DAG(n)
    q = c.n - n - 1
    known = []
    for k in range(q):
        bit = d.copy(c, d.inputs + known + [0] + [1]*(q-k))
        known.append(d.gate("~", bit))
    d.out = d.copy(c, d.inputs + known + [0])
    assert d.count("~") == q and len(d.gates) == (q+1)*len(c.gates) + q
    return d


def verify(src):
    n, q = src.n, src.count("~")
    c = address(src)
    d = decode(c, n)
    for x in product(range(2), repeat=n):
        r, f = src.run(x)
        assert d.run(x) == (r, f)
        for u in product(range(2), repeat=q+1):
            k = 0
            for v in u:
                k = 2*k + (1-v)
            assert c.run(x+u) == (0, int(2*r + f >= k))
    return 1 << c.n


def examples(c, remaining):
    if not remaining:
        yield c
        return
    k = c.n + 2 + len(c.gates)
    for a in range(k):
        c.out = c.gate("~", a)
        yield from examples(c, remaining-1)
        c.gates.pop()
    for op in "&|":
        for a, b in combinations_with_replacement(range(k), 2):
            c.out = c.gate(op, a, b)
            yield from examples(c, remaining-1)
            c.gates.pop()


def main():
    cases = probes = 0
    for c in examples(DAG(2), 3):
        cases += 1
        probes += verify(c)
    # Two live consumers plus a later negation of a dependent signal.
    c = DAG(3)
    a, b, u = c.inputs
    g = c.gate("~", c.gate("&", a, b))
    l = c.gate("&", g, a)
    r = c.gate("|", g, u)
    w = c.gate("~", c.gate("&", r, b))
    c.out = c.gate("|", l, c.gate("&", w, u))
    print("three-gate DAGs", cases, "cut probes", probes)
    print("shared case", verify(c), "cut probes, sizes", len(c.gates),
          len(address(c).gates), len(decode(address(c), c.n).gates))


if __name__ == "__main__":
    main()
