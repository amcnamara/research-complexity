"""Replay local switches and assembled hyperplanes for sparse.md."""

from random import Random

rng = Random(29512)


class Tree:
    """Preorder numbering, with consecutive leaves numbered separately."""

    def __init__(self, n, block):
        self.parent = []
        self.kids = {}
        self.leaves = []
        self.below = {}
        self.blocks = []
        self.top = set()

        def add(start, size, parent, upper):
            i = len(self.parent)
            self.parent.append(parent)
            self.below[i] = range(start, start + size)
            if upper:
                self.top.add(i)
                if size < block * 2:
                    self.blocks.append(i)
                    upper = False
            if size == 1:
                self.leaves.append(i)
            else:
                a = size // 2
                self.kids[i] = (add(start, a, i, upper),
                                add(start + a, size - a, i, upper))
            return i

        add(0, n, None, True)

    def path(self, leaf, root):
        i = self.leaves[leaf]
        path = set()
        while i != root:
            path.add(i)
            i = self.parent[i]
        path.add(root)
        return path


def connected(active, supports):
    """A zero U column meeting the support twice imposes equality."""
    adj = {i: set() for i in active}
    zeros = 0
    for col in supports:
        meet = [i for i in col if i in active]
        if len(meet) % 2 == 0:
            zeros += 1
            if meet:
                a, b = meet
                adj[a].add(b)
                adj[b].add(a)
    seen = set()
    stack = [next(iter(active))]
    while stack:
        i = stack.pop()
        if i not in seen:
            stack.extend(adj[i])
            seen.add(i)
    assert seen == active
    return zeros


def lower(x, y, u, z, missing, mark):
    """Prepare outgoing components before assigning incoming requests."""
    rows = y.below[u]
    o = {(i, w) for i in rows for w in x.kids if x.below[w][0] in x.below[z]
         and (w == z or w not in x.top) and (i, w) != missing}
    forbidden = set()
    special = None
    if mark:
        side, a, w = mark
        if side == 'o' and w in x.kids:
            o.remove((a, w))
            special = a
        else:
            forbidden.add(x.below[w][0] if side == 'o' else a)
    hub = next(i for i in rows if (i, z) != missing and i != special)
    slots = {}
    for i in rows:
        if i == hub:
            continue
        for j in x.below[z]:
            w = x.parent[x.leaves[j]]
            if (i, w) not in o:
                continue
            while (i, x.parent[w]) in o:
                w = x.parent[w]
            slots.setdefault((i, w), []).append(j)
    components = {a for a in o if a[0] != hub and (a[0], x.parent[a[1]]) not in o}
    assert set(slots) == components
    first = {a: c[0] for a, c in slots.items() if a[0] == special}
    forbidden.update(first.values())
    assert len(forbidden) <= 4

    def build(requests):
        assert not (requests & forbidden)
        links = dict(first)
        for a, c in slots.items():
            if a not in links:
                links[a] = next(j for j in c if j not in forbidden | requests | set(links.values()))
        out = set(o)
        inc = set()
        for (i, _), j in links.items():
            out.update([(hub, x.leaves[j]), (i, x.leaves[j])])
            inc.update((j, w) for w in y.path(hub, u) ^ y.path(i, u))
        for j in requests:
            out.add((hub, x.leaves[j]))
            inc.update((j, w) for w in y.path(hub, u))
        if mark and mark[0] == 'i':
            _, j, w = mark
            i = y.below[w][0]
            out.add((i, x.leaves[j]))
            inc.update((j, a) for a in y.path(i, w) if a != w)
        return out, inc

    return forbidden, build


def columns(x, y, rows, cols, top_x, top_y):
    for i in rows:
        for w, par in enumerate(x.parent):
            if w == top_x or not (x.below[w][0] in cols) or (top_x and w in x.top):
                continue
            yield [('o', i, w), ('o', i, par)]
    for j in cols:
        for w in range(len(y.parent)):
            if not (y.below[w][0] in rows) or (top_y and w in y.top and w != top_y):
                continue
            if w in y.kids:
                yield [('i', j, w)] + [('i', j, a) for a in y.kids[w]]
            else:
                yield [('i', j, w), ('o', y.below[w][0], x.leaves[j])]


