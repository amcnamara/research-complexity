"""Finite path audits for projection.md. No truth-table synthesis.

A node is an entry with a separate enable operand, or a later binary
gate with up to two internal parents. Omitted ports come from controls.
Numbers are a topological order before cutting into the entries.
"""
from collections import Counter
from itertools import combinations
from random import Random


def ancestors(parents, block=None):
    reach = {-1: set()}
    for i, ps in enumerate(parents):
        reach[i] = set() if i == block else {i}.union(*(reach[p] for p in ps))
    return reach


def marks(parents, live, hidden):
    left = set(hidden)
    marked = set()
    while left:
        group = {left.pop()}
        while True:
            nxt = {u for u in left if any(u in parents[v] or v in parents[u]
                                           for v in group)}
            if not nxt:
                break
            group.update(nxt)
            left -= nxt
        sources = sorted(live & {p for i in group for p in parents[i]})
        assert len(sources[:-1]) <= len(group)
        marked.update(sources[:-1])
    return marked


def audit(parents, operand, protect=True):
    count = Counter()
    out = len(parents)-1
    entries = set(operand)
    for i, ps in enumerate(parents):
        assert len(ps) <= 2 and all(0 <= p < i for p in ps)
        if i in entries:
            assert not ps and -1 <= operand[i] < i
    reach = ancestors(parents)
    if not entries <= reach[out]:
        return count
    used = {i for i in range(out+1) if reach[i] & entries}
    live = used & reach[out]
    hidden = used - live
    if any(not any(i in reach[h] for h in operand.values()) for i in hidden):
        return count
    count["graphs"] += 1
    marked = marks(parents, live, hidden) if protect else set()
    count["with_marks"] += int(bool(marked))
    children = {i: {v for v in live if i in parents[v]} for i in live}
    stops = {i for i in live if len(children[i]) != 1} | marked
    path = {}
    for i in sorted(entries):
        trail = [i]
        while trail[-1] not in stops:
            trail.append(next(iter(children[trail[-1]])))
        path[i] = trail
    roots = {t[-1] for t in path.values()}
    excess = sum(len(ch)-1 for ch in children.values() if ch)
    assert len(roots) <= 1 + excess + len(hidden)
    assert len(entries) + len(live) + excess <= 2*len(live) + 1
    for a, b in combinations(sorted(entries), 2):
        if path[a][-1] != path[b][-1]:
            continue
        c = min(set(path[a]) & set(path[b]))
        bypass = ancestors(parents, c)
        assert not {a, b} & bypass[out]
        count["pairs"] += 1
        # At most one leg can feed a third operand while avoiding c.
        # Check by deleting c and recomputing reachability independently.
        for k in entries - reach[c]:
            count["outside"] += 1
            hits = {a, b} & bypass[operand[k]]
            if len(hits) == 2:
                count["two_legs"] += 1
                assert not protect
            if k not in reach[operand[a]] | reach[operand[b]]:
                count["no_return"] += 1
        # Group outside representatives by later root, or by which
        # higher merge they first join on this very path.
        groups = {}
        tail = {x for x in path[a] if x >= c}
        for k, trail in path.items():
            if trail[-1] > path[a][-1]:
                groups.setdefault(("root", trail[-1]), k)
            elif trail[-1] == path[a][-1] and min(tail & set(trail)) > c:
                groups.setdefault(("sibling", min(tail & set(trail))), k)
        reps = set(groups.values())
        assert not reps & reach[c]
        for i in (a, b):
            targets = reach[operand[i]] & reps
            if protect:
                assert len(targets) <= 1
            count["returns"] += len(targets)
        if len(reps) > 2:
            count["more_than_two"] += 1
            if protect:
                assert reps - reach[operand[a]] - reach[operand[b]]
    if protect and not count["no_return"]:
        assert len(entries) <= len(roots) + 11
    return count


def adverse():
    # Entries x, y, k. Vertices 2 and 3 relay the two inputs.
    # 4,5,6 select one relay. Hidden 7 is their conjunction.
    # With the sign at the enable of k inverted, either projection works.
    parents = [(), (), (0,), (1,), (2,), (3,), (4, 5), (2, 3), (), (6, 8)]
    operands = {0: -1, 1: -1, 8: 7}
    for x, y, k, t in ((i & 1, i >> 1 & 1, i >> 2 & 1, i >> 3)
                        for i in range(16)):
        c = (x & t) | (y & (1-t))
        entry = k & (1-(x & y))
        assert (c & (1-entry)) == ((x if t else y) & ((1-k) | (y if t else x)))
    unmarked = audit(parents, operands, False)
    marked = audit(parents, operands)
    assert unmarked["two_legs"] == 1 and marked["two_legs"] == 0
    assert marked["with_marks"] == 1
    print("Two-leg bypass without and with mark", unmarked["two_legs"], marked["two_legs"])


def sample(rng, n):
    # Interleave entries with binary relays. Append a random binary
    # tree for unused signals so each entry reaches the output.
    parents, operand, pending = [], {}, set()
    for _ in range(n):
        for _ in range(rng.randrange(4)):
            if not parents:
                break
            v = len(parents)
            ins = tuple(rng.sample(range(v), rng.randint(1, min(v, 2))))
            parents.append(ins)
            pending.difference_update(ins)
            pending.add(v)
        v = len(parents)
        operand[v] = rng.randrange(-1, v)
        parents.append(())
        pending.add(v)
    for i in sorted(set(operand.values()) & pending - set(operand)):
        if rng.randrange(2):
            pending.remove(i)
    while len(pending) > 1:
        a, b = rng.sample(sorted(pending), 2)
        pending.difference_update([a, b])
        pending.add(len(parents))
        parents.append((a, b))
    return parents, operand


if __name__ == "__main__":
    adverse()
    rng = Random(401)
    total = Counter()
    for _ in range(12000):
        total.update(audit(*sample(rng, rng.randrange(3, 10))))
    assert total["with_marks"] and total["more_than_two"] and total["returns"]
    print(sorted(total.items()))
