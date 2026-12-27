"""Literal port-pairing checks for the bounded elimination lemma.

A directed step is represented by its actual departure port, uniquely
numbered for this tester. Only local port names occur in the proof.
"""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from patches import assemble


class Model:
    def __init__(self, sizes, paired):
        self.g = [[] for _ in sizes]
        self.src = []
        self.rev = {}
        for v, d in enumerate(sizes):
            assert 0 <= d <= 3
            for _ in range(d):
                self.g[v].append(len(self.src))
                self.src.append(v)
        for a, b in paired:
            assert a != b and a not in self.rev and b not in self.rev
            self.rev[a], self.rev[b] = b, a
        assert set(self.rev) == set(range(len(self.src)))
        self.edge = [min(d, self.rev[d]) for d in range(len(self.src))]

    def inverse(self, word):
        return tuple(self.rev[d] for d in reversed(word))

    def reduce(self, word, cyclic=False):
        stack = []
        for d in word:
            if stack and stack[-1] == self.rev[d]:
                stack.pop()
            else:
                stack.append(d)
        if cyclic:
            while stack and stack[0] == self.rev[stack[-1]]:
                stack = stack[1:-1]
        return tuple(stack)

    def tags(self):
        def walk(v, w):
            if w and v == self.src[w[0]] and self.rev[w[-1]] != w[0]:
                yield w
            if len(w) < 5:
                for d in self.g[v]:
                    if not w or d != self.rev[w[-1]]:
                        yield from walk(self.src[self.rev[d]], w+(d,))
        return {w for v in range(len(self.g)) for w in walk(v, ())}

    def orientations(self, w):
        return {p[j:]+p[:j] for p in (w, self.inverse(w)) for j in range(len(w))}

    def index(self, tags):
        lookup = defaultdict(set)
        for w in tags:
            if len(w) >= 3:
                for u in self.orientations(w):
                    lookup[u[:3]].add((w, u[3:]))
        return lookup

    def augment(self, selected):
        tags = set(selected)
        for i, j in ((5, 5), (5, 4), (4, 4), (5, 3), (4, 3)):
            for items in self.index(tags).values():
                for (a, u), (b, v) in product(items, repeat=2):
                    if (len(a), len(b)) == (i, j):
                        red = self.reduce(u+self.inverse(v), True)
                        tags.update(self.orientations(red))
        return tags

    def family(self, tags, rng):
        out = {w for w in tags if len(w) <= 2}
        adj = {w: set() for w in tags-out}
        suppressed = set()
        for items in self.index(tags).values():
            for (a, _), (b, _) in product(items, repeat=2):
                if len(a) > len(b):
                    suppressed.add(a)
                if len(a) == len(b):
                    adj[a].add(b)
        todo = set(adj)
        sizes = []
        while todo:
            comp = {min(todo)}
            stack = list(comp)
            while stack:
                for u in adj[stack.pop()]-comp:
                    comp.add(u)
                    stack.append(u)
            todo -= comp
            assert len({self.src[d] for w in comp for d in w}) <= 10
            if not comp & suppressed:
                sizes.append(len(comp))
                out.add(rng.choice(sorted(comp)))
        assert all(len({w for w, _ in items}) <= 1 for items in self.index(out).values())
        return out, sizes

    def check(self, omega, selected, rng, limit=3):
        tags = self.augment(selected)
        assert tags <= omega
        active, sizes = self.family(tags, rng)
        pivots = {}
        rounds = []
        for _ in range(limit):
            count = Counter(self.edge[d] for w in active for d in w)
            removed = set()
            for w in sorted(active):
                ok = [j for j, d in enumerate(w) if count[self.edge[d]] == 1]
                if ok:
                    j = rng.choice(ok)
                    a = w[j]
                    other = w[j+1:]+w[:j]
                    pivots[a] = self.inverse(other)
                    pivots[self.rev[a]] = other
                    removed.add(w)
            if not removed:
                break
            rounds.append(len(removed))
            active -= removed
        internal = {self.edge[d] for w in active for d in w}
        block = {}
        for v in range(len(self.g)):
            if v in block:
                continue
            block[v] = v
            queue = [v]
            for x in queue:
                for d in self.g[x]:
                    if self.edge[d] in internal:
                        y = self.src[self.rev[d]]
                        if y not in block:
                            block[y] = v
                            queue.append(y)
            assert len(queue) <= 3*2**16-2
        steps = {d: (() if self.edge[d] in internal else (d,))
                 for d in self.rev if d not in pivots}
        for d in reversed(pivots):
            steps[d] = tuple(e for a in pivots[d] for e in steps[a])
        for d in steps:
            assert steps[d] == self.inverse(steps[self.rev[d]])
            x = block[self.src[d]]
            for e in steps[d]:
                assert x == block[self.src[e]]
                x = block[self.src[self.rev[e]]]
            assert x == block[self.src[self.rev[d]]]
        for w in tags:
            assert not self.reduce(e for d in w for e in steps[d])
        return len(tags)-len(selected), max(sizes, default=0), len(rounds)


