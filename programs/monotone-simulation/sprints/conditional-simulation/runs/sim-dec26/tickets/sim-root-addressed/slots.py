"""Build and evaluate a binary positive DAG with a single child per level."""
from itertools import product


class Gates:
    def __init__(self, m, d, target):
        self.m, self.d, self.target = m, d, target
        self.gates = []
        self.offset = 2 + 2*m + d
        x = list(range(2, 2+m))
        u = list(range(2+m, self.offset))
        self.slots = []
        self.output = self.call(x, u, d)

    def gate(self, op, left, right):
        out = self.offset + len(self.gates)
        assert max(left, right) < out
        self.gates.append((op, left, right))
        return out

    def thresholds(self, bits, last):
        old = [1] + [0]*last
        for b in bits:
            old = [1] + [self.gate("or", old[i], self.gate("and", old[i-1], b))
                         for i in range(1, last+1)]
        return old

    def signed(self, x, neg):
        pairs = [self.gate("and", a, b) for a, b in zip(x[::2], x[1::2])]
        ans = self.thresholds(pairs, self.target)[-1]
        clash = 0
        for b, n in zip(x, neg):
            ans = self.gate("and", ans, self.gate("or", b, n))
            clash = self.gate("or", clash, self.gate("and", b, n))
        return self.gate("or", ans, clash)

    def call(self, x, u, r):
        m, k = self.m, self.target
        assert len(u) == m+r
        count = self.thresholds(x+u, max(m+r+1, m+r-1+2*k))
        if r:
            nxt = []
            for a, b in zip(x[::2], x[1::2]):
                full = self.gate("and", a, b)
                nxt.extend((full, full))
            addr = count[2*k+1:2*k+m+r]
            child = self.call(nxt, addr, r-1)
            neg = [child]*m
        else:
            neg = [self.thresholds(x[:i]+x[i+1:]+u, m)[m] for i in range(m)]
        ans = self.signed(x, neg)
        out = self.gate("or", count[m+r+1], self.gate("and", count[m], ans))
        self.slots.append((x, u, r, neg, out))
        return out

    def check(self, x, address):
        m, d, k = self.m, self.d, self.target
        values = [0, 1, *x, *(int(j < address) for j in range(m+d))]
        for op, a, b in self.gates:
            values.append(values[a] & values[b] if op == "and" else values[a] | values[b])
        clashes = reuses = 0
        for raw, unary, r, neg, out in reversed(self.slots):
            data = [values[i] for i in raw]
            offset = [values[i] for i in unary]
            assert offset == sorted(offset, reverse=True)
            h = sum(a*b for a, b in zip(data[::2], data[1::2])) >= k
            s = sum(offset) + sum(data)
            assert values[out] == ((s > m+r) or (s >= m and h))
            if m <= s <= m+r:
                if h:
                    assert all(a or values[n] for a, n in zip(data, neg))
                    clashes += any(a and values[n] for a, n in zip(data, neg))
                    reuses += r > 0 and data.count(0) > 1 and len(set(neg)) == 1
                else:
                    assert all(not (a and values[n]) for a, n in zip(data, neg))
        return clashes, reuses


def main():
    count = rows = slots = clashes = reuse = 0
    final = None
    for m in range(2, 9, 2):
        for k, d in product(range(1, m//2+1), range(5)):
            dag = Gates(m, d, k)
            assert len(dag.slots) == d+1
            count += 1
            final = (m, k, d, len(dag.gates))
            for x in product((0, 1), repeat=m):
                for address in range(m+d+1):
                    a, b = dag.check(x, address)
                    clashes += a
                    reuse += b
                    rows += 1
                    slots += d+1
    print("DAGs, inputs, slot checks, yes clashes, repeated replies",
          count, rows, slots, clashes, reuse)
    print("last example, m k d gates", *final)


if __name__ == "__main__":
    main()
