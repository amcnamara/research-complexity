"""Finite gate checks for splice.md. Python 3.12+, standard library only."""
from itertools import product
from math import comb


class Dag:
    """Free constants 0 and 1, then inputs. Every gate has smaller predecessors."""

    def __init__(self, n):
        self.inputs = list(range(2, n + 2))
        self.gates = []
        self.out = 0

    def gate(self, op, a, b=0):
        index = 2 + len(self.inputs) + len(self.gates)
        assert op in ("&", "|", "~") and 0 <= a < index and 0 <= b < index
        self.gates.append((op, a, b))
        return index

    def join(self, terms):
        y = 0
        for x in terms:
            y = self.gate("|", x, y)
        return y

    def maj(self, a, b, c):
        u, v = self.gate("&", a, b), self.gate("|", a, b)
        return self.gate("|", u, self.gate("&", v, c))

    @property
    def nots(self):
        return sum(op == "~" for op, _, _ in self.gates)

    def evaluate(self, data, full=1):
        """Each bit position runs one test. Only scalar calls return an integer rank."""
        assert len(data) == len(self.inputs)
        values = [0, full, *data]
        rank = 0
        for op, a, b in self.gates:
            if op == "~":
                assert full == 1
                rank = 2 * rank + values[a]
                values.append(1 - values[a])
            elif op == "&":
                values.append(values[a] & values[b])
            else:
                values.append(values[a] | values[b])
        return rank, values[self.out]


