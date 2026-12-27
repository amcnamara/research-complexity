"""Exact feature reconstruction using doubled integer weights.

The coefficients() routine sees only a column and two parameters.
For small controls offer all cut representatives. Try balanced cuts first
so they can split many isolated pairs. No optimization is performed.
"""
from collections import Counter, defaultdict
from itertools import combinations


def edge(u, v):
    return min(u, v), max(u, v)


def pairs(vertices):
    if not vertices:
        yield frozenset()
    else:
        a = vertices[0]
        for i, b in enumerate(vertices[1:], 1):
            for rest in pairs(vertices[1:i] + vertices[i+1:]):
                yield rest | {edge(a, b)}


class Space:
    def __init__(self, n):
        self.n = n
        self.V = tuple(range(n))
        self.E = frozenset(combinations(self.V, 2))
        self.star = [{e for e in self.E if v in e} for v in self.V]
        self.rows = list(pairs(self.V))
        self.cuts = []
        for size in sorted(range(n), key=lambda i: abs(2*i-n)):
            for subset in combinations(self.V[1:], size):
                U = frozenset(subset)
                self.cuts.append((U, self.cut(U)))

    def cut(self, U):
        return frozenset((a, b) for a, b in self.E if (a in U) != (b in U))

    def components(self, y):
        unseen = set(self.V)
        while unseen:
            seen = {unseen.pop()}
            todo = list(seen)
            while todo:
                v = todo.pop()
                for a, b in self.star[v] & y:
                    w = a+b-v
                    if w in unseen:
                        unseen.remove(w)
                        seen.add(w)
                        todo.append(w)
            yield seen

    def coefficients(self, y, l, t, scale):
        # price l / scale, shift t / scale. Return a block of the
        # common feature matrix, indexed by the cut and row count.
        D = self.E - y
        base = Counter()
        weights = defaultdict(Counter)

        def put(target, edges, amount):
            assert amount >= 0
            for e in edges:
                target[e] += amount

        def constant(target, amount):
            put(target, self.star[0], amount)

        def complements(target, edges, amount):
            for e in edges:
                put(target, self.star[e[0]] - {e}, amount)

        for star in self.star:
            if not (star & y):
                constant(base, 2*(scale-t))
                put(base, D - star, 2*scale)
                complements(base, y, 2*l)
                return base, None, None, weights, "isolate"

        b = len(y) - self.n//2
        assert b >= 1
        if l*b >= t:
            constant(base, 2*(l*b-t))
            put(base, D, 2*(scale+l))
            return base, None, None, weights, "paid"

        P = {e for e in y if all(len(self.star[v] & y) == 1 for v in e)}
        H = y - P
        W = {v for e in H for v in e}
        assert len(W) <= 6*b and len(H) <= 4*b
        U, C = next((U, C) for U, C in self.cuts if len(W & U) % 2 and not C & H)
        q = len(P & C)
        constant(base, 2*(scale-t+l*(b+1)))
        w = 2*(scale+l)
        for j in range(self.n//2+1):
            if j > q:
                constant(weights[j], w*(j-q-1))
                complements(weights[j], P & C, w)
                put(weights[j], D - C, w)
            elif j < q:
                constant(weights[j], w*(q-j-1))
                put(weights[j], C - P, w)
                complements(weights[j], P - C, w)
                for v in W:
                    put(weights[j], self.star[v] - H, w//2)
        return base, C, q, weights, "cut"

    def test(self, columns, prices):
        count = Counter()
        for y in columns:
            for l, t, scale in prices:
                assert 0 <= l <= scale and 0 < t <= scale
                base, C, q, blocks, kind = self.coefficients(y, l, t, scale)
                for x in self.rows:
                    result = sum(base[e] for e in x)
                    if C is not None:
                        c = len(C & x)
                        assert (c-q) % 2
                        count["up" if c > q else "down"] += 1
                        result += sum(blocks[c][e] for e in x)
                    count[kind] += 1
                    exact = 2*(scale*len(x-y) + l*len(y-x) - t)
                    assert result == exact >= 0
        print(f"K{self.n}: {dict(count)}")
        return count


def rejects(space):
    for i in range(len(space.E)+1):
        for sub in combinations(space.E, i):
            y = frozenset(sub)
            if any(len(c) % 2 for c in space.components(y)):
                yield y


def moving(space):
    # All labeled partitions into triples and arbitrary outside pairs,
    # taking two triangles or two paths. Each pair of triples occurs once.
    for six in combinations(space.V, 6):
        outside = tuple(v for v in space.V if v not in six)
        for rest in pairs(outside):
            for tail in combinations(six[1:], 2):
                a = (six[0],) + tail
                b = tuple(v for v in six if v not in a)
                for size in (2, 3):
                    yield rest | set(list(combinations(a, 2))[:size]) | set(list(combinations(b, 2))[:size])


if __name__ == "__main__":
    six = Space(6)
    counts = six.test(rejects(six), [(0, 1, 1), (1, 1, 1), (1, 3, 3),
                                     (1, 8, 8), (1, 1, 8), (1, 3, 8)])
    assert counts["isolate"] and counts["cut"] and counts["paid"]
    eight = Space(8)
    counts = eight.test(moving(eight), [(1, 8, 8), (1, 2, 2)])
    assert counts["up"] and counts["down"]
    ten = Space(10)
    counts = ten.test(moving(ten), [(1, 8, 8)])
    assert counts["up"] and counts["down"]
