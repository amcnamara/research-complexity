"""Replay partial-table conflicts and the two possible path endings."""
from itertools import combinations, product


def subsets(n, w):
    return [frozenset(a) for k in range(w+1) for a in combinations(range(n), k)]


def paste():
    points = list(product(range(2), repeat=3))
    support = subsets(3, 2)
    checked = agree = marked = 0
    for x, y, p, q in product(points, points, support, support):
        compatible = all(x[i] == y[i] for i in p & q)
        witnesses = [z for z in points if all(x[i] == z[i] for i in p)
                     and all(y[i] == z[i] for i in q)]
        assert bool(witnesses) == compatible
        checked += 1
        if compatible:
            agree += 1
            z = tuple(x[i] if i in p else y[i] for i in range(3))
            assert z in witnesses
    bank = set(range(5))
    for u, v in product(subsets(5, 2), repeat=2):
        j = min(bank - (u | v))
        assert j not in u and j not in v
        for answer, default in product(range(2), repeat=2):
            initial_hit = answer != default
            if initial_hit:
                # One mark prescribing the original default defeats that hit.
                new_answer = default
                assert (default ^ initial_hit) != new_answer
                marked += 1
    print("pin pairs, compatible, conflicting, forced changes",
          checked, agree, checked-agree, marked)


def full(path, n):
    S = list(range(n))
    P = list(range(n))
    for u, v in zip(path, path[1:]):
        S[u], P[v] = v, u
    return tuple(zip(S, P))


def endpoints(rows):
    return [u for u, (s, p) in enumerate(rows)
            if u and ((rows[s][1] == u) != (rows[p][0] == u))]


def complete(m):
    size = 1 << m
    tested = tails = 0

    def visit(path, fixed):
        nonlocal tested, tails
        available = set(range(size)) - set(fixed) - set(path)
        endings = []
        for bit in (0, 1):
            v = min(x for x in available if (x >> (m-1)) == bit)
            rows = full(path+[v], size)
            assert rows[0] == (1, 0) and rows[1][1] == 0
            assert endpoints(rows) == [v]
            assert all(rows[x] == value for x, value in fixed.items())
            endings.append(v)
        assert endings[0] < size//2 <= endings[1]
        tested += 1
        if len(fixed)+1 >= size//2-2:
            return
        for u in range(1, size):
            if u in fixed:
                continue
            new = dict(fixed)
            if u == path[-1]:
                v = min(available)
                new[u] = (v, path[-2])
                tails += 1
                visit(path+[v], new)
            else:
                assert u not in path
                new[u] = (u, u)
                visit(path, new)

    visit([0, 1], {})
    print("path width, transcripts, tip extensions", m, tested, tails)


def mixed_example():
    # Distinct tip certificates coexist as local rows. A single mark
    # makes their joint filling legal even outside the unmarked promise.
    a, b = full([0, 1, 2], 8), full([0, 1, 4], 8)
    z = tuple(a[i] if i == 2 else b[i] for i in range(8))
    assert endpoints(a) == [2] and endpoints(b) == [4]
    assert z[2] == a[2] and z[4] == b[4]
    assert endpoints(z) == [4]
    # A change to another two rows yields a genuinely mixed graph.
    mixed = list(a)
    mixed[4], mixed[5] = (5, 4), (5, 4)
    assert endpoints(mixed) == [2, 4, 5]
    for mark in (0, 1):
        for entry in endpoints(mixed):
            zbit = entry >> 2
            assert zbit ^ (mark != zbit) == mark


if __name__ == "__main__":
    paste()
    mixed_example()
    complete(3)
    complete(4)
