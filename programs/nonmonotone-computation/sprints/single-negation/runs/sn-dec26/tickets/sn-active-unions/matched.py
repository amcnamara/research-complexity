"""Structural controls for (17) and (18), with integer truth tables."""
from functools import lru_cache
from itertools import combinations, product


def check():
    # The core is position zero. Tails 0, 1, 2 occupy positions 1, 2, 3.
    # Positions 4..7 are L. Store one side in each byte.
    m, n = 8, 16
    layers = [x for x in range(256) if x.bit_count() == 2]
    core, tails, L = 1, 14, 240
    D = A = G = f = 0
    for w in range(1 << n):
        x, y = w & 255, w >> m
        u = x | y
        hit = bool(u & L)
        matched = bool(x & y & 12)
        h = bool((u & 2) or (u & tails).bit_count() >= 2 or (hit and (u & ~L)))
        e = any((v & L) == L for v in (x, y))
        p = max(x.bit_count(), y.bit_count()) > 2
        d = min(x.bit_count(), y.bit_count()) >= 2
        g = min((x & L).bit_count(), (y & L).bit_count()) >= 2 or (
            bool(x & y & core) and matched)
        a = d and (e or (h and p and (hit or matched)))
        assert (a or (d and not g)) == (d and (e or h))
        if d and not p:
            assert not a
            for left, right in ((x, y), (y, x)):
                allowed = L if left & L == left else left if left in (5, 9) else 0
                assert h == bool(right & ~allowed)
        D |= int(d) << w
        A |= int(a) << w
        G |= int(g) << w
        f |= int(d and (e or h)) << w

    leaves = [sum(1 << w for w in range(1 << n) if w & (1 << i)) for i in range(n)]
    for column in (D, A, G, f):
        for i in range(n):
            assert not ((column & ~leaves[i]) << (1 << i)) & ~column

    # The physical guard uses binary gates on these leaves.
    gates = [None]*n

    def add(kind, x, y):
        gates.append((kind, x, y))
        return len(gates)-1

    def two(offset):
        tests = [add("and", x, y) for x, y in combinations(range(4+offset, 8+offset), 2)]
        root = tests[0]
        for test in tests[1:]:
            root = add("or", root, test)
        return root

    Q = add("and", two(0), two(m))
    M = add("or", add("and", 2, m+2), add("and", 3, m+3))
    root = add("or", Q, add("and", add("and", 0, m), M))
    full = (1 << (1 << n))-1

    def run(values, dual=False):
        table = list(values)
        for op, u, v in gates[n:]:
            table.append(table[u] & table[v] if (op == "and") != dual else table[u] | table[v])
        return table[root]

    def pin(table, i, bit):
        if bit:
            high = table & leaves[i]
            return high | (high >> (1 << i))
        low = table & ~leaves[i]
        return low | (low << (1 << i))

    def states(t):
        @lru_cache(None)
        def F(S):
            if not S or max(S) < n:
                answer = A
                for i in S:
                    answer = pin(answer, i, True)
                return answer
            v = max(S)
            op, i, j = gates[v]
            R = S - {v}
            if op == "or":
                return F(R | {i}) & F(R | {j})
            items = R | {i, j}
            value = 0
            for size in range(min(t, len(items))+1):
                for subset in combinations(items, size):
                    value |= F(frozenset(subset))
            return value
        return A | (D & F(frozenset({root})))

    assert run(leaves) == G
    assert states(2) == f
    z, y = 0x0303, 0x7070
    assert f >> z & 1 and not f >> y & 1
    assert not states(1) >> z & 1
    choices = [z | (4 << i) | (8 << j) for i, j in product((0, m), repeat=2)]
    assert all(not (A >> w & 1) for w in choices)
    assert all((G >> (u | v)) & 1 for u, v in combinations(choices, 2))
    E, P = A, D
    for j in range(3):
        assert not (E >> z & 1) and not (D & E & ~f)
        # E alone can be one below D. Keep this control against forgetting (5).
        assert (E & ~f).bit_count() == (0, 3460, 4286)[j]
        if j <= 1:
            assert P >> y & 1 and not (f & ~P)
        E = A | run([pin(E, i, True) for i in range(n)], True)
        P = D & run([pin(P, i, False) for i in range(n)], True)
        assert E <= full and P <= full
    print("matched tails", 1 << n, "words,", len(layers)**2, "exact pairs, both orientations")


if __name__ == "__main__":
    check()
