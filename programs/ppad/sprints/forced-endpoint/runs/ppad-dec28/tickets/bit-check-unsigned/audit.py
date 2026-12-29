"""Finite checks of projection equalities, seven names, and the local rule.

Only small truth tables are used. The test harness may inspect full sets.
"""

from itertools import combinations, permutations, product

TAGS = "PXQRY"
VIEWS = ("PX", "PXQR", "QY", "PQRY")
ROWS = tuple(frozenset(r) for n in (1, 2, 3) for r in combinations(TAGS, n))
CELLS = tuple((s, u) for s in ROWS for u in sorted(s))


def projection_counts(omit=None):
    # Every observed cell equals the one left after all applicable
    # intersections. Conversely, this key is unchanged by each such step.
    def key(s, u):
        for v in VIEWS:
            if v != omit and u in v:
                s = s.intersection(v)
        return u, "".join(sorted(s))

    keys = sorted({key(s, u) for s, u in CELLS})
    masks = [sum(1 << keys.index(key(s, u)) for u in s) for s in ROWS]
    small = [r for r in masks if r.bit_count() < 3]
    full = [r for r in masks if r.bit_count() == 3]
    # Only ordinary bits are counted. A missing pick on a short row can
    # always be assigned to a filler. Different rows have distinct triples.
    viable = sum(all((r & word).bit_count() == 1 for r in full) and
                 all((r & word).bit_count() <= 1 for r in small)
                 for word in range(1 << len(keys)))
    return len(keys), viable


def refill(s):
    return s.union("AB"[:3 - len(s)])


def trials(v):
    out = []
    for s, u in CELLS:
        a = s.intersection(v)
        if u in a and a != s:
            out.append((u, refill(s), refill(a)))
    return out


def exact_names(x, y, j, k, m):
    # Reference names in numerical tag order, including both fillers.
    p = (x >> (m-j)) << (m-j)
    q = (y >> (m-k)) << (m-k)
    return dict(zip(TAGS+"AB", ((i, a, b) for i, (a, b) in enumerate(
        [(p, 0), (x, 0), (0, q), (p, q), (0, y), (x, y), (x, y)]))))


def inspect(m, x, y, j, k, v, queries):
    names = exact_names(x, y, j, k, m)
    assert len(set(names.values())) == 7
    # Transpose the raw parser for the second observer.
    left = "X" in v
    target, own, width, given = (y, x, j, k) if left else (x, y, k, j)
    supplied = len(v) == 4
    bound = 1 << m
    scale = 1 << (m-given)
    prefix = target // scale
    base = own - own % (1 << (m-width))
    legal = {}
    for raw in product(range(8), range(bound), range(bound)):
        tag, first, second = raw
        if not left:
            first, second = second, first
            tag = (2, 4, 0, 3, 1, 5, 6, 7)[tag]
        if tag in (0, 1, 7):
            continue
        if tag in (4, 5, 6):
            if first != (0 if tag == 4 else own) or second != target:
                continue
            if supplied and second // scale != prefix:
                continue
            found = second
        else:
            if supplied or second % scale or first != (0 if tag == 2 else base):
                continue
            # At the transition the true extension succeeds. On a false
            # extension even an arbitrary claimed word must pass BOTH tests.
            found = None
            for bit in (0, 1):
                guess = 2 * (second // scale) + bit
                step = scale // 2
                right = target // step == guess
                replies = (target,) if right else range(-1, bound)
                for w in replies:
                    if w == target and w // step == guess:
                        assert right
                        found = w
            if found is None:
                continue
        legal[raw] = found
    assert set(legal) == {word for t, word in names.items() if t not in v}
    assert set(legal.values()) == {target}
    for u, a, b in queries:
        fixed = {names[t] for t in v if t in a}
        assert fixed == {names[t] for t in v if t in b}
        for i in range(m):
            actual = fixed | {raw for raw, w in legal.items()
                              if (TAGS+"AB")[raw[0]] in (a, b)[(w >> i) & 1]}
            expected = {names[t] for t in (a, b)[(target >> i) & 1]}
            assert actual == expected and len(actual) == 3 and names[u] in actual
    return m * len(queries)


def spells():
    queries = {v: trials(v) for v in VIEWS}
    assert [len(queries[v]) for v in VIEWS] == [18, 16, 18, 16]
    checks = 0
    for m in range(1, 4):
        for x, y in permutations(range(1 << m), 2):
            for j, k, v in product(range(m), range(m), VIEWS):
                checks += inspect(m, x, y, j, k, v, queries[v])
    return checks


def local(graph, root, cap, reverse):
    if root not in graph:
        return False
    done, pending = set(), [root]
    while pending:
        a = pending.pop()
        assert a not in done
        done.add(a)
        assert len(done) <= cap
        # Adversarial discovery order and repeated edges across trials.
        for b in sorted(graph[a], reverse=reverse) * 2:
            if b not in done and b not in pending:
                if len(done) + len(pending) == cap:
                    return False
                pending.append(b)
    back = {root}
    for _ in done:
        back.update({u for u in done if graph[u] & back})
    return back == done and root == min(done)


def graphs():
    total = 0
    for n in range(5):
        pairs = tuple(permutations(range(n), 2))
        for mask in range(1 << len(pairs)):
            g = {a: set() for a in range(n)}
            for i, (a, b) in enumerate(pairs):
                if mask >> i & 1:
                    g[a].add(b)
            reach = {a: {a} | g[a] for a in g}
            for pivot in g:
                for a in g:
                    if pivot in reach[a]:
                        reach[a] |= reach[pivot]
            covered = n and all(b in g[a] or a in g[b] for a, b in pairs)
            for cap in (3, 4):
                expected = {a for a in g if len(reach[a]) <= cap and
                            a == min(reach[a]) and all(a in reach[b] for b in reach[a])}
                for reverse in (False, True):
                    assert {a for a in range(n+1) if local(g, a, cap, reverse)} == expected
                if covered and n <= cap:
                    assert expected == {min(set.intersection(*reach.values()))}
            total += 1
    return total


def histories():
    # Branch 0 accepts now. Branch 1 makes a deterministic step and then
    # either choice accepts with the same output. Branch 2 rejects.
    def accepts(code, strict):
        a, b, c = code
        if a == 0:
            return not strict or (b == c == 0)
        return a == 1 and (not strict or b == 0) and c in (0, 1)

    codes = list(product(range(4), repeat=3))
    canonical = {c for c in codes if accepts(c, True)}
    assert canonical == {(0, 0, 0), (1, 0, 0), (1, 0, 1)}
    assert sum(accepts(c, False) for c in codes) == 24


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    tables = [projection_counts(v) for v in (None, *VIEWS)]
    assert tables == [(10, 0), (18, 85), (14, 9), (18, 85), (14, 9)]
    print("keys and viable bit tables, omitting", (None, *VIEWS), tables)
    print("coordinate predicates", spells())
    print("directed graphs", graphs())
    histories()
    print("fixed path codes 3, ignoring padding 24")
