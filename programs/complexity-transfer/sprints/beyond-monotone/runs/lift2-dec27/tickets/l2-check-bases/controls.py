"""Independent finite controls. Run with python3 (assertions enabled)."""
from functools import lru_cache
from itertools import product


def rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            i = v.bit_length()
            if i not in pivots:
                pivots[i] = v
                break
            v ^= pivots[i]
    return len(pivots)


def selected(cols, mask):
    return [c for i, c in enumerate(cols) if mask >> i & 1]


def status(dim, cols, target):
    r = rank(cols)
    return len(cols) - dim, dim - r, rank([*cols, target]) == r


@lru_cache(None)
def graph(n, reverse):
    m = 2 * n
    M = 2 * m * (2 * m - 1)
    units = tuple(1 << i for i in range(M))
    U = list(units)
    vertices = iter(range(M))

    def edge(u, v):
        if reverse:
            u, v = v, u
        U[v] ^= units[u]

    def tree(k, out):
        x = next(vertices)
        if k == 1:
            return x, [x]
        leaves = []
        for size in (k // 2, k - k // 2):
            y, sub = tree(size, out)
            edge(x, y) if out else edge(y, x)
            leaves.extend(sub)
        return x, leaves

    send, left = zip(*(tree(m, True) for _ in range(m)))
    receive, right = zip(*(tree(m, False) for _ in range(m)))
    assert next(vertices, None) is None
    for i in range(m):
        for j in range(m):
            edge(left[i][j], right[j][i])
    return units, U, send, receive, left


def program(n, h, extras, reverse=False):
    units, U, send, receive, left = graph(n, reverse)
    M = len(units)
    assert 1 <= h <= len(send) and len(extras) <= len(receive)
    fixed = U.copy()
    for root in send + receive:
        fixed[root] = units[root]
    for i in range(2 * n):
        for j, leaf in enumerate(left[i]):
            if j >= len(extras) or not extras[j] >> i & 1:
                fixed[leaf] = units[leaf]
    for root in send[:h]:
        fixed[root] = 0
    always = [c for c in fixed if c]
    assert len(always) == M - h
    variable = [units[i] for i in send[:h]] + [U[j] for j in receive[:len(extras)]]
    return lambda mask: status(M, always + selected(variable, mask), units[send[0]])


def test_graph():
    for n, h, width in [(2, 1, 2), (3, 2, 2), (3, 1, 4), (4, 2, 4), (5, 3, 3)]:
        total = wrong_rank = wrong_target = 0
        for extras in product(range(1 << h), repeat=width):
            expected = [1 << i for i in range(h)] + list(extras)
            forward = program(n, h, extras)
            reverse = program(n, h, extras, True) if n <= 3 else None
            for mask in range(1 << len(expected)):
                truth = status(h, selected(expected, mask), 1)
                assert forward(mask) == truth
                if reverse:
                    bad = reverse(mask)
                    wrong_rank += bad[1] != truth[1]
                    wrong_target += bad[2] != truth[2]
                total += 1
        print("graph", (n, h, width), total, end=" ")
        if n <= 3:
            assert wrong_rank and wrong_target
            print("transpose errors (rank, target)", wrong_rank, wrong_target)
        else:
            print()


def row_rank(rows, mask):
    return rank(v & mask for v in rows)


def transpose(rows, N):
    return [sum(((r >> k) & 1) << i for i, r in enumerate(rows)) for k in range(N)]


@lru_cache(None)
def anchor(n, h, j, matrix):
    # First basis column is e_j with its own wire permanently low.
    coordinates = {0: 0, 1 << j: 1}
    ids, extra = [], []
    for k, v in enumerate(matrix):
        if v in coordinates:
            extra.append(k)
        else:
            ids.append(k)
            coordinates.update({x ^ v: c | (1 << len(ids)) for x, c in coordinates.items()})
    assert len(ids) == h - 1
    return tuple(ids + extra), tuple(coordinates[matrix[i]] for i in extra)


@lru_cache(None)
def anchored_check(n, h, extras, mask):
    assert mask & 1 == 0
    return program(n, h, extras)(mask)


def test_prefix(g):
    n, h = 5, 3
    N = n + g
    original = (1, 2, 4 | 8)  # columns e1, e2, e3, e3, 0, then g zeros
    bases = []
    first = [[] for _ in original]
    for mask in range(1 << N):
        w, r = mask.bit_count(), row_rank(original, mask)
        if w == h and r == h:
            bases.append(mask)
        if w == h + g and r < h:
            j = next(i for i in range(h) if row_rank(original[:i + 1], mask) <= i)
            first[j].append(mask)
    assert bases and all(first)
    # Check use of the spare columns on every original promised input.
    for mask in range(1 << n):
        w = mask.bit_count()
        if h <= w <= h + g:
            if row_rank(original, mask) == h:
                assert any(b & mask == b for b in bases)
            else:
                padded = mask | (((1 << (h + g - w)) - 1) << n)
                assert any(padded in layer for layer in first)
    for j, layer in enumerate(first):
        yes, free = [0] * len(bases), [0] * len(layer)
        count = 0
        for tail in product(range(1 << N), repeat=h - j - 1):
            rows = original[:j + 1] + tail
            count += 1
            if rank(rows) < h:  # The implemented circuit is constant false.
                continue
            cols = transpose(rows, N)
            order, extras = anchor(n, h, j, tuple(cols))
            for i, mask in enumerate(bases + layer):
                moved = sum(((mask >> k) & 1) << (t + 1) for t, k in enumerate(order))
                answer = status(h, selected(cols, mask), 1 << j)
                assert anchored_check(n, h, extras, moved) == answer
                delta, defect, has_target = answer
                if i < len(bases):
                    assert delta == 0
                    yes[i] += defect == 0
                else:
                    assert delta == g and defect >= 1 and not has_target
                    free[i - len(bases)] += defect != 1
        assert 32 * min(yes) >= 9 * count and 4 * max(free) <= count
        print("gap, prefix, completions, min forced yes, max possible yes on no",
              g, j + 1, count, min(yes), max(free))


def dot(x, y):
    return (x & y).bit_count() % 2


def subspaces(vectors):
    seen = {frozenset({0})}
    for v in vectors:
        seen |= {space | {x ^ v for x in space} for space in seen if v not in space}
    return seen


def test_forms():
    cases = 0
    for dim in (3, 4):
        V = range(1 << dim)
        for tau in V[1:]:
            low = [v for v in V if not dot(v, tau)]
            high = [v for v in V if dot(v, tau)]
            families = subspaces(low)
            for space in subspaces(V):
                def restrict(f):
                    return sum(dot(f, x) << x for x in space)

                possible = set()
                for family in families:
                    images = {restrict(f) for f in family}
                    if len(images) < len(family):
                        continue
                    p = len(family).bit_length()
                    misses = sum(restrict(f) in images for f in high)
                    if tau in space:
                        assert misses == 0
                        possible.add(p)
                    else:
                        assert misses * len(space) == len(family) * len(high)
                    cases += 1
                if tau in space:
                    assert possible == set(range(1, len(space).bit_length()))
    print("normalized independent restrictions", cases)


def test_windows():
    n = 4
    checks = 0
    for cols in product(range(4), repeat=n):
        R = rank(cols)
        for tau in range(4):
            for word in range(1 << n):
                w = word.bit_count()
                S = selected(cols, word)
                r = rank(S)
                exact = rank(S + [tau]) == r
                for g in range(1, n):
                    for lo in range(w + 1):
                        for hi in range(w, min(n, lo + g) + 1):
                            a = max(1, min(lo, n - g))
                            assert not w or a <= w <= a + g
                            checks += 1
                            if not tau or rank(cols + (tau,)) > R or not w:
                                assert exact == (tau == 0)
                                continue
                            accepts = False
                            for p in range(1, min(a, R) + 1):
                                if p != a and R > p + g and w - r < a - p:
                                    continue
                                assert r <= p + g
                                high = [f for f in range(4) if dot(f, tau)]
                                low = [f for f in range(4) if not dot(f, tau)]
                                for F in product(low, repeat=p - 1):
                                    if all(rank([sum(dot(f, v) << i for i, v in enumerate(S))
                                                 for f in F + (u,)]) == p for u in high):
                                        accepts = True
                            assert accepts == exact
    print("windows with words in range", checks)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    test_windows()
    test_forms()
    test_graph()
    test_prefix(1)
    test_prefix(2)
