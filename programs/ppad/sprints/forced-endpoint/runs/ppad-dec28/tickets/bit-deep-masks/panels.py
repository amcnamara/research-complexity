"""Finite checks of the four phases. Only 'word' reads the hidden test instances
after preparation. Full compiled traces are outside these checks.
"""

from collections import Counter
from itertools import permutations, product
from random import Random

from windows import D, S, legal, row


def common(e, f):
    return min(D[e] & D[f])


def bit(mask, digit):
    return (mask >> digit) & 1


def prepare(inst):
    n = len(inst)
    panels = [[[] for _ in range(80)] for _ in range(4)]
    b, visible, fixed, sat, depth, marked, w, root, trigger = [], {}, {}, {}, [], {}, [], {}, {}
    for j, pair in enumerate(inst):
        p, t = pair
        depth.append(0 if p is None else depth[p] + 1)
        w.append(min(row(pair, w)))

        def inputs(field):
            if p is None:
                return (t,)
            return tuple(t[a] for a in field[p])

        send = depth[j] % 4
        incoming = [inputs(q) for q in panels[send]]
        assert all(len(q) == 1 for q in incoming)
        e = Counter(x[0] for x in incoming).most_common(1)[0][0]
        b.append(e)
        assigned = iter(permutations(sorted(D[e]), 2))
        for q, (state,) in zip(panels[send], incoming):
            single = min(D[state]),
            q.append(next(assigned, single) if state == e else single)
        assert next(assigned, None) is None

        if p is None:
            root[j] = t
            assert b[j] == t
        elif len({t[a] for a in D[b[p]]}) > 1:
            visible[j] = t
        else:
            assert {t[a] for a in D[b[p]]} == {b[j]}
            safe = set((0, 1, 2)) - set(t)
            if safe:
                fixed[j] = min(safe)
                assert fixed[j] in D[b[j]]
            else:
                assert set(t) == {0, 1, 2} and b[p] != 3
                sat[j] = t
                trigger[j] = b[p]

        receive = (send-1) % 4
        for k, q in enumerate(panels[receive]):
            incoming = inputs(q)
            normal = min(frozenset.intersection(*(D[a] for a in incoming)))
            if j in visible and j not in marked and len(incoming) == 2:
                distinguishing = D[incoming[1]] - D[incoming[0]]
                if distinguishing:
                    q.append((normal, min(distinguishing)))
                    marked[j] = (receive, k)
                    continue
            q.append((normal,))
        assert (j in marked) == (j in visible)
        for q in panels[(send-2) % 4]:
            q.append((min(frozenset.intersection(*(D[a] for a in inputs(q)))),))
        for q in panels[(send-3) % 4]:
            state, = inputs(q)
            q.append((common(e, state),))

    def word(v):
        assert len(v) == n and all(x in S for x in v)
        return legal(inst, v, n)

    return Public(n, b, visible, fixed, sat, [d % 2 for d in depth], marked,
                  tuple(w), root, trigger, panels, word)


class Public:
    def __init__(self, n, b, visible, fixed, sat, parity, marked, w, root, trigger, panels, word):
        self.n, self.b, self.visible, self.fixed = n, b, visible, fixed
        self.sat, self.parity, self.marked = sat, parity, marked
        self.w, self.root, self.trigger, self.panels, self.word = w, root, trigger, panels, word
        self.calls = 0

    def visible_test(self, v, masks):
        # It is sufficient to run the nonempty groups.
        groups = {(self.marked[j], f) for j, f in masks.items()}
        for (p, k), f in sorted(groups):
            q = []
            for j, options in enumerate(self.panels[p][k]):
                if len(options) == 1:
                    q.append(options[0])
                elif self.marked.get(j) == (p, k):
                    q.append(options[masks.get(j) == f])
                else:
                    q.append(options[bit(f, v[j])])
            self.calls += 1
            if not self.word(q):
                return False
        return True

    def check_part(self, query, part):
        masks = {}
        for j, x in enumerate(part):
            if query[j] is not None:
                if query[j] != x:
                    return False
            elif j in self.root:
                if x != common(self.b[j], self.root[j]):
                    return False
            else:
                masks[j] = sum(1 << a for a in S if common(self.b[j], self.visible[j][a]) == x)
        return self.visible_test(part + (0,) * (self.n - len(part)), masks)

    def next_digit(self, query, part):
        j = len(part)
        if query[j] is not None:
            return query[j]
        if j in self.root:
            return common(self.b[j], self.root[j])
        for e in range(4):
            f = sum(1 << a for a in S if self.visible[j][a] == e)
            if self.visible_test(part + (0,) * (self.n - j), {j: f}):
                return common(self.b[j], e)
        raise AssertionError

    def complete(self, query):
        part = ()
        for _ in query:
            part += (self.next_digit(query, part),)
        return part


def check(inst, count, rng):
    p = prepare(inst)
    for _ in range(count):
        v = tuple(rng.choice(S) for _ in inst)
        masks = {j: rng.randrange(32) for j in p.visible if rng.randrange(4)}
        expected = all(bit(f, v[inst[j][0]]) for j, f in masks.items())
        assert expected == p.visible_test(v, masks)
        positive = {j: f | (1 << v[inst[j][0]]) for j, f in masks.items()}
        assert p.visible_test(v, positive)
        q = tuple(None if (j in p.root or j in p.visible) and rng.randrange(2)
                  else x for j, x in enumerate(v))
        y = p.complete(q)
        for j in range(p.n):
            if q[j] is None:
                assert y[j] == min(row(inst[j], y) & D[p.b[j]])
        assert p.check_part(q, y)
        j = rng.randrange(p.n)
        wrong = y[:j] + ((y[j]+1) % 5,)
        assert not p.check_part(q, wrong)
    return len(p.visible), len(p.sat), len(p.fixed), p.calls


if __name__ == "__main__":
    rng = Random(2901)
    inst = [(None, 3)] + [(0, rule) for rule in product(range(4), repeat=5)]
    print("all tables", check(inst, 2, rng))
    totals = []
    for _ in range(40):
        inst = [(None, rng.randrange(4))]
        for j in range(1, 40):
            parent = j - 1 if rng.randrange(2) else rng.randrange(j)
            inst.append((parent, tuple(rng.randrange(4) for _ in S)))
        totals.append(check(inst, 12, rng))
    print("private", tuple(map(sum, zip(*totals))))
