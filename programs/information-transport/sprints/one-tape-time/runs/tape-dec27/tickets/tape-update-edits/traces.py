"""Reconstruct the first-change code on unit-step traces, without a clock."""
from collections import Counter
from functools import cache
from itertools import product
from random import Random


class Prepared:
    def __init__(self, seed, long=False):
        rng = Random(seed)
        self.long = long
        self.Q = 4
        self.radius = 8 * (41 if long else 2)
        self.sites = range(-self.radius, self.radius + 1)
        self.initial = {i: rng.randrange(2) for i in self.sites}
        self.fixed = {i: (int(i % 41 == 0) if long else rng.randrange(2))
                      for i in self.sites}
        self.table = {}
        for state, symbol, flag, old in product(range(self.Q), range(2),
                                                range(2), range(2)):
            advance = state == self.Q-1 or rng.randrange(3) == 0
            self.table[state, symbol, flag, old] = (
                0 if advance else state+1, rng.choice((-1, 0, 1)), int(advance),
                old ^ (rng.randrange(4) == 0))
        self.edges = {x: set() for x in self.sites}
        for x, q, bit in product(self.sites, range(self.Q), range(2)):
            y = self.jump(x, q, bit)
            if y is not None:
                self.edges[x].add(y)
        assert max(map(len, self.edges.values())) <= 2 * self.Q
        destinations = {i: set() for i in self.sites}
        for x in self.sites:
            for y in self.edges[x]:
                for cut in range(min(x, y), max(x, y)):
                    destinations[cut].add(y)
        assert max(map(len, destinations.values())) <= 2 * (2*self.Q+1)

    def step(self, x, state, bit, old):
        # The static wall at either end blocks outward movement.
        flag = self.fixed[x]
        if not self.long:
            new, delta, advance, written = self.table[state, bit, flag, old]
        elif state == 0:
            new, delta, advance, written = 1 + bit, 2*bit - 1, 0, old
        elif flag:
            new, delta, advance, written = 0, 0, 1, old ^ bit
        else:
            new, delta, advance, written = state, (1 if state == 2 else -1), 0, old
        pos = x + delta if x + delta in self.sites else x
        return pos, new, advance, written

    def jump(self, x, state, bit):
        seen = set()
        while (x, state) not in seen:
            seen.add((x, state))
            y, state, advance, new = self.step(x, state, bit, self.initial[x])
            if new != self.initial[x]:
                return x
            if advance:
                return y
            x = y
        return None

    @cache
    def ball(self, x, r):
        seen = {x}
        for _ in range(r):
            seen = seen.union(*(self.edges[p] for p in seen))
        return tuple(sorted(seen))

    def run(self, bits):
        tape = self.initial.copy()
        trace, edits = [], set()
        x = i = q = 0
        while i < len(bits):
            y, q, advance, new = self.step(x, q, bits[i], tape[x])
            trace.append((x, i, new != tape[x]))
            if new != tape[x]:
                edits.add(x)
            tape[x] = new
            x, i = y, i + advance
        trace.append((x, i, False))
        return trace, edits, (q, x, tape)

    def encode(self, trace, final, stats):
        q, head, tape = final
        known = {0}
        events = []
        previous = -1
        used = 0
        for j, (x, i, changed) in enumerate(trace):
            if x in known or (not changed and j+1 < len(trace)):
                continue
            # Find the last departure from any older mark.
            start = j
            while start and trace[start-1][0] not in known:
                start -= 1
            assert start > previous and start > 0
            previous = j
            origin = trace[start-1][0]
            assert origin in known
            from_left = origin < x
            if from_left:
                assert origin == max(z for z in known if z < x)
            else:
                assert origin == min(z for z in known if z > x)
            entry = origin + (1 if from_left else -1)
            assert entry == trace[start][0]
            d = i - trace[start][1]
            used += d
            reach = self.ball(entry, d+1)
            rank = reach.index(x)
            fields = (from_left, d, rank, tape[x], x == head)
            events.append((x, fields))
            known.add(x)
            stats['approaches'] += 1
            stats['zero advance'] += d == 0
            stats['virtual'] += j+1 == len(trace)
            stats['far'] += abs(x - entry) >= 40
        assert used <= trace[-1][1]

        def tree(items):
            if not items:
                return None
            x, fields = items[0]
            return (fields, tree([p for p in items if p[0] < x]),
                    tree([p for p in items if p[0] > x]))

        return (q, head == 0, tape[0], tree([p for p in events if p[0] < 0]),
                tree([p for p in events if p[0] > 0]))

    def decode(self, code):
        q, here, old, left, right = code
        tape = self.initial.copy()
        tape[0] = old
        heads = [0] if here else []

        def walk(node, lo, hi):
            if node is None:
                return
            (from_left, d, rank, value, is_head), lower, upper = node
            entry = lo+1 if from_left else hi-1
            x = self.ball(entry, d+1)[rank]
            assert (lo is None or lo < x) and (hi is None or x < hi)
            tape[x] = value
            if is_head:
                heads.append(x)
            walk(lower, lo, x)
            walk(upper, x, hi)

        walk(left, None, 0)
        walk(right, 0, None)
        assert len(heads) == 1
        return q, heads[0], tape

    @cache
    def augmented(self, x, r):
        seen = {x}
        for _ in range(r):
            nxt = set(seen)
            for p in seen:
                nxt.update(self.edges[p])
                nxt.update(z for z in (p-1, p+1) if z in self.sites)
            seen = nxt
        return tuple(sorted(seen))

    def pruned(self, trace, final, edits, stats):
        q, head, tape = final
        retained = {x for x in edits if tape[x] != self.initial[x]}
        terminals = retained | {head, 0}
        children = {0: []}
        last_visit = 0
        travel = [0]
        for a, b in zip(trace, trace[1:]):
            travel.append(travel[-1] + (a[0] != b[0]))
        total = 0
        for j, (x, cursor, change) in enumerate(trace):
            if x not in children and (change or j == len(trace)-1):
                ancestor = trace[last_visit][0]
                d = cursor - trace[last_visit+1][1]
                cost = min(d+2, travel[j]-travel[last_visit])
                assert x in self.augmented(ancestor, cost)
                children[ancestor].append((x, cost))
                children[x] = []
                total += cost
            if x in children:
                last_visit = j
        assert total <= min(travel[-1], trace[-1][1] + 2*(len(edits)+1))

        def contract(x, cost):
            forest = []
            for z, w in children[x]:
                kept = contract(z, w)
                if kept is not None:
                    forest.append(kept)
            if x not in terminals:
                if not forest:
                    stats['removed leaves'] += 1
                    return None
                if len(forest) == 1:
                    stats['suppressed unary'] += 1
                    y, length, kids = forest[0]
                    return (y, cost + length, kids)
                stats['kept branching'] += 1
            return x, cost, sorted(forest)

        count = 0
        paid = 0

        def encode_child(parent, node):
            nonlocal count, paid
            x, length, kids = node
            rank = self.augmented(parent, length).index(x)
            count += 1
            paid += length
            return (length, rank, tape[x], x == head,
                    tuple(encode_child(x, kid) for kid in kids))

        description = encode_child(0, contract(0, 0))
        assert count <= 2*len(retained)+3
        assert paid <= total
        return q, description

    def decode_pruned(self, record):
        q, root = record
        tape = self.initial.copy()
        heads = []

        def visit(parent, code):
            length, rank, value, here, kids = code
            x = self.augmented(parent, length)[rank]
            tape[x] = value
            if here:
                heads.append(x)
            for kid in kids:
                visit(x, kid)

        visit(0, root)
        assert len(heads) == 1
        return q, heads[0], tape


def main():
    stats = Counter()
    for seed in range(65):
        test = Prepared(seed, long=seed == 64)
        for bits in product((0, 1), repeat=8):
            trace, edits, final = test.run(bits)
            code = test.encode(trace, final, stats)
            assert test.decode(code) == final
            packed = test.pruned(trace, final, edits, stats)
            assert test.decode_pruned(packed) == final
            stats['runs'] += 1
            stats['restored sites'] += sum(final[2][x] == test.initial[x] for x in edits)
            stats['both sides'] += any(x < 0 for x in edits) and any(x > 0 for x in edits)
            stats['change on advance'] += sum(
                c and i < trace[j+1][1] for j, (_, i, c) in enumerate(trace[:-1]))
            stats['change on stall'] += sum(
                c and i == trace[j+1][1] for j, (_, i, c) in enumerate(trace[:-1]))
        test.ball.cache_clear()
        test.augmented.cache_clear()
    print(dict(stats))
    assert all(stats.values())


if __name__ == '__main__':
    main()