def cycle(m):
    return Model([2]*m, [(2*i+1, (2*i+2) % (2*m)) for i in range(m)])


def ring(m, rng):
    g = cycle(m)
    tags = sorted(g.tags())
    omega = set(tags)
    weights = []
    for mask in range(1 << len(tags)):
        chosen = {w for i, w in enumerate(tags) if mask >> i & 1}
        g.check(omega, chosen, rng)
        # Arbitrary total extension. At full selection enforce simplicity,
        # then count the roots of flagged pentagons.
        if any(len(w) <= 2 for w in chosen):
            weights.append(Counter())
        else:
            b = len({g.src[w[0]] for w in chosen if len(w) == 5})
            weights.append(Counter({b: 1}))
    for i in range(len(tags)):
        for mask in range(len(weights)):
            if mask >> i & 1:
                weights[mask].subtract(weights[mask ^ (1 << i)])
    total = Counter()
    for part in weights:
        total.update(part)
    assert total == (Counter() if m <= 2 else Counter({5 if m == 5 else 0: 1}))
    return len(weights)


def from_adj(g):
    ports = {(x, y): i for i, (x, y) in enumerate(
        (x, y) for x in range(len(g)) for y in sorted(g[x]))}
    return Model([len(g[x]) for x in range(len(g))],
                 [(i, ports[y, x]) for (x, y), i in ports.items() if x < y])


def run():
    rng = Random(12192)
    print("all subsets on rings of orders 1-5", [ring(i, rng) for i in range(1, 6)])
    examples = []
    for n in (2, 4, 6, 8, 12, 18):
        for _ in range(12):
            ports = list(range(3*n))
            rng.shuffle(ports)
            examples.append(Model([3]*n, zip(ports[::2], ports[1::2])))
    # Three paired triple-pentagon examples and two pentagons
    # differing in exactly one vertex.
    for t in (2, 8, 16):
        net = [(u, v) for u in range(2*t) for v in range(2*t, 4*t)
               if (v-u) % (2*t) in (0, 1, 2)]
        examples.append(from_adj(assemble(net, [0]*len(net))[0]))
    diamond = [set() for _ in range(6)]
    for x, y in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (3, 5), (5, 0)]:
        diamond[x].add(y)
        diamond[y].add(x)
    examples.append(from_adj(diamond))
    cases = []
    cube = from_adj([{x ^ d for d in (1, 2, 4)} for x in range(8)])
    omega = cube.tags()
    uncapped = {w for w in omega if any(cube.src[d] < 4 for d in w)}
    second = cube.check(omega, uncapped, rng)
    assert second[-1] == 2
    cases.append(second)
    for g in examples:
        omega = g.tags()
        for density in (1, 2, 4):
            selected = {w for w in sorted(omega) if rng.randrange(density) == 0}
            cases.append(g.check(omega, selected, rng))
    high = tuple(map(max, zip(*cases)))
    assert all(high) and high[-1] >= 2
    print(len(cases), "other selections, max added tags, component and rounds", high)


if __name__ == "__main__":
    run()
