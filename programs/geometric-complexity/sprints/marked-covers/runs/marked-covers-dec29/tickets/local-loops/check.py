"""Finite checks of the routing data. No topology or LP lower bound is tested."""
from collections import Counter, defaultdict
from itertools import combinations, pairwise, permutations, product
from random import Random


def edge(u, v):
    assert u != v
    return (min(u, v), max(u, v))


class Host:
    """Parent before child. Every non-tree edge comes with its earlier path."""

    def __init__(self):
        self.parent = [None]
        self.paths = []
        self.edges = set()

    def child(self, parent):
        v = len(self.parent)
        assert 0 <= parent < v
        self.parent.append(parent)
        self.edges.add(edge(parent, v))
        return v

    def close(self, path):
        # Erase returns, including stays caused by projected loops.
        simple = []
        for v in path:
            if v in simple:
                del simple[simple.index(v) + 1:]
            else:
                simple.append(v)
        if len(simple) > 1:
            e = edge(simple[0], simple[-1])
            if e not in self.edges:
                self.paths.append(tuple(simple))
                self.edges.add(e)

    def chords(self, path):
        left, right, peel_left = 0, len(path) - 1, True
        stack = []
        while right > left + 1:
            middle = left + 1 if peel_left else right - 1
            stack.append((path[left], path[middle], path[right]))
            left += int(peel_left)
            right -= int(not peel_left)
            peel_left = not peel_left
        for p in reversed(stack):
            self.close(p)

    def audit(self, marks, max_length, max_degree):
        tree = {edge(v, p) for v, p in enumerate(self.parent) if v}
        assert len(tree) == len(self.parent) - 1
        rank = {e: 0 for e in tree}
        counts = Counter()  # surgery strands per transverse sphere
        for i, path in enumerate(self.paths, 1):
            assert 2 <= len(path) - 1 <= max_length and len(set(path)) == len(path)
            pivot = edge(path[0], path[-1])
            assert pivot not in rank
            row = [edge(u, v) for u, v in pairwise(path)]
            assert all(e in rank and rank[e] < i for e in row)
            counts.update([pivot] + row)
            rank[pivot] = i
        assert set(rank) == self.edges and marks <= self.edges
        degree = Counter(v for e in rank for v in e)
        assert max(degree.values(), default=0) <= max_degree
        load = max((counts[e] + 2 * (e in marks) + (e in tree) for e in rank), default=0)
        return (len(self.parent), len(rank), len(self.paths),
                max(degree.values(), default=0), load)


