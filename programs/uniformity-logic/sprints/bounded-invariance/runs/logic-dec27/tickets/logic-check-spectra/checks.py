"""Finite structural regressions for the statement-only review. Python 3.10+."""
from collections import Counter, defaultdict
from itertools import pairwise, permutations, product


def path(xs):
    return frozenset(pairwise(xs))


def reverse(edges):
    return frozenset((y, x) for x, y in edges)


def exchange(order, i):
    return order[:i] + (order[i + 1], order[i]) + order[i + 2:]


def check_atoms():
    total = 0
    for n in range(1, 8):
        for order in permutations(range(n)):
            s = path(order)
            for i in range(n - 1):
                b, c = order[i:i + 2]
                outside = set(order) - {b, c}
                rewritten = {(x, y) for x, y in product(order, repeat=2)
                             if ((x, y) in s and x in outside and y in outside)
                             or ((x, b) in s and y == c)
                             or (x == c and y == b)
                             or (x == b and (c, y) in s)}
                assert rewritten == path(exchange(order, i))
                total += 1
    print("atomic substitutions", total)


def matchings(xs):
    if not xs:
        yield frozenset()
    for j in range(1, len(xs)):
        for rest in matchings(xs[1:j] + xs[j + 1:]):
            yield rest | {(xs[0], xs[j]), (xs[j], xs[0])}


def digraphs(xs):
    pairs = list(product(xs, repeat=2))
    for bits in product((False, True), repeat=len(pairs)):
        yield frozenset(e for e, bit in zip(pairs, bits) if bit)


def check_disagreement():
    totals = Counter()
    for n in range(1, 7):
        xs = tuple(range(n))
        paths = {o: path(o) for o in permutations(xs)}
        adjacent = {o: [exchange(o, i) for i in range(n - 1)] for o in paths}
        variants = {"path": paths.values(), "matching": list(matchings(xs))}
        assert bool(variants["matching"]) == (n % 2 == 0)
        if n <= 3:
            variants["digraph"] = digraphs(xs)
        for kind, tables in variants.items():
            for e in tables:
                loops = {x for x in xs if (x, x) in e}
                diag = {(x, x) for x in xs}
                # Each bit is a separate sentence. Intersection cardinality
                # counts sources because s has at most one output per vertex.
                def truth(o, s):
                    return (e == s, o[0] in loops, len(e & s) == 1,
                            len(e & s) >= 0, bool(s & diag), bool(loops),
                            len({x for x in xs if (x, x) in e and
                                 any((x, y) in s and (x, y) in e for y in xs)}) == 1)

                words = {o: truth(o, s) for o, s in paths.items()}
                for j, bits in enumerate(zip(*words.values())):
                    global_flip = any(bits) and not all(bits)
                    local_flip = any(w[j] and any(not words[p][j] for p in adjacent[o])
                                     for o, w in words.items())
                    assert local_flip == global_flip
                    if j in (3, 4, 5) or n == 1 or (kind == "matching" and n == 2):
                        assert not global_flip
                    if j == 0 and kind == "path":
                        assert global_flip == (n >= 2)
                totals[kind] += 1
    # Negative controls. Varying e in a loop-only formula invents a flip.
    es = [set(), {(0, 0)}]
    assert {any(x == y for x, y in e) for e in es} == {True, False}
    # Closing a successor on two points erases a flip for e = s.
    e = path([0, 1])
    traversals = (e, reverse(e))
    assert {e == s for s in traversals} == {True, False}
    assert {e == (s | reverse(s)) for s in traversals} == {False}
    print("fixed tables", dict(totals))


def root(n, edges):
    nxt = dict(edges)
    assert len(nxt) == len(edges) == len(dict(reverse(edges)))
    start, = set(range(n)) - dict(reverse(edges)).keys()
    order = [start]
    while order[-1] in nxt:
        order.append(nxt[order[-1]])
        assert len(order) <= n
    return order


