"""Checks for product clauses, reverse ports and the cubic port graph."""
from itertools import combinations, product


def bit(t, i):
    return (t >> i) & 1


def templates(s):
    for z in range(8):
        if z & s == 0:
            # 1 in z means that Alice must give zero at this forbidden zero.
            yield (s, z)


def left(a, port):
    s, z = port
    return (a & s) == s and (a & z) == 0


def right(b, port):
    s, z = port
    return (b & s) == s and (b & (7 ^ s ^ z)) == 0


def ports():
    for charge in range(2):
        items = [p for s in range(8) if s.bit_count() % 2 != charge
                 for p in templates(s)]
        reversed_ports = 0
        for a, b in product(range(8), repeat=2):
            actual = {s for s, z in items if left(a, (s, z)) and right(b, (s, z))}
            s = a & b
            assert actual == ({s} if s.bit_count() % 2 != charge else set())
        for p in items:
            s, z = p
            # Private witness for each port of a given local clause.
            a, b = 7 ^ z, s | z
            assert [u for u in items if left(a, u) and right(b, u)] == [p]
            if any(not left(a, p) for a in range(8)) and any(
                    not right(b, p) for b in range(8)):
                reversed_ports += 1
        groups = []
        for r in (0, 1):
            pairs = []
            for b in (0, 1):
                s = r | b << 1 | (1 ^ charge ^ r ^ b) << 2
                p = (s, (1-r) | ((7 ^ s) & 4))
                assert p in items
                pairs.append(p)
            groups.append(pairs)
        for u in range(8):
            assert not all(any(left(u, p) for p in pair) for pair in groups)
            assert all(any(not right(u, p) for p in pair) for pair in groups)
        print("charge ports nonempty-reverses", charge, len(items), reversed_ports)


def helper():
    def valid(t, a, b, c, d):
        return ((t or a or not b) and (a or b or not c)
                and (b or c or not d) and (b or c or d)
                and (t or not a or not d) and (t or not a or d))
    for zeros in ("", "a", "b", "c", "d", "bd", "cd"):
        assert valid(*[int(v not in zeros) for v in "tabcd"])
    for side in range(1, 7):
        # Select d and a position from the other side of {b,c,d}.
        assert any(bit(side, i) != bit(side, 2) for i in (0, 1))
    print("seven helper patterns and six splits")


def cubic(q):
    n = 8*q*q
    adj = [set() for _ in range(n)]

    def node(x, y, i):
        return (x % q * q + y % q)*8 + i % 8

    def link(v, w):
        assert v != w and w not in adj[v]
        adj[v].add(w)
        adj[w].add(v)

    for x, y in product(range(q), repeat=2):
        for i in range(8):
            link(node(x, y, i), node(x, y, i+1))
        for a in (0, 1):
            link(node(x, y, a), node(x+2*y+a, y, a+4))
            link(node(x, y, a+2), node(x, y+2*x+a, a+6))
    edges = [(v, w) for v in range(n) for w in adj[v] if v < w]
    assert all(len(row) == 3 for row in adj) and len(edges) == 12*q*q
    tests = 0
    for e, f in combinations(edges, 2):
        for v, w in (e, f):
            adj[v].remove(w)
            adj[w].remove(v)
        unseen = set(range(1, n))
        queue = [0]
        for v in queue:
            for w in adj[v]:
                if w in unseen:
                    unseen.remove(w)
                    queue.append(w)
        assert not unseen
        for v, w in (e, f):
            adj[v].add(w)
            adj[w].add(v)
        tests += 1
    print("q double deletions", q, tests)


if __name__ == "__main__":
    ports()
    helper()
    for order in (3, 4, 5):
        cubic(order)
