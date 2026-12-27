"""Finite structural tests for forests.md, including the guarded mixed-parent step."""
from collections import Counter
from itertools import permutations, product


def rooted(nodes, edges):
    seen = set(nodes) - {y for x, y in edges}
    while seen != (larger := seen | {y for x, y in edges if x in seen}):
        seen = larger
    return seen


def tables(n):
    for parents in product(range(n), repeat=n):
        # A self pointer encodes no parent.
        edges = {(x, y) for y, x in enumerate(parents) if x != y}
        if all((y, x) not in edges for x, y in edges):
            yield edges


def terminals(n, edges):
    answers = set()
    for bits in product((False, True), repeat=n):
        if any(bits[y] and not bits[x] for x, y in edges):
            continue
        parents = [x for x, y in edges if bits[y]]
        if len(parents) == len(set(parents)):
            answers.update({i for i in range(n) if bits[i]} - set(parents))
    return answers


def conflicts(t, s, guarded=True):
    return {(a, u) for i, j in ((t, s), (s, t))
            for u, v in i for x, a in j if x == v and (not guarded or (v, u) not in j)}


def check_certificates():
    total = joint = raw_loops = 0
    for n in range(1, 6):
        for t in tables(n):
            assert rooted(range(n), t) == terminals(n, t)
            total += 1
            if n > 4:
                continue
            for s in tables(n):
                raw_loops += any(a == u for a, u in conflicts(t, s, False))
                safe = conflicts(t, s)
                assert all(a != u for a, u in safe)
                assert max(Counter(a for a, u in safe).values(), default=0) <= 2
                joint += 1
    # A predecessor-closed cut crosses 1 -> 3 even though 3 is unrooted.
    branch = {(0, 1), (1, 2), (2, 0), (1, 3)}
    assert all(x < 3 for x, y in branch if y < 3)
    assert 3 not in terminals(4, branch)
    assert conflicts({(0, 1)}, {(1, 0)}, False) == {(0, 0), (1, 1)}
    print(f"{total} terminal tests, {joint} mixed-parent pairs, {raw_loops} pairs with raw loops")


def move(table, u, v, a, b):
    # The one-way three-pair change in forests.md.
    images = {(u, v): (a, v), (a, v): (a, b), (a, b): (u, v)}
    images.update({(q, p): (y, x) for (p, q), (x, y) in images.items()})
    return [{images.get(edge, edge) for edge in rel} for rel in table]


def records(colour, table, threshold):
    first, second, witness = table
    nodes = range(len(colour))
    roots = [rooted(nodes, rel) for rel in (first, second)]
    messages = witness | {(y, x) for x, y in first | second}
    assert all((y, x) not in messages for x, y in messages)
    assert all(colour[a] != colour[u] for a, u in conflicts(first, second))

    def parent_colour(i, j, v):
        return next((colour[u] for u, y in i if y == v and (v, u) not in j), None)

    unary = [(colour[v], parent_colour(first, second, v), parent_colour(second, first, v))
             for v in nodes]
    counts = Counter(unary)
    joint = Counter(unary[v] for v in roots[0] & roots[1])
    assert all(joint[k] >= min(threshold, count) for k, count in counts.items())

    def typ(x, y):
        return (unary[x], unary[y],
                tuple(((x, y) in rel, (y, x) in rel) for rel in table))

    tree_types = {typ(x, y) for x, y in first | second
                  if all((x, y) not in rel or {x, y} <= root
                         for rel, root in zip((first, second), roots))}
    assert tree_types == {typ(x, y) for x, y in first | second}
    stars = [Counter(typ(i, y) for x, y in messages if x == i) for i in nodes]
    return unary, Counter(typ(i, j) for i, j in permutations(nodes, 2)), stars


def check_changes():
    # A one-way witness can move from a -> v to a -> b. No unary or diagonal
    # choices are needed beyond colours and the guarded parent bits. Use D=2+2
    # as for one threshold-two test with its bit false and E equal to W.
    threshold = 3 * 4 + 2
    t = {(0, 1), (1, 2), (2, 0), (1, 3)}
    colours = [0, 1, 2, 3]
    for _ in range(threshold):
        start = len(colours)
        colours += [2, 0, 1, 2, 0, 3]
        block = ((0, 1), (1, 2), (2, 3), (3, 4), (2, 5))
        t.update((start + i, start + j) for i, j in block)
    u, v, a, b = 0, 1, 5, 12
    assert colours[a] == colours[u] and colours[b] == colours[v]
    total = 0
    for s in (set(), t, {(x, y) for x, y in t if colours[x] != 0}):
        for w in (set(), {(a, v)}):
            for pair in ((t, s), (s, t)):
                table = [*pair, w]
                before = records(colours, table, threshold)
                updated = move(table, u, v, a, b)
                assert before == records(colours, updated, threshold)
                assert all(len(rooted(range(len(colours)), rel)) == len(colours)
                           for rel in updated[:2])
                assert updated[2] == ({(a, b)} if w else set())
                total += 1

    # Local failure if checking only that v sends no message to a. The second
    # tree v -> a -> c -> b becomes b -> a -> c -> b. The guard forbids this.
    t = {(0, 1), (1, 2), (2, 0)}
    s = {(1, 3), (3, 4), (4, 5)}
    assert (3, 0) in conflicts(t, s)
    assert (3, 1) not in t | s and (3, 5) not in t | s and (5, 3) not in t | s
    _, bad, _ = move([t, s, set()], 0, 1, 3, 5)
    assert bad == {(5, 3), (3, 4), (4, 5)}
    print(f"{total} branching switches, unguarded second cycle reproduced")


if __name__ == "__main__":
    check_certificates()
    check_changes()
