"""Check an explicit Resolution transcript through guard, split, and both share trees."""
from itertools import product

from guard import cube, signs
from regular import Regular, orient, split_test


class Proof:
    """Clauses are sets of falsifying literals. Every step is checked when added."""
    def __init__(self, initial):
        self.known = {frozenset(q) for q in initial}
        self.width = max(map(len, self.known))
        self.steps = []

    def record(self, p, q, pivot, result):
        assert p in self.known and q in self.known and result == cube(*result)
        self.steps.append((p, q, pivot, result))
        self.width = max(self.width, len(result))
        self.known.add(result)
        return result

    def weaken(self, p, out):
        p, out = frozenset(p), frozenset(out)
        assert p <= out
        return self.record(p, p, None, out)

    def resolve(self, p, q):
        p, q = frozenset(p), frozenset(q)
        x, = p.intersection(-j for j in q)
        return self.record(p, q, x, (p-{x}) | (q-{-x}))

    def cases(self, target, free, choose):
        target = frozenset(target)
        if not free:
            return self.weaken(choose(target), target)
        assert free[0] not in target and -free[0] not in target
        return self.resolve(*(self.cases(target | {x}, free[1:], choose) for x in signs(free[0])))


def guard_trace(g, groups, triples):
    proof = Proof(triples)
    s = g.sources
    for k, (group, _) in groups.items():
        q = group[0]
        for r in group[1:]:
            q = proof.resolve(q, r)
        assert frozenset(q) == s[k]
    a, b, h = g.a, g.b, g.h
    for aa, bb in ((a, -b), (-a, b), (a, b)):
        ctx = {aa, bb}
        tail = ctx | ({-h} if aa == a and bb == b else set())
        for i, (u, v) in enumerate(g.D):
            z = g.gs[i]
            if bb == -b:
                r = s['main', i]
                for x in g.raw[i]:
                    r = proof.resolve(r, s['test', i, x])
            for e in signs(1):
                want = tail | {e*u, e*v}
                sel = s['select', i, e]
                if bb == -b:
                    proof.weaken(proof.resolve(r, sel), want)
                elif aa == -a:
                    def pick(w):
                        f = 1 if z in w else -1
                        return s['same', i, e, f] if f*h in w else s['spoke', i, f]
                    proof.cases(want, [z, h], pick)
                else:
                    proof.weaken(proof.resolve(sel, s['spoke', i, 1]), want)
        for e in signs(1):
            r = tail | {e*g.ys[0], -e*g.ys[1]}
            for u, v in g.D[1:]:
                r = proof.resolve(r, tail | {e*u, e*v})
            assert r == tail | {e*g.ys[0]}
        assert proof.resolve(tail | {g.ys[0]}, tail | {-g.ys[0]}) == tail
        if -h in tail:
            for i, r in enumerate(g.raw):
                forced = proof.resolve(tail, s['spoke', i, -1])
                assert proof.resolve(forced, s['main', i]) == ctx | set(r)
            proof.cases(ctx, [1, 2, 3], lambda w: w)
    assert proof.cases((), [a, b], lambda w: w) == frozenset()
    return proof


def lifted_trace(f, old):
    proof = Proof(f.final.values())
    res = proof.resolve
    for k, p, a in reversed(f.replaced):
        # Use the actual child triples, even when a child was itself replaced.
        c = f.patch[(a-f.pre-1)//2]
        x, y, _, b = c
        z, = set(p)-{x, y}
        left = res((z, -a, -b), (y, -a, b))
        right = res((x, a, -b), (x, a, b))
        assert res(left, right) == frozenset(p)
    for u, v in f.edge:
        a, b, c, d, e, g, h = [f.clauses['edge', u, v, j] for j in range(7)]
        unit = res(res(res(res(d, e), c), b), res(g, h))
        assert res(a, unit) == {u, -v}
    for tri in f.tri:
        for k in range(3):
            x, y, z = tri[k:]+tri[:k]
            assert res((x, -y), (y, -z)) == {x, -z}
    for path in f.paths.values():
        x = path[0]
        for p, q in zip(path[1:], path[2:]):
            if frozenset((x, -q)) not in proof.known:
                res((x, -p), (p, -q))
                res((q, -p), (p, -x))

    def lifted(q):
        for w in product((True, False), repeat=len(q)):
            yield frozenset(orient(f.root[abs(x), j], bit)
                            for x, b in zip(q, w) for j, bit in enumerate((b, b ^ (x > 0))))

    def project(q, w):
        return frozenset(orient(f.root[abs(x), j], f.root[abs(x), j] in w)
                         for x in q for j in (0, 1))

    for i, raw in enumerate(f.raw):
        for out in lifted(raw):
            p = f.clauses['raw', i]
            for x in raw:
                y = abs(x)
                q = f.clauses['decoder', i, x, f.root[y, 0] in out]
                for k in (0, 1):
                    r, leaf = f.root[y, k], f.paths[i, y, k][-1]
                    pos = r in out
                    q = res(q, (orient(r, pos), orient(leaf, not pos)))
                p = res(p, q)
            assert p == out
    for p, q, pivot, t in old.steps:
        for out in lifted(t):
            if pivot is None:
                proof.weaken(project(p, out), out)
            else:
                a, b = f.root[abs(pivot), 0], f.root[abs(pivot), 1]

                def choose(w):
                    first = ((a in w) ^ (b in w)) == (pivot > 0)
                    return project(p if first else q, w)

                assert proof.cases(out, [a, b], choose) == out
    assert not proof.steps[-1][-1]
    return proof


if __name__ == '__main__':
    g, groups, triples = split_test()
    old = guard_trace(g, groups, triples)
    print('guard with splits, inferences and width', len(old.steps), old.width)
    f = Regular(triples)
    out = lifted_trace(f, old)
    print('full regular input, variables and clauses', f.last, len(f.final))
    print('inferences and width through empty clause', len(out.steps), out.width)