def splice(src, K):
    n, q = len(src.inputs), src.nots
    d = (K + (1 << q) - 2).bit_length()
    # The first n + 3*K - 1 pins stand for outputs of the common input circuits.
    g = Dag(n + 3*K - 1 + d + 1)
    raw = g.inputs[:n]
    U = [1, *g.inputs[n:n + K - 1]]
    P = g.inputs[n + K - 1:n + 2*K - 1]
    Q = g.inputs[n + 2*K - 1:n + 3*K - 1]
    W, e = g.inputs[-d-1:-1], g.inputs[-1]  # little endian
    L = [((K-1) + (1 << j) - 1) >> j for j in range(d + 1)]
    C = [U]
    for j in range(d):
        prev = C[-1] + [0]
        C.append([1] + [g.gate("|", prev[2*k], g.gate("&", W[j], prev[2*k-1]))
                        for k in range(1, L[j+1]+1)])

    # D holds layer j+1 at entry. Only call with p=1 or a known wire.
    D = [0] + [1] * (L[d]+1)

    def demand(j, p, k):
        connective = "|" if k % 2 else "&"
        bump = g.gate(connective, W[j], p)
        return g.gate("|", D[k//2], g.gate("&", bump, D[k//2+1]))

    for j in reversed(range(q, d)):
        D = [demand(j, 0, k) for k in range(L[j]+2)]
    copied = [0, 1, *raw]
    pairs = []
    for op, a, b in src.gates:
        if op != "~":
            copied.append(g.gate(op, copied[a], copied[b]))
            continue
        j = q - 1 - len(pairs)
        z = g.join(g.gate("&", c, demand(j, 1, k)) for k, c in enumerate(C[j]))
        p = copied[a]
        pairs.append((p, z))
        copied.append(z)
        D = [demand(j, p, k) for k in range(L[j]+2)]

    # merge.py reads these existing wires before attaching the branch outputs.
    g.boundary = len(g.gates)
    g.upper = D[1:K]
    guard = [g.gate("&", u, D[i+1]) for i, u in enumerate(U)]
    ge = g.join(guard)
    gt = g.join(g.gate("&", u, D[i]) for i, u in enumerate(U))

    def answer(A):
        return g.join(g.gate("&", a, b) for a, b in zip(guard, A, strict=True))

    final = g.maj(answer(P), answer(Q), copied[src.out])
    y = g.gate("|", gt, g.gate("&", ge, g.gate("|", e, final)))
    for p, z in reversed(pairs):
        y = g.maj(p, z, y)
    g.out = y
    assert not g.nots
    exact = (len(src.gates) - q + 2 * sum(L[1:]) + 3 * sum(a+2 for a in L[:-1])
             + 5 * sum(a+1 for a in L[:q]) + 4*q + 8*K + 7)
    assert len(g.gates) == exact <= len(src.gates) + 40*(K+d)
    return g, d


def readout(g, d):
    c = Dag(len(g.inputs) - d - 1)

    def ask(W, e):
        wires = [0, 1, *c.inputs, *W, e]
        assert len(wires) == 2 + len(g.inputs)
        for op, a, b in g.gates:
            wires.append(c.gate(op, wires[a], wires[b]))
        return wires[g.out]

    known = []
    for j in reversed(range(d)):
        bit = ask([1]*j + [0] + known, 1)
        known.insert(0, c.gate("~", bit))
    c.out = ask(known, 0)
    assert c.nots == d and len(c.gates) == (d+1)*len(g.gates) + d
    return c


def free(q):
    # Each pair (rank, answer) occurs. The q negations supply the transcript.
    g = Dag(q+1)
    for a in g.inputs[:-1]:
        g.gate("~", a)
    g.out = g.inputs[-1]
    return g


def cascade(q):
    # Repeated fan-out, dependent NOTs and gaps in the attained ranks.
    g = Dag(4)
    a, b, c, x = g.inputs
    for _ in range(q):
        z = g.gate("~", g.gate("&", a, b))
        a, b, c, x = b, g.gate("|", c, z), x, g.gate("&", z, a)
    g.out = g.maj(a, b, x)
    return g


def vectors(K, r):
    if K <= 3:  # independent bad answers even for the first and last branch
        for choices in product(range(2), repeat=2*K):
            yield choices[:K], choices[K:]
    else:
        for a, b in product(range(2), repeat=2):
            yield ([a if i == r else 1-a for i in range(K)],
                   [b if i == r else 1-b for i in range(K)])


def check(src, K):
    g, d = splice(src, K)
    c = readout(g, d)
    # Lane u has 2*W + e = u. A correct score s accepts exactly u >= m-1-s.
    m = 2 << d
    full = (1 << m) - 1
    cols = [sum(((u >> j) & 1) << u for u in range(m)) for j in range(d+1)]
    addresses = cols[1:] + [cols[0]]
    rows = 0
    for x in product(range(2), repeat=len(src.inputs)):
        h, f = src.evaluate(x)
        for r in range(K):
            U = [int(i <= r) for i in range(1, K)]
            for P, Q in vectors(K, r):
                inputs = [*x, *U, *P, *Q]
                want = int(f + P[r] + Q[r] >= 2)
                score = 2*(r+h) + want
                expect = full ^ ((1 << (m-1-score)) - 1)
                assert g.evaluate([v*full for v in inputs] + addresses, full) == (0, expect)
                assert c.evaluate(inputs) == (r+h, want)
                rows += 1
    return rows, rows*m, (K, src.nots, d, len(src.gates), len(g.gates), len(c.gates))


def chains(q):
    # Split each old chain into an extended one and the remaining upper copies.
    out = [[0]]
    for j in range(q):
        new = []
        for chain in out:
            new.append(chain + [chain[-1] + (1 << j)])
            if len(chain) > 1:
                new.append([x + (1 << j) for x in chain[:-1]])
        out = new
    return out


def hidden(q):
    R = 1 << q
    cover = chains(q)
    assert len(cover) == comb(q, q//2)
    assert sorted(z for chain in cover for z in chain) == list(range(R))
    for chain in cover:
        assert all(x & y == x for x, y in zip(chain, chain[1:]))
    # Complemented address z, even selector e. Test the entire scalar relation.
    for r in range(R):
        enabled = [max(z for z in chain if z <= r) for chain in cover if chain[0] <= r]
        for h, f, e in product(range(R), range(2), range(2)):
            y = any(2*h+f >= 2*(R-1-z)+1-e for z in enabled)
            assert y == (2*(r+h)+f >= 2*(R-1)+1-e)
    return 4*R*R


if __name__ == "__main__":
    sizes = []
    decoded = positive = 0
    for build in (free, cascade):
        for q, K in product(range(5), (1, 2, 3, 4, 5, 9)):
            count, cuts, sizes_i = check(build(q), K)
            decoded += count
            positive += cuts
            sizes.append(sizes_i)
    print("DAGs, decoded rows, addressed rows", len(sizes), decoded, positive)
    print("cascade K q d S positive signed", *sizes[-1])
    print("hidden probes", sum(hidden(q) for q in range(9)))
    print("carry", [format(z, "02b") for z in (1, 2)])
