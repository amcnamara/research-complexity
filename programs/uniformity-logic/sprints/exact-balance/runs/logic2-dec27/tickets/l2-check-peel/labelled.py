"""Small independent tests for labelled radius-two enumeration. Standard library only."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod


def matrix_votes(g):
    """Compute the diagonal of the fifth power by five vector products."""
    good = 0
    for r in range(len(g)):
        x = [int(i == r) for i in range(len(g))]
        for _ in range(5):
            x = [sum(x[u] for u in row) for row in g]
        good += x[r] > 0
    return good


def direct_ball(g, r):
    nodes = {r, *g[r]}
    for v in g[r]:
        nodes.update(g[v])
    return (r, *sorted(nodes-{r})), {(u, v) for u in nodes for v in g[u] if v in nodes}


def reverse(w):
    return tuple((b, a) for a, b in reversed(w))


class PortView:
    """Use actual endpoint identity only to supply the full truth of cyclic tags."""

    def __init__(self, g):
        self.neighbors = g
        self.steps = [tuple((a, g[u].index(v)) for a, u in enumerate(row))
                      for v, row in enumerate(g)]
        self.tags = set()
        for r in range(len(g)):
            for w, v in self.walks(r, (), 5):
                if v == r and w and all(w[i-1][1] != w[i][0] for i in range(len(w))):
                    self.tags.add((r, w))

    def walks(self, v, w, depth):
        yield w, v
        if depth:
            for step in self.steps[v]:
                yield from self.walks(self.neighbors[v][step[0]], w+(step,), depth-1)

    def closes(self, r, w):
        assert len(w) <= 5
        v, stack = r, []
        for a, b in w:
            if (a, b) not in self.steps[v]:
                return False
            v = self.neighbors[v][a]
            if stack and stack[-1] == (b, a):
                stack.pop()
            else:
                stack.append((a, b))
        while len(stack) >= 2 and stack[-1] == stack[0][::-1]:
            r = self.neighbors[r][stack[0][0]]
            stack = stack[1:-1]
        return not stack or (r, tuple(stack)) in self.tags

    def ball(self, r):
        reps = []
        for w, v in self.walks(r, (), 2):
            if not any(self.closes(r, w+reverse(u)) for u, _ in reps):
                reps.append((w, v))
        edges = set()
        for w, v in reps:
            for u, z in reps:
                if any(self.closes(r, w+(step,)+reverse(u)) for step in self.steps[v]):
                    edges.add((v, z))
        ids = tuple(v for _, v in reps)
        assert len(set(ids)) == len(ids)
        return ids, edges


def canonicalizer(g, ball):
    """Precompute all rooted orders before trying the colours."""
    nodes, edges = ball
    options = []
    for order in permutations(nodes[1:]):
        seq = (nodes[0],)+order
        matrix = tuple(int((a, b) in edges) for a, b in combinations(seq, 2))
        options.append((seq, tuple(map(lambda i: len(g[i]), seq)), matrix))

    def encode(mask):
        return min((degrees, tuple(mask >> v & 1 for v in seq), matrix)
                   for seq, degrees, matrix in options)
    return encode


@lru_cache(None)
def five(letter):
    """Existence of a walk ending at the root after exactly five steps."""
    degrees, _, matrix = letter
    edges = {edge for edge, bit in zip(combinations(range(len(degrees)), 2), matrix) if bit}
    layer = {0}
    for _ in range(5):
        layer = {v for a, b in edges for u, v in ((a, b), (b, a)) if u in layer}
    return 0 in layer


def histograms(g, ports):
    n = len(g)
    view = PortView(g) if ports else None
    encoders = [canonicalizer(g, view.ball(v) if ports else direct_ball(g, v))
                for v in range(n)]
    votes = matrix_votes(g)
    for mask in range(1 << n):
        row = tuple(sorted(f(mask) for f in encoders))
        assert sum(map(five, row)) == votes
        yield mask, row, votes


def graphs(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        adj = [[] for _ in range(n)]
        for bit, (u, v) in enumerate(pairs):
            if mask >> bit & 1:
                adj[u].append(v)
                adj[v].append(u)
        if all(len(row) <= 3 for row in adj):
            yield tuple(map(tuple, adj))


def port_hosts(ds):
    """Pair every distinguishable end, including loops and parallel edges."""
    owners = [v for v, d in enumerate(ds) for _ in range(d)]
    mate = [None]*len(owners)
    counts = Counter()
    witness = {}

    def pair(remaining):
        if not remaining:
            adj = [[] for _ in ds]
            for st, u in enumerate(owners):
                v = owners[mate[st]]
                if u == v or v in adj[u]:
                    counts[None] += 1
                    return
                adj[u].append(v)
            key = tuple(tuple(sorted(row)) for row in adj)
            counts[key] += 1
            if key not in witness:
                witness[key] = tuple(map(tuple, adj))
            return
        a, *rest = remaining
        for j, b in enumerate(rest):
            mate[a], mate[b] = b, a
            pair(rest[:j]+rest[j+1:])

    pair(list(range(len(owners))))
    assert sum(counts.values()) == prod(range(1, len(owners), 2))
    return counts, witness

def small(n):
    """Two classifiers for every labelled assignment and graph through five."""
    labels = [Counter() for _ in range(1 << n)]
    direct = Counter()
    totals = Counter()
    for g in graphs(n):
        for mask, row, votes in histograms(g, False):
            labels[mask][row] += 1
            direct[row] += 1
            if mask == 0:
                totals[votes] += 1
    fixed = [Counter() for _ in range(n+1)]
    free = Counter()
    raw = nonsimple = 0
    for ds in combinations_with_replacement(range(4), n):
        if sum(ds) % 2:
            continue
        counts, witness = port_hosts(ds)
        raw += sum(counts.values())
        nonsimple += counts[None]
        port_orders = prod(map(factorial, ds))
        same_degree = prod(map(factorial, Counter(ds).values()))
        for key, g in witness.items():
            assert counts[key] == port_orders
            weight = Fraction(counts[key], port_orders*same_degree)
            for mask, row, _ in histograms(g, True):
                j = mask.bit_count()
                fixed[j][row] += weight*factorial(j)*factorial(n-j)
                free[row] += weight*factorial(n)
    assert free == direct
    for mask, rows in enumerate(labels):
        assert fixed[mask.bit_count()] == rows
    assert sum(direct.values()) == (1 << n)*sum(totals.values())
    middle = totals[n//2] if n and n % 2 == 0 else "-"
    print("size", n, "pairings", raw, "bad", nonsimple, "objects", sum(direct.values()),
          "rows", len(free), "one-colour votes", sorted(totals.items()), "middle", middle)


def special(n, pairs):
    g = [[] for _ in range(n)]
    for a, b in pairs:
        g[a].append(b)
        g[b].append(a)
    return tuple(map(tuple, g))


def sample():
    tri = [(0, 1), (1, 2), (2, 0)]
    path = [(0, 1), (1, 2)]
    cases = [
        special(6, tri+[(3, 4), (4, 5), (5, 3)]),
        special(6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (3, 5), (5, 0)]),
        special(6, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        special(6, tri),
        special(6, tri+[(0, 3), (3, 4)]),
        special(6, [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (1, 5)]),
        special(4, path), special(4, path+[(2, 3)]),
    ]
    for g in cases:
        view = PortView(g)
        for r in range(len(g)):
            ids, edges = view.ball(r)
            nodes, direct = direct_ball(g, r)
            assert set(ids) == set(nodes) and edges == direct
        assert list(histograms(g, True)) == list(histograms(g, False))
    assert matrix_votes(cases[3]) == 3  # a positive even middle
    assert matrix_votes(cases[4]) == 4  # includes a neighbour of a triangle
    nodes, edges = direct_ball(cases[5], 0)
    assert (3, 4) in edges and 5 in nodes
    assert direct_ball(cases[6], 0) == direct_ball(cases[7], 0)
    assert len(cases[6][2]) != len(cases[7][2])
    print("extra examples", len(cases), "votes", list(map(matrix_votes, cases)))


def external_tests():
    """Compare the type recurrence to named perfect matchings with 3 port types."""
    types = range(3)
    ids = {ab: i for i, ab in enumerate(combinations_with_replacement(types, 2))}

    def masks(word):
        if not word:
            yield 0
            return
        for j in range(1, len(word)):
            bit = 1 << ids[(word[0], word[j])]
            for m in masks(word[1:j]+word[j+1:]):
                yield m | bit

    @lru_cache(None)
    def recurrence(m, allowed):
        if not any(m):
            return 1
        i = m.index(max(m))
        left = list(m)
        left[i] -= 1
        value = 0
        for j, available in enumerate(left):
            if available and allowed & (1 << ids[tuple(sorted((i, j)))]):
                left[j] -= 1
                value += available*recurrence(tuple(left), allowed)
                left[j] += 1
        return value

    checks = 0
    for n in range(9):
        for word in combinations_with_replacement(types, n):
            counts = Counter(masks(word))
            m = tuple(word.count(i) for i in types)
            for allowed in range(1 << len(ids)):
                literal = sum(v for k, v in counts.items() if k & ~allowed == 0)
                assert recurrence(m, allowed) == literal
                checks += 1
    print("compatibility populations", checks)


def sixth():
    votes = Counter(matrix_votes(g) for g in graphs(6))
    # Three successes require a triangle component and a triangle-free remainder.
    assert votes[3] == 20*7
    print("six vertices", sorted(votes.items()), "total", sum(votes.values()))


if __name__ == "__main__":
    for size in range(6):
        small(size)
    sample()
    sixth()
    external_tests()