def cell(r, b, all_marks):
    x, y = Tree(b, b), Tree(r, r)
    marks = [('o', i, w) for i in range(r) for w in range(1, 2*b-1)]
    marks += [('i', j, w) for j in range(b) for w in range(1, 2*r-1)]
    if not all_marks:
        marks = rng.sample(marks, 8)
    cols = list(columns(x, y, range(r), range(b), 0, 0))
    for mark in marks:
        missing = (rng.randrange(r), 0) if rng.randrange(2) else None
        forbidden, build = lower(x, y, 0, 0, missing, mark)
        req = set(rng.sample(sorted(set(range(b))-forbidden), 4))
        out, inc = build(req)
        active = {('o', *p) for p in out} | {('i', *p) for p in inc}
        assert mark not in active
        for a in [active, active | {mark}]:
            assert sum(('o', i, w) in a for i in range(r) for w in x.leaves) <= 50
            assert sum(t[0] == 'i' for t in a) <= 1000
            connected(a, cols)
    return len(marks)


def transition(parent, left, right):
    return (max(len(left), len(right)) <= 4 and len(left & right) == 1
            and parent <= left ^ right)


def upper_switches():
    """Local patterns modulo permuting colors. Check the worst cap of four."""
    cases = 0
    for size in range(5):
        for overlap in range(size+1):
            start = list(range(size))
            forbidden = set(start[:overlap]) | set(range(5, 5+4-overlap))
            branch = set(start[:size//2]) | {10}
            assert transition(set(start), branch, set(start[size//2:]) | {10})
            marked = (branch-forbidden)
            while len(marked) > 2:
                marked.remove(min(marked))
            marked.add(11)
            sibling = (branch-marked) | {11}
            assert transition(branch, marked, sibling) and not marked & forbidden
            if overlap <= 1:  # j in the starting label, or outside it
                j = 0 if overlap else 5
                branch = set(start[-((size+1)//2):]) - {j} | {10}
                assert transition(set(start), branch, (set(start)-branch) | {10})
                marked = set(sorted(branch)[:1]) | {11}
                sibling = (branch-marked) | {11}
                left = {12, j}
                right = {12} | marked
                assert j not in marked
                for a in [marked, marked | {j}]:
                    assert transition(branch, a, sibling)
                    assert transition(a, left, right)
            cases += 1
    return cases


def assemble(m, r, b):
    x, y = Tree(m, b), Tree(m, r)
    active = set()
    for u in y.blocks:
        rows = y.below[u]
        holes = {}
        if 0 not in rows:
            holes[0] = rng.choice(rows)
        for w in sorted(x.top - set(x.blocks)):
            holes[rng.choice(x.kids[w])] = rng.choice(rows)
        for i in rows:
            active.update(('o', i, w) for w in x.top if holes.get(w) != i)
    for z in x.blocks:
        palette = set(x.below[z])
        states = {0: set(rng.sample(sorted(palette), 4))}
        for w in sorted(y.top - set(y.blocks)):
            a, bnode = y.kids[w]
            p = sorted(states[w])
            rng.shuffle(p)
            c = rng.choice(sorted(palette-set(p)))
            states[a], states[bnode] = set(p[::2]) | {c}, set(p[1::2]) | {c}
            assert transition(states[w], states[a], states[bnode])
        active.update(('i', j, w) for w, state in states.items() for j in state)
        for u in y.blocks:
            missing = next(((i, z) for i in y.below[u] if ('o', i, z) not in active), None)
            _, build = lower(x, y, u, z, missing, None)
            out, inc = build(states[u])
            active.update(('o', *p) for p in out)
            active.update(('i', *p) for p in inc)
    assert ('o', 0, 0) in active
    M = 2*m*(2*m-1)
    cols = list(columns(x, y, range(m), range(m), 0, 0))
    cols.extend([('o', i, 0)] for i in range(m))
    assert len(cols) == M
    zero_cols = M - len(active) + connected(active, cols)
    assert zero_cols >= M + m//2
    # Verify deficiency directly on actual columns by integer row operations.
    order = {col[0]: i for i, col in enumerate(cols)}
    assert len(order) == M
    pivots = {}
    for col in cols:
        i = order[col[0]]
        if col[0] not in active:
            pivots[i] = 1 << i
    for col in cols:
        if sum(key in active for key in col) % 2:
            continue
        vec = sum(1 << order[key] for key in col)
        while vec:
            i = vec.bit_length()-1
            if i not in pivots:
                pivots[i] = vec
                break
            vec ^= pivots[i]
    assert len(pivots) == M - 1
    return (m, M, zero_cols)


if __name__ == "__main__":
    print("upper cases:", upper_switches())
    print("toggles:", [cell(*args) for args in [(8, 32, True), (9, 33, True),
                                                 (8, 1024, False), (15, 2047, False)]])
    print("assembled (scaled blocks):", [assemble(m, 8, 32) for m in [64, 68, 96]])
