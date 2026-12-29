"""Finite certificate counts in the two-child control of parity.md."""
from collections import Counter
from itertools import product
from math import prod


def control():
    # One copy per tagged bottom key. The proposals missing at a port
    # go to self. The two other tiers have only their blue edge on
    # shared records. There are no auxiliary choices in a child reply.
    s = (4, 1, 2, 3, 4, 6, 6, 7)
    p = (0, 1, 2, 3, 0, 5, 5, 7)
    assert p[0] == p[s[0]] == 0 != s[0]
    signed = {x: int(s[p[x]] == x)-int(p[s[x]] == x) for x in range(1, 8)}
    assert signed == {1: 0, 2: 0, 3: 0, 4: 1, 5: -1, 6: 1, 7: 0}
    e = (4, 5, 6)

    def record(a, u, b, v):
        # Row traces at each child endpoint, its successor and predecessor.
        A = (1, (a, u)*3)
        B = (1, (b, v)*3)
        t = 1 if a == v else 2
        # At 1 and 2, visit B then A. At zero, visit A then B.
        return (t, (B, A, B, A, A, B))

    # Construct two sets by different enumerations. The first fixes full
    # child records and checks actual intersections of their key sets.
    private = set()
    shared = {}
    twice = {}
    for a, u, b, v in product(e, repeat=4):
        c = record(a, u, b, v)
        private.add(c)
        if a != v or (a != 5 and u != b):
            continue
        used = (a, b, u) if a == 5 else (a, b)
        shared[c] = prod(signed[w] for w in used)
        twice[c] = signed[a]*signed[u]*signed[b]*signed[v]

    # A full completion also chooses gamma when neither child needs it.
    full = Counter(record(a, z if a == 5 else b, b, a)
                   for a, b, z in product(e, repeat=3))
    assert set(full) == set(shared)
    assert Counter(full.values()) == {3: 6, 1: 9}
    assert len(private) == 81 and sum(x == 2 for x, _ in private) == 54
    assert len(shared) == 15 and all(x == 1 for x, _ in shared)
    assert sum(shared.values()) == 1 and sum(twice.values()) == 7
    assert Counter(shared.values()) == {1: 8, -1: 7}
    print("private", len(private), "red", sum(x == 2 for x, _ in private))
    print("completions", full.total(), "records", len(full), "signs", Counter(shared.values()))
    print("one sign per bottom key", sum(shared.values()), "per child", sum(twice.values()))


if __name__ == "__main__":
    control()