def benes(perm):
    """One path per input, least significant bit first and last."""
    n = len(perm)
    assert sorted(perm) == list(range(n))
    if n == 1:
        return [[0]]
    inverse = [0] * n
    for x, y in enumerate(perm):
        inverse[y] = x
    color = {}
    for x in range(n):
        if x in color:
            continue
        color[x] = 0
        todo = [x]
        while todo:
            a = todo.pop()
            for b in (a ^ 1, inverse[perm[a] ^ 1]):
                if b not in color:
                    color[b] = 1 - color[a]
                    todo.append(b)
                assert color[b] != color[a]
    paths = [None] * n
    for c in (0, 1):
        inputs = [a for a in range(n) if color[a] == c]
        shorter = benes([perm[a] // 2 for a in inputs])
        for a, path in zip(inputs, shorter, strict=True):
            paths[a] = [a] + [2 * v + c for v in path] + [perm[a]]
    return paths


def bits(h):
    return list(range(h)) + list(reversed(range(h)))


def check_perm(perm):
    paths = benes(perm)
    h = len(perm).bit_length() - 1
    columns = list(zip(*paths, strict=True))
    assert len(columns) == 2 * h + 1
    assert all(len(set(col)) == len(perm) for col in columns)
    for x, path in enumerate(paths):
        assert (path[0], path[-1]) == (x, perm[x])
        for (a, b), bit in zip(pairwise(path), bits(h), strict=True):
            assert a ^ b in (0, 1 << bit)
    return paths


def universal(n, graph):
    h = (n - 1).bit_length()
    stages = range(2 * h + 1)
    host = Host()
    level = [[0]]
    for _ in bits(h):
        level.append([host.child(level[-1][0])])
    host.chords([row[0] for row in level])
    for t in range(1, h + 1):
        size = 1 << t
        prev = level
        level = [[host.child(prev[s][x % (size // 2)]) for x in range(size)] for s in stages]
        for s in stages:
            flips = [0]
            if s < 2 * h and bits(h)[s] < t:
                flips.append(1 << bits(h)[s])
            for x, delta in product(range(size), flips):
                u, v = level[s][x], level[(s + 1) % len(stages)][x ^ delta]
                host.close([u, host.parent[u], host.parent[v], v])

    matchings = []
    for x, y in sorted(graph):
        for used, requests in matchings:
            if x not in used and y not in used:
                used.update([x, y])
                requests[x] = y
                break
        else:
            matchings.append(({x, y}, {x: y}))
    for _, requests in matchings:
        perm = list(range(1 << h))
        for x, y in requests.items():
            perm[x], perm[y] = y, x
        paths = check_perm(perm)
        occupied = set()
        for x, y in requests.items():
            route = [level[s][v] for s, v in enumerate(paths[x])] + [level[0][y]]
            assert occupied.isdisjoint(route)
            occupied.update(route)
            host.chords(route)
    d = max(Counter(v for e in graph for v in e).values(), default=0)
    marks = {edge(level[0][x], level[0][y]) for x, y in graph}
    assert len(host.parent) == (2 * h + 1) * (2 ** (h + 1) - 1)
    return host.audit(marks, 3, 9 + 4 * d)


def square(rot, x, port):
    a, b = divmod(port, 4)
    y, rev_a = rot[x, a]
    z, rev_b = rot[y, b]
    return z, 4 * rev_b + rev_a, y


def toy():
    """Exercise Appendix E's geometry with tiny, non-hard tables."""
    host = Host()
    level = [0]
    rot = {(0, a): (0, a) for a in range(4)}
    for _ in range(2):
        new, child_rot = [host.child(u) for u in level for _ in range(16)], {}
        for x, y, a, b in product(range(len(level)), range(16), (0, 1), (0, 1)):
            # The cloud is C16, its ports go left or right.
            z, q, middle = square(rot, x, (y + 2 * a - 1) % 16)
            i = 16 * x + y
            j = 16 * z + (q + 2 * b - 1) % 16
            child_rot[i, 2 * a + b] = (j, 2 * (1 - b) + (1 - a))
            host.close([new[i], level[x], level[middle], level[z], new[j]])
        assert all(child_rot[v] == u for u, v in child_rot.items())
        level, rot = new, child_rot

    # Each toy block reads one left and one right variable after a square.
    # Use two sampled ports per left endpoint, with all four assignments.
    uses = defaultdict(lambda: ([], []))
    for x in range(len(level)):
        for port in (x % 16, (x + 7) % 16):
            y, _, middle = square(rot, x, port)
            for left, right in product(range(2), repeat=2):
                v = host.child(level[x])
                uses["L", x][left].append([v, level[x]])
                uses["R", y][right].append([v, level[x], level[middle], level[y]])
        host.child(level[x])  # one padding isolate per cloud
    marks = set()
    for zero, one in uses.values():
        for a, b in product(zero, one):
            assert a[-1] == b[-1]
            marks.add(edge(a[0], b[0]))
            host.close(a + b[-2::-1])
    assert max(len(p) for p in host.paths) == 7
    return len(marks), host.audit(marks, 6, 128)


def basing():
    """Keep one meridian fixed and vary the transport of the other."""
    identity = tuple(range(5))
    m = (1, 0, 3, 2, 4)
    q = (1, 2, 3, 4, 0)

    def mul(a, b):
        return tuple(a[i] for i in b)

    def power(a, n):
        return identity if n == 0 else mul(a, power(a, n - 1))

    a, b = mul(q, m), power(q, 3)
    assert power(a, 3) == power(b, 5) == identity
    assert mul(power(a, 2), power(b, 2)) == m == power(m, 15)
    tally = Counter()
    for g in permutations(identity):
        if sum(i > j for i, j in combinations(g, 2)) % 2:
            continue
        other = mul(mul(g, m), tuple(g.index(i) for i in identity))
        moved = sum(i != x for i, x in enumerate(mul(m, other)))
        assert (moved == 0) == (mul(g, m) == mul(m, g))
        tally[moved] += 1
    print("two active caps, moved sheets under relative transport", sorted(tally.items()))


def run():
    if not __debug__:
        raise SystemExit("Use normal assertions.")
    basing()
    for n in (3, 4, 5, 31, 128):
        host = Host()
        for i in range(1, n):
            host.child(i - 1)
        host.chords(list(range(n)))
        cycle = {edge(i, (i + 1) % n) for i in range(n)}
        print("cycle", n, host.audit(cycle, 2, 4))
    host.paths.reverse()
    try:
        host.audit(cycle, 2, 4)
    except AssertionError:
        print("reverse insertion rejected")
    else:
        raise AssertionError("missing earlier path")
    count = 0
    for n in (1, 2, 4, 8):
        for perm in permutations(range(n)):
            check_perm(perm)
            count += 1
    print("permutations", count)
    rng = Random(729)
    for k in (1, 5, 16, 67):
        graph = set()
        for a, b in product(range(3), repeat=2):
            pi = list(range(k))
            rng.shuffle(pi)
            graph.update((a * k + x, (b + 3) * k + y) for x, y in enumerate(pi))
        print("cubic", 6 * k, universal(6 * k, graph))
    print("complete", 7, universal(7, set(combinations(range(7), 2))))
    print("toy conflicts", toy())


if __name__ == "__main__":
    run()
