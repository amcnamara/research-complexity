"""Check the singleton formula, the wrong incidence cycle, and paired universal inputs."""
from itertools import combinations


def vote(adj, vertex):
    # Interpret the three unary sets directly, with no component oracle.
    near = adj[vertex]
    if len(near) < 2 or any(adj[x] & near for x in near):
        return False
    far = set().union(*(adj[x] for x in near)) - near - {vertex}
    return len(far) == 1 and all(adj[z] == near for z in far)


def classified(adj):
    """Count roots independently by bipartitioning the connected components."""
    unseen = set(range(len(adj)))
    good = set()
    while unseen:
        start = unseen.pop()
        side = {start: 0}
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u] & unseen:
                unseen.remove(v)
                side[v] = 1 - side[u]
                stack.append(v)
        parts = [{v for v in side if side[v] == i} for i in range(2)]
        if min(map(len, parts)) == 2 and all(
            adj[v] == parts[1 - side[v]] for v in side
        ):
            for part in parts:
                if len(part) == 2:
                    good.update(part)
    return good


def small(n):
    adj = [set() for _ in range(n)]
    edges = list(combinations(range(n), 2))

    def visit(i):
        if i == len(edges):
            votes = {u for u in range(n) if vote(adj, u)}
            assert votes == classified(adj) and len(votes) % 2 == 0
            return 1
        count = visit(i + 1)
        a, b = edges[i]
        if max(len(adj[a]), len(adj[b])) < 3:
            adj[a].add(b)
            adj[b].add(a)
            count += visit(i + 1)
            adj[b].remove(a)
            adj[a].remove(b)
        return count

    return visit(0)


def cycle(m):
    return [{(x - 1) % m, (x + 1) % m} for x in range(m)]


def closures(m):
    # Local coordinates are modulo 4. The port to the right meets the
    # left port at its partner. The identification has to close on a walk.
    template = cycle(4)
    adj = cycle(m) + [set() for _ in range(m)]
    shift = lambda i: (i - 1) % 4
    for x in range(m):
        y = (x + 1) % m
        assert y in adj[x] and x in adj[y] and len(adj[x]) == 2
        assert shift(0) == 3 and shift(1) == 0
        assert all({shift(i) for i in template[v]} == template[shift(v)] for v in range(4))
        assert vote(template, 0)
        assert not vote(adj, x) and not vote(adj, m + x)
    # Four steps return to the origin in the charts only.
    root = 0
    for _ in range(4):
        root = shift(root)
    assert root == 0 and 4 % m != 0
    assert len(adj) == 2 * m and m % 2 and m % 4


def paired(period, framed):
    # A stand-in raw code for a machine accepting only zero strings.
    # Arithmetic test only. The exponent 3 does not time a universal machine.
    d = "10101"
    length = period.bit_length() + 4
    tail = "1" * (length + 3)

    def field(s):
        return "1" * len(s) + "0" + s

    suffix = field(tail) if framed else tail

    def integer(x):
        return int("1" + field(d) + field(x) + suffix, 2)

    a = integer("0" * length)
    b = integer(format(period, f"0{length}b"))
    assert b - a == period * 2 ** len(suffix)

    def size(j):
        return 2 * 99 * (2 * j + 4 + (j + 2) ** 3) ** 2

    assert size(b) > size(a) and (size(b) - size(a)) % period == 0


if __name__ == "__main__":
    counts = [small(n) for n in range(1, 7)]
    for m in range(5, 104, 2):
        closures(m)
    for p in range(1, 257):
        for frame in False, True:
            paired(p, frame)
    print("Subcubic labelled graphs by order", counts, "total", sum(counts))
    print("50 incompatible incidence cycles and 512 congruence pairs checked.")
