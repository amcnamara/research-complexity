"""Synthetic core checks. Nodes are raw old words or signed bank records.
The Core object receives only public fields and the intermediate test.
"""

from itertools import product
from random import Random

from panels import common, prepare
from windows import D, LEFT, MIX, RARE, RIGHT, S, legal
from layers import sign


POS = range(3)
ROWS = {tuple(a in d for a in POS): e for e, d in enumerate(D)}


class Core:
    def __init__(self, message, intermediate):
        self.p = message
        self.ask = intermediate

    def query(self, prefix, spec):
        word = list(prefix)
        for k in range(len(prefix), self.p.n):
            if k in self.p.sat:
                word.append(spec(k))
            else:
                word.append(self.p.fixed.get(k))   # visible or root hole
        return self.ask(tuple(word))

    def pad(self, k, d, trial=None):
        b = self.p.b[k]
        if d[k] != b or trial is None:
            return common(b, d[k])
        return common(b, self.p.sat[k][trial])

    def old(self, v, d):
        j = len(v) - 1
        if j in self.p.sat:
            return v[:-1] + (self.pad(j, d),)
        return v[:-1]

    def verify(self, v, t, d):
        # Python t is a count. New labels occupy k >= t.
        i, c = len(v)-1, v[-1]
        if i in self.p.sat and c not in D[self.p.b[i]] and d[i] == self.p.b[i]:
            return False
        for new, parity, index in product((True, False), range(2), range(2)):
            def spec(k):
                assert k > i
                if new and k < t:
                    return self.pad(k, d, c)
                if (k >= t) == new and self.p.parity[k] == parity:
                    return sorted(D[d[k]])[index]
                return self.pad(k, d, self.p.trigger[k])
            if not self.query(v if new else self.old(v, d), spec):
                return False
        if i in self.p.sat and c in D[self.p.b[i]]:
            return all(self.query(v[:-1]+(a,), lambda k: self.pad(k, d, a))
                       for a in POS if a != d[i])
        return True

    def next_row(self, v, d):
        return ROWS[tuple(self.query(v+(a,), lambda k: self.pad(k, d, a)) for a in POS)]

    def restore(self, v, d):
        i, c = len(v)-1, v[-1]
        if i not in self.p.sat:
            return d
        b = self.p.b[i]
        if c in D[b]:
            return {**d, i: self.next_row(v[:-1], d)}
        for a in POS:
            if a != b and not self.query(v[:-1]+(a,), lambda k: self.pad(k, d)):
                return {**d, i: a}
        raise AssertionError

    def update(self, v, t, d, forward):
        j = t-1 if forward else t
        if j not in self.p.sat:
            return d
        def test(a):
            def spec(k):
                if k < j:
                    return self.pad(k, d, v[-1] if forward else None)
                if k == j:
                    return a
                return self.pad(k, d, a)
            return self.query(v if forward else self.old(v, d), spec)
        return {**d, j: ROWS[tuple(test(a) for a in POS)]}

    def partner(self, node):
        v, t, d, side = node   # old 0, entrance 1, exit -1
        n = self.p.n
        if side == 0:
            if v == self.p.w:
                return None
            return v, n, self.restore(v, {}), -1
        if v == self.p.w[:len(v)] or not self.verify(v, t, d):
            return v, t, d, -side
        if side == -1:
            if t > len(v):
                return v, t-1, self.update(v, t, d, True), 1
            if t == n:
                return v, 0, {}, 0
            g = {k: e for k, e in d.items() if k >= t}
            a = min(D[self.next_row(v, g)])
            return v+(a,), n, g, 1
        if t < n:
            return v, t+1, self.update(v, t, d, False), -1
        allowed = D[self.next_row(v[:-1], d)]
        if v[-1] == min(allowed):
            return v[:-1], len(v)-1, self.restore(v[:-1], d), -1
        for a, b in zip(sorted(allowed)[1:], sorted(allowed - set(POS))):
            if v[-1] in (a, b):
                return v[:-1] + (a ^ b ^ v[-1],), t, d, 1
        raise AssertionError


def polarity(node):
    return sign(node[0]) * (node[3] or 1)


def truth(inst, p, v, t):
    labels = {}
    for j in p.sat:
        if j < len(v)-1:
            continue
        k, table = inst[j]
        bound = len(v) - (j < t)
        labels[j] = table[v[k]] if k < bound else p.b[j]
    return labels


def audit(inst, samples=0, seed=91):
    p = prepare(inst)
    rng = Random(seed)
    n = len(inst)
    count = [0, 0, 0, 0]
    def ask(z):
        count[3] += 1
        return p.word(p.complete(z))
    core = Core(p, ask)

    def test(node):
        v, t, d, side = node
        if side:
            ok = legal(inst, v, len(v)) and truth(inst, p, v, t) == d
            assert core.verify(v, t, d) == ok, (v, t, d, side)
            count[0] += ok
            count[1] += not ok
        count[3] = 0
        other = core.partner(node)
        assert count[3] <= 32
        if other is None:
            assert side == 0 and v == p.w and p.word(v)
            count[2] += 1
        else:
            assert polarity(node) == -polarity(other)
            assert node == core.partner(other), (node, other)
            if not other[3]:
                assert p.word(other[0])

    if not samples:
        for i in range(1, n+1):
            fields = [k for k in p.sat if k >= i-1]
            for v in product(S, repeat=i):
                if i == n and p.word(v):
                    test((v, 0, {}, 0))
                for t in range(i, n+1):
                    for g in product(POS, repeat=len(fields)):
                        for side in (-1, 1):
                            test((v, t, dict(zip(fields, g)), side))
        assert count[2] == 1
    else:
        from windows import row
        for _ in range(samples):
            w = []
            for pair in inst:
                w.append(rng.choice(sorted(row(pair, w))))
            test((tuple(w), 0, {}, 0))
            i = rng.randint(1, n)
            t = rng.randint(i, n)
            v = tuple(w[:i])
            g = truth(inst, p, v, t)
            for side in (-1, 1):
                test((v, t, g, side))
                if g:
                    j = rng.choice(list(g))
                    test((v, t, {**g, j: (g[j]+1) % 3}, side))
    return len(p.sat), len(p.visible), count[:3]


def mixed(n, seed):
    rng = Random(seed)
    inst = [(None, 1), (0, RIGHT)]
    for j in range(2, n):
        p = prepare(inst)
        k = rng.randrange(1, j) if j % 3 == 0 else j-1
        b = p.b[k]
        if j % 7 == 0 or b == 3:
            inst.append((k, MIX))
        elif j % 13 == 0:
            inst.append((k, (3, 0, 1, 2, 3)))
        else:
            normal = rng.randrange(3)
            states = [e for e in range(3) if e != normal]
            rng.shuffle(states)
            if j % 11 == 0:
                states[1] = 3
            if j % 17 == 0:
                states[1] = normal
            table = tuple(normal if a in D[b] else states.pop() for a in S)
            inst.append((k, table))
    return inst


BASIC = [(None, 1), (0, RIGHT), (1, RARE), (2, RARE), (1, RARE)]
STAR = [(None, 3), (0, (0, 1, 2, 3, 1)), (1, RARE), (2, LEFT)]
if __name__ == "__main__":
    for inst in [BASIC, STAR, [(None, 2)], [(None, 0), (0, MIX), (1, RIGHT)]]:
        print("exhaustive", audit(inst))
    for seed in (3, 7, 12, 90):
        print("mixed", seed, audit(mixed(55, seed), 120, seed))
