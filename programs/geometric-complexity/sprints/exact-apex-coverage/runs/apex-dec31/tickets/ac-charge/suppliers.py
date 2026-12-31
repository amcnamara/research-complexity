"""Apex-independent control only. Replay its physical edges and the slack bounds."""

from itertools import combinations, product
from random import Random

from transport import center, fields, tuples


class Physical:
    def __init__(self):
        self.gates = []
        self.maxima = set()

    def gate(self, op, i, j):
        index = len(self.gates)
        self.gates.append((op, i, j))
        if op == "max":
            self.maxima.add(index)
        return index

    def add(self, i, j):
        return self.gate("add", i, j)

    def join(self, i, j):
        return self.gate("max", i, j)

    def total(self, wires):
        acc = "zero"
        for w in wires:
            acc = self.add(acc, w)
        return acc

    def times(self, n, w):
        assert n >= 0
        out = "zero"
        while n:
            if n % 2:
                out = self.add(out, w)
            n //= 2
            if n:
                w = self.add(w, w)
        return out

    def evaluate(self, price):
        data = dict(price, zero=0)
        for ix, (op, i, j) in enumerate(self.gates):
            data[ix] = data[i]+data[j] if op == "add" else max(data[i], data[j])
        return data

    def ancestors(self, root, data=None):
        seen = set()
        stack = [root]
        while stack:
            g = stack.pop()
            if g in seen or not isinstance(g, int):
                continue
            seen.add(g)
            op, i, j = self.gates[g]
            if data is not None and op == "max" and data[i] != data[j]:
                stack.append(i if data[i] > data[j] else j)
            else:
                stack.extend([i, j])
        return seen

    def ordered(self, inputs):
        # Insertion comparisons as a finite network. Pairs represent differences.
        arr = [(w, "zero") for w in inputs]
        for n in range(1, len(arr)):
            for i in range(n, 0, -1):
                a, b = arr[i-1]
                c, d = arr[i]
                m = self.join(self.add(a, d), self.add(c, b))
                arr[i-1] = (m, self.add(b, d))
                arr[i] = (self.add(a, c), m)
        return arr

    def spread(self, arr):
        pos, neg = [], []
        for i, (a, b) in enumerate(arr):
            weight = len(arr)-1-2*i
            if weight < 0:
                a, b = b, a
            pos.append(self.times(abs(weight), a))
            neg.append(self.times(abs(weight), b))
        return self.total(pos), self.total(neg)

    def build(self, k):
        u = [self.join(frozenset([i]), "zero") for i in range(k)]
        singles = self.ordered(u)
        p, n = self.spread(singles)
        v, w = self.spread(self.ordered([self.times(c, x) for c in (5, 3) for x in u]))
        pairs = [frozenset(s) for s in combinations(range(k), 2)]
        qpos = self.total([v, self.times(4, n), self.times(2, self.total(pairs)),
                           self.times(12*(k-1)-2, self.total(u))])
        qneg = self.add(w, self.times(4, p))
        self.winning = self.maxima.copy()
        rows = []
        for e in pairs:
            i, j = sorted(e)
            a = self.times(4, self.add(u[i], u[j]))
            b = self.times(6, self.join(u[i], u[j]))
            rows.append(self.join(self.add(e, a), self.join(self.add(e, b), b)))
        self.pairwise = self.maxima - self.winning
        left = self.times(8*k, qpos)
        right = self.times(8*k, self.add(qneg, self.times(4, self.total(rows))))
        self.labels = [self.join(self.add(a, left), self.add(b, right)) for a, b in singles]
        for g in self.labels:
            assert not (self.ancestors(self.gates[g][1]) & self.pairwise)

    def gaps(self, data):
        return [data[self.gates[g][1]]-data[self.gates[g][2]] for g in self.labels]


def defect(y, i, j, f):
    u, v = max(0, y[i]), max(0, y[j])
    a = max(0, u+v-3*abs(u-v))
    b = max(0, u+v-4*abs(u-v))
    return abs(f+a)+a-b


def check(graph, price):
    k = len(graph.labels)
    y = [price[frozenset([i])] for i in range(k)]
    u = sorted((max(0, z) for z in y), reverse=True)
    E = sum(defect(y, i, j, price[frozenset([i, j])]) for i, j in combinations(range(k), 2))
    data = graph.evaluate(price)
    assert E >= 0 and graph.gaps(data) == [z-16*k*E for z in u]
    for z in set(u):
        if z <= 16*k*E:
            continue
        group = {i for i, a in enumerate(y) if 4*abs(max(a, 0)-z) < z}
        assert group and all(abs(y[i]-z) <= E for i in group)
        for s, val in price.items():
            if len(s) != 2:
                continue
            if len(s & group) == 2:
                assert val <= -2*z+9*E
            if len(s & group) == 1:
                assert abs(val) <= 2*E
        assert z-(2*k+10)*E >= z-16*k*E
    return data, E


def run():
    k = 5
    graph = Physical()
    graph.build(k)
    print("gates, maxima, input and sorting maxima, pair maxima, labels",
          len(graph.gates), len(graph.maxima), len(graph.winning),
          len(graph.pairwise), len(graph.labels))
    rng = Random(173)
    for _ in range(400):
        check(graph, {s: rng.randint(-30, 30) for s in fields(k)})
    for y in product(range(-2, 6), repeat=2):
        for f in range(-10, 6):
            assert defect(y, 0, 1, f) >= 0
    charged = set()
    visits = 0
    histories = 0
    stages = 0
    for groups in tuples(set(range(k))):
        prev = graph.evaluate({s: 0 for s in fields(k)})
        prev_strict = set()
        within = set()
        pos = 0
        histories += 1
        for j in range(len(groups)):
            stages += 1
            price = center(k, groups[:j+1])
            data, E = check(graph, price)
            assert E == 0 and graph.gaps(prev)[pos] == 0 and graph.gaps(data)[pos] == 1
            strict = {g for g in graph.maxima if data[graph.gates[g][1]] != data[graph.gates[g][2]]}
            # For these small fixtures the ratio 1/8 already separates all used signs.
            assert prev_strict <= strict
            reached = graph.ancestors(graph.labels[pos], data)
            new = reached & (strict-prev_strict)
            assert graph.labels[pos] in new and not (graph.pairwise & reached)
            assert not (new & within)
            within |= new
            charged |= new
            visits += len(new)
            pos += len(groups[j])
            prev, prev_strict = data, strict
        check(graph, {s: 10**6*v+rng.randint(-2, 2) for s, v in price.items()})
    print("histories, stages, summed visits, physical union", histories, stages, visits, len(charged))
    assert charged <= graph.winning | set(graph.labels)


if __name__ == "__main__":
    run()