def inspect(col, paths, ordinary=(), witnesses=()):
    """Track root membership of full ordered types and local observations."""
    xs = range(len(col))
    roots = [path(root(len(col), rel)) for rel in paths]
    rels = tuple(paths) + tuple(ordinary) + tuple(witnesses)
    label = [(col[x], tuple((x, x) in r for r in rels)) for x in xs]

    def diagram(x, y):
        return (label[x], label[y], x == y,
                tuple(((x, y) in r, (y, x) in r) for r in rels))

    directed = set.union(set(), *paths)
    adj = directed | reverse(directed)
    active = adj | {(x, y) for w in witnesses for x, y in w if x != y}
    coverage = defaultdict(set)
    for x, y in adj:
        assert [z for z in xs if (x, z) in active and col[z] == col[y]] == [y]
        coverage[diagram(x, y)].add(tuple(
            (x, y) in p or (y, x) in p for r, p in zip(paths, roots)
            if (x, y) in r or (y, x) in r))
    # Every designated relation carried by each type has a root representative.
    assert all(all(map(any, zip(*masks))) for masks in coverage.values())
    missing = {t for t, masks in coverage.items() if not any(map(all, masks))}
    rows = [Counter(diagram(x, y) for y in xs if (x, y) in active) for x in xs]
    whole = Counter(diagram(x, y) for x, y in product(xs, repeat=2))
    return diagram, missing, (whole, label, rows)


def check_separate():
    # The two root paths see distinct copies of colours 0,1,2,0.
    # Each has a private 0-to-0 arc of the type of its own cycle closure.
    tail = list(range(8, 30))
    perm = {12: 16, 16: 12, 19: 24, 24: 19}
    tri = path([30, 31, 32, 30])
    t = path([0, 1, 2, 3] + tail) | path([4, 5, 6, 7, 4]) | tri
    s = path([4, 5, 6, 7] + [perm.get(i, i) for i in tail[::-1]]) | path([0, 1, 2, 3, 0]) | tri
    col = [0, 1, 2, 0] * 2 + [0 if x in (11, 12, 20, 24) else x for x in tail] + [0, 1, 2]
    diag, missing, _ = inspect(col, [t, s])
    assert missing == {diag(x, y) for x, y in tri | reverse(tri)}
    assert len(missing) == 6
    print("separate cuts pass, joint cuts fail for", len(missing), "ordered types")

def check_repeated():
    t = path([0, 1, 2, 3, 10, 11, 12, 13]) | path([4, 5, 6, 4]) | path([7, 8, 9, 7])
    col = [0, 1, 2, 0, 0, 1, 2, 0, 1, 2, 10, 11, 12, 13]
    pairs = {(0, 1), (4, 5), (7, 8), (2, 10), (3, 11), (6, 12), (9, 13)}
    mate = pairs | reverse(pairs)
    diag = {(x, x) for x in range(14)}
    count = 0
    for paths in ([t], [t, t], [t, reverse(t)]):
        # Ordinary edges on silent pairs vary independently in both directions.
        cross = [(0, 5), (5, 0), (4, 1), (1, 4), (0, 8), (8, 0), (7, 5), (5, 7)]
        for bits in product((False, True), repeat=len(cross)):
            g = {e for e, bit in zip(cross, bits) if bit} | diag
            ps, other, ws = paths, [g, mate], [diag, mate, t, reverse(t)]
            typ, missing, original = inspect(col, ps, other, ws)
            assert not missing
            for b, u, v, length in [(1, 4, 5, 11), (5, 7, 8, 14)]:
                assert typ(0, b) == typ(u, v)
                targets = {b: v, v: b}

                def move(rel):
                    return {(targets.get(x, x) if y in (0, u) else x,
                             targets.get(y, y) if x in (0, u) else y) for x, y in rel}

                ps, other, ws = ([move(r) for r in rs] for rs in (ps, other, ws))
                typ, missing, now = inspect(col, ps, other, ws)
                assert not missing and now == original
                assert all(len(root(14, r)) == length for r in ps)
                assert other[1] == ws[1] == reverse(other[1]) and other[1] != mate
                assert not other[1] & diag and len(dict(other[1])) == len(other[1]) == 14
                assert ws[0] == diag and ws[2] == ps[0] and ws[3] == reverse(ps[0])
                count += 1
    print("switches in two-step repairs", count)


def check_clocks():
    cases = 0
    for h, p in product(range(2, 6), range(1, 5)):
        for bits in product((False, True), repeat=h + p - 1):
            table = (False,) + bits + (bits[h - 1],)
            seen, cursor = False, 0
            for n in range(h + 4 * p + 2):
                exact = table[cursor]
                seen |= exact
                if n <= h + p:
                    assert exact == table[n]
                j = n if n < h else h + (n - h) % p
                assert exact == table[j] and seen == any(table[:n + 1])
                cursor = h if cursor == h + p - 1 else cursor + 1
                cases += 1
    print("exact and inclusive readings", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check_atoms()
    check_disagreement()
    check_separate()
    check_repeated()
    check_clocks()
