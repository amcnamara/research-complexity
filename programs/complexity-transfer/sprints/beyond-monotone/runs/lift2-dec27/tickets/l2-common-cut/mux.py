"""Price (6) and replay every physical gate of a small shared circuit."""
from itertools import product


class Board:
    def __init__(self, p):
        self.p = p
        self.gates = []

    def op(self, kind, a, b=0):
        self.gates.append((kind, a, b))
        return self.p + 1 + len(self.gates)

    def reduce(self, kind, indices):
        it = iter(indices)
        out = next(it)
        for x in it:
            out = self.op(kind, out, x)
        return out

    def run(self, x, out):
        values = [0, 1, *x]
        word = []
        for kind, i, j in self.gates:
            a, b = values[i], values[j]
            if kind == "N":
                word.append(a)
                values.append(1-a)
            elif kind == "A":
                values.append(a & b)
            else:
                assert kind == "O"
                values.append(a | b)
        return word, values[out]


def build(m, D, k):
    P = 2*m+4
    q = (m//D).bit_length()
    K = max(q, k)
    dag = Board(P)
    op = dag.op
    extra = op("O", P, P+1)
    baseline = op("A", P-2, P-1)
    e, b = op("N", extra), op("N", baseline)
    inside, outside = op("A", e, baseline), op("O", extra, b)
    slots = [(2+2*i, 3+2*i) for i in range(m)]
    counts = [1]+[0]*m
    for j, pair in enumerate(slots, 1):
        hit = op("O", *pair)
        for t in range(j, 0, -1):
            counts[t] = op("O", counts[t], op("A", hit, counts[t-1]))
    flags = [1]
    # Outside use an arbitrary alternating continuation with k NOTs.
    signal = 2
    pairs = []
    for depth in range(K):
        if depth < q:
            tests = []
            for i, parent in enumerate(flags):
                threshold = D*((2*i+1) << (q-1-depth))
                tests.append(op("A", parent, counts[threshold] if threshold <= m else 0))
            prod = dag.reduce("O", tests)
        else:
            prod = 0
        bit = op("O", op("A", inside, prod), op("A", outside, signal if depth < k else 0))
        neg = op("N", bit)
        pairs.append((bit, neg))
        if depth < k:
            signal = op("A" if depth % 2 else "O", neg, 3+depth)
        if depth < q:
            flags = [op("A", x, y) for x in flags for y in (neg, bit)]
    f = dag.reduce("O", [op("A", *pair) for pair in slots])
    out = op("O", op("A", inside, f), op("A", outside, signal))
    for p, u in reversed(pairs):
        out = op("O", op("A", p, u), op("A", op("O", p, u), out))
    unary = sum(kind == "N" for kind, _, _ in dag.gates)
    assert unary == 2+K
    bound = k+(2+K)+P+2+3*K+3+4*K+m+m*(m+1)+4*((1 << q)-1)+(2*m-1)
    assert len(dag.gates) <= bound
    return dag, out, q, K, bound


if __name__ == "__main__":
    m = 4
    cases = 0
    sizes = []
    for D, k in product(range(1, 5), range(5)):
        dag, out, q, K, bound = build(m, D, k)
        sizes.append((len(dag.gates), bound))
        for x in product([0, 1], repeat=dag.p):
            word, answer = dag.run(x, out)
            inside = x[-4:] == (1, 1, 0, 0)
            expect = [x[-2] | x[-1], x[-4] & x[-3]]
            if inside:
                sums = [x[2*i]+x[2*i+1] for i in range(m)]
                rank = sum(j > 0 for j in sums)//D
                expect += [rank >> i & 1 for i in reversed(range(q))]+[0]*(K-q)
                assert answer == (2 in sums)
            else:
                s = x[0]
                for depth in range(k):
                    expect.append(s)
                    s = ((1-s) & x[depth+1]) if depth % 2 else ((1-s) | x[depth+1])
                expect += [0]*(K-k)
                assert answer == s
            assert word == expect
            cases += 1
    print("physical DAGs, words, maximum size and its bound", len(sizes), cases, max(sizes))
