"""Mixed gradient probes of the exact and separately pooled price charts."""
from itertools import combinations, product
from random import Random
from pairs import Graph, add, rank


class Slice:
    """One active matched pair per payload block. The tagged items are fixed."""
    def __init__(self, p, q, counts, pooled):
        self.cells = list(product(range(1, p+1), range(1, q+1)))
        self.s = [s for s, k in enumerate(counts) for _ in range(k)]
        modes = range(len(self.s))
        self.triples = [(a, i, j) for a in modes for i, j in self.cells]
        keys = [('c', s, i, j) for s in range(len(counts)) for i, j in self.cells]
        self.size = len(keys)
        keys += [('x', a, i) for a in modes for i in range(1, p+1)]
        keys += [('y', a, j) for a in modes for j in range(1, q+1)]
        keys += [('m', a) for a in modes]
        self.index = {k: i for i, k in enumerate(keys)}
        self.g = g = Graph(len(keys))
        x = dict(zip(keys, g.x))

        def maximum(v):
            it = iter(v)
            best = next(it)
            for term in it:
                best = g.larger(best, term)
            return best

        if pooled:
            options = [x['m', a] for a in modes]
            for s in range(len(counts)):
                family = [a for a in modes if self.s[a] == s]
                left = {i: maximum(add(x['m', a], x['x', a, i]) for a in family)
                        for i in range(1, p+1)}
                right = {j: maximum(x['y', a, j] for a in family)
                         for j in range(1, q+1)}
                options.extend(add(left[i], right[j], x['c', s, i, j])
                               for i, j in self.cells)
        else:
            options = []
            for a in modes:
                candidate = [add(x.get(('x', a, i), {}), x.get(('y', a, j), {}),
                                 x.get(('c', self.s[a], i, j), {}))
                             for i, j in product(range(p+1), range(q+1))]
                options.append(add(x['m', a], maximum(candidate)))
        g.finish(maximum([{}]+options))

    def execute(self, w):
        g = self.g
        row = g.forward(w)
        assert 0 not in row['s']
        bits = [int(x > 0) for x in row['s']]
        slopes = []
        for i, u in enumerate(g.u):
            grad = [u.get(k, 0) for k in range(self.size)]
            for j, a in g.c[i].items():
                if bits[j]:
                    grad = [v+a*x for v, x in zip(grad, slopes[j])]
            slopes.append(grad)
        adj = list(g.o)
        for i in reversed(range(g.n)):
            if bits[i]:
                for j, a in g.c[i].items():
                    adj[j] += a*adj[i]
        direct = [g.out.get(k, 0) for k in range(self.size)]
        final = [direct[k]+sum(bits[i]*g.o[i]*slopes[i][k] for i in range(g.n))
                 for k in range(self.size)]
        return row["answer"], bits, adj, slopes, final

    def check(self, w):
        baseline, bits, _, S, f0 = self.execute(w)
        assert baseline == 0 and not any(f0)
        modes = [set() for _ in S]
        responses = []
        for a, i, j in self.triples:
            probe = w.copy()
            for key in [('x', a, i), ('y', a, j)]:
                probe[self.index[key]] += 3000000
            value, u, adj, _, f1 = self.execute(probe)
            assert value > 0
            responses.append(value)
            z = [b*(v-t) for b, v, t in zip(adj, u, bits)]
            cell = self.index['c', self.s[a], i, j]
            assert f1 == [int(k == cell) for k in range(self.size)]
            assert f1 == [sum(x*y for x, y in zip(z, col)) for col in zip(*S)]
            for gate, x in enumerate(z):
                if x and any(S[gate]):
                    modes[gate].add(a)
        assert sum(map(len, modes)) >= len(self.triples)
        for limit in range(len(self.s)+1):
            # (11) with the span of the measured net contribution.
            part = []
            for a, i, j in self.triples:
                v = w.copy()
                v[self.index['x', a, i]] += 3000000
                v[self.index['y', a, j]] += 3000000
                _, u, adj, _, _ = self.execute(v)
                z = [x*(b-c) if len(m) > limit else 0
                     for x, b, c, m in zip(adj, u, bits, modes)]
                part.append([sum(x*y for x, y in zip(z, col)) for col in zip(*S)])
            dim = rank(part)
            lhs = 0
            for s in set(self.s):
                rem = [self.index['c', v, i, j] for v in set(self.s) if v != s
                       for i, j in self.cells]
                common = dim-rank([row[k] for k in rem] for row in part)
                lhs += self.s.count(s)*(len(self.cells)-common)
            assert lhs <= sum(len(m) for m in modes if len(m) <= limit)
        print("labels", self.g.n, "switch incidences", sum(map(len, modes)),
              "maximum modes", max(map(len, modes)), "mixed rank", self.size)
        return responses

    def separated(self):
        rows = []
        for a, i, j in self.triples:
            v = [0]*self.g.d
            for key in [('x', a, i), ('y', a, j), ('c', self.s[a], i, j)]:
                v[self.index[key]] = 1
            assert self.g.forward(v)['answer'] == 3
            rows.append(v)
        for x, y in combinations(rows, 2):
            left = [k for key, k in self.index.items() if key[0] == 'x']
            if all(x[i] == y[i] for i in left):
                left = [k for key, k in self.index.items() if key[0] == 'y']
            u, v = x.copy(), y.copy()
            for i in left:
                u[i], v[i] = v[i], u[i]
            assert self.g.forward(u)['answer'] <= 2
            assert self.g.forward(v)['answer'] <= 2
        print("separated rows", len(rows), "pairs", len(rows)*(len(rows)-1)//2)


if __name__ == "__main__":
    exact, pooled = [Slice(2, 3, [2, 4], k) for k in (False, True)]
    rng = Random(148)
    w = [dict(x=-1, y=-1, c=0, m=-3)[key[0]]*1000000 + rng.randrange(-10000, 10000)
         for key in exact.index]
    assert exact.check(w) == pooled.check(w)
    w[exact.index['x', 0, 1]] += 3000000
    w[exact.index['y', 1, 1]] += 3000000
    assert exact.g.forward(w)["answer"] == 0 < pooled.g.forward(w)["answer"]
    print("conflicting selectors, actual and pooled values", 0, pooled.g.forward(w)["answer"])
    exact.separated()
