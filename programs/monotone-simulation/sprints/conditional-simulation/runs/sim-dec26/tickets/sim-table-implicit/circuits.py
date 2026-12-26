"""Small binary positive circuits. A wire carries a packed truth table and its
syntactic support on the chosen raw labels. Every AND verifies disjointness.
"""
from dataclasses import dataclass
from itertools import combinations
from random import Random


def subsets(x):
    y = x
    while True:
        yield y
        if not y:
            break
        y = (y-1) & x


def bits(x):
    while x:
        low = x & -x
        yield low.bit_length()-1
        x ^= low


def positions(*indices):
    return sum(1 << i for i in indices)


class Gates:
    def __init__(self, n, m):
        self.n, self.m = n, m
        self.chosen = (1 << m)-1
        self.count = 0
        self.zero = (0, 0)
        self.one = ((1 << (1 << n))-1, 0)
        self.raw = []
        for i in range(n):
            width = 1 << i
            stripe = (1 << width)-1
            table = self.one[0] // ((1 << (2*width))-1) * (stripe << width)
            self.raw.append((table, (1 << i) & self.chosen))

    def both(self, a, b):
        assert not a[1] & b[1]
        self.count += 1
        return (a[0] & b[0], a[1] | b[1])

    def either(self, a, b):
        self.count += 1
        return (a[0] | b[0], a[1] | b[1])

    def thresholds(self):
        row = [self.one] + [self.zero]*self.n
        for wire in self.raw[self.m:]:
            row = [self.one] + [self.either(a, self.both(b, wire))
                                for a, b in zip(row[1:], row)]
        return row


@dataclass
class Bag:
    scope: int
    test: object
    children: tuple = ()


def compile_bags(g, tree, w):
    """One prewired test per bag assignment. Check (4) and exact ownership."""
    paid = seen = B = max_size = 0
    start = g.count
    unit = {0: [g.one] + [g.zero]*g.m}

    def visit(node, parent):
        nonlocal paid, seen, B, max_size
        B += 1
        bag = node.scope
        max_size = max(max_size, bag.bit_count())
        assert not (bag & ~parent & seen), "disconnected occurrences"
        seen |= bag
        owned = g.chosen & bag & ~parent
        assert not (paid & owned)
        paid |= owned
        assert len(node.children) <= 2
        tables = [(child.scope & bag, visit(child, bag)) for child in node.children]
        tables += [(0, unit)] * (2-len(tables))
        out = {}
        for a in subsets(bag):
            total = out.setdefault(a & parent, [g.zero]*(g.m+1))
            q = node.test(a)
            assert q[1] == 0
            for e in bits(a & owned):
                q = g.both(q, g.raw[e])
            (u, left), (v, right) = tables
            pairs = [g.zero]*(g.m+1)
            for i, l in enumerate(left[u & a]):
                for j, r in enumerate(right[v & a]):
                    k = i+j+(a & owned).bit_count()
                    if k <= g.m:
                        pairs[k] = g.either(pairs[k], g.both(l, r))
            for k, pair in enumerate(pairs):
                total[k] = g.either(total[k], g.both(q, pair))
        return out

    joint = visit(tree, 0)[0]
    assert paid == g.chosen
    ranks = g.thresholds()
    result = g.zero
    for j, val in enumerate(joint):
        result = g.either(result, g.both(val, ranks[max(0, w-j)]))
    cap = (2*g.n**2 + 2*(g.m+1)
           + (1 << max_size)*(B+g.m+4*B*(g.m+1)**2))
    assert g.count-start <= cap
    return result[0], [signal[0] for signal in joint]


def random_joins():
    rng = Random(2612)
    g = Gates(8, 5)
    p, q, r = g.raw[5:]
    ports = [g.zero, g.one, g.one, p, q, r, g.either(p, q),
             g.both(q, r), g.both(g.either(p, q), r)]
    cases = 0
    for trial in range(100):
        factors = []

        def bag(scope, *children):
            tests = {a: rng.choice(ports) for a in subsets(scope)}
            factors.append((scope, tests))
            return Bag(scope, tests.__getitem__, children)

        root = bag(positions(0, 5),
                   bag(positions(0, 1, 5, 7), bag(positions(1, 3, 7))),
                   bag(positions(0, 2, 5, 6), bag(positions(0, 4, 6))))
        w = trial % 9
        result, exact = compile_bags(g, root, w)
        # Independent reference: one whole assignment, no decomposition or messages.
        raw = [0]*6
        for a in range(256):
            valid = g.one[0]
            for i in bits(a & 31):
                valid &= g.raw[i][0]
            for scope, tests in factors:
                valid &= tests[a & scope][0]
            raw[(a & 31).bit_count()] |= valid
        assert raw == exact
        for x in range(256):
            possible = any((val >> x & 1) and (x >> 5).bit_count()+j >= w
                           for j, val in enumerate(raw))
            assert (result >> x & 1) == possible
            cases += 1
    print("join inputs", cases, "exact count bits", 6*cases)


def adverse():
    g = Gates(3, 2)
    pos = lambda a: g.one if a & 1 else g.zero
    neg = lambda a: g.zero if a & 1 else g.one
    disjoint = Bag(3, pos, (Bag(1, neg),))
    exact, _ = compile_bags(g, disjoint, 2)
    assert exact == 0
    # Root and child allowed independent values would pass at x = 101.
    assert pos(1) == neg(0) == g.one and 0b101.bit_count() >= 2
    # Relaxing the positive leaf to the raw input would pass at x = 111.
    assert 0b111 & 1 and neg(0) == g.one and 0b110.bit_count() >= 2
    require = lambda a: g.one if a == 1 else g.zero
    repeated = Bag(3, require, (Bag(1, pos),))
    exact, _ = compile_bags(g, repeated, 2)
    assert not (exact >> 0b011 & 1)
    assert require(1) == pos(1) == g.one and 1 + 1 >= 2
    print("three unsound variants separated")


def small_native():
    # N is the triangle on the first three vertices. The other 12 edges feed ports.
    v = 6
    block = list(combinations(range(3), 2))
    es = block + [e for e in combinations(range(v), 2) if e not in block]
    n, m = len(es), len(block)
    cliques = [positions(*(es.index(e) for e in combinations(vertices, 2)))
               for vertices in combinations(range(v), 3)]
    g = Gates(n, m)
    need = [positions(*(i for i, (u, v) in enumerate(block) if J >> u & J >> v & 1))
            for J in range(8)]
    cofactor = []
    for J in range(8):
        f = g.zero
        for K in cliques:
            if K & g.chosen & ~need[J]:
                continue
            term = g.one
            for i in bits(K & ~g.chosen):
                term = g.both(term, g.raw[i])
            f = g.either(f, term)
        cofactor.append(f)
    ranks = g.thresholds()
    # Auxiliary bit addresses. Global J, global j, then running counts.
    globals_ = positions(3, 4, 5, 6, 7)
    count_scope = lambda i: 3 << (8+2*i)
    count = lambda a, i: a >> (8+2*i) & 3
    guess = lambda a: a >> 6 & 3
    vertices = lambda a: a >> 3 & 7
    checked = masks = 0
    for w in range(6, 10):
        stop = w+2
        port = {(J, j): g.either(ranks[stop-j], g.both(ranks[w-j], cofactor[J]))
                for J in range(8) for j in range(m+1)}

        def final(a):
            if count(a, 3) != guess(a):
                return g.zero
            return port[vertices(a), guess(a)]

        tree = Bag(globals_ | count_scope(3), final)
        for i in reversed(range(m)):
            def local(a, i=i):
                on = a >> i & 1
                if i == 0 and count(a, i):
                    return g.zero
                if count(a, i)+on != count(a, i+1):
                    return g.zero
                return g.one if on or not (need[vertices(a)] >> i & 1) else g.zero
            scope = globals_ | count_scope(i) | count_scope(i+1) | (1 << i)
            tree = Bag(scope, local, (tree,))
        result, _ = compile_bags(g, tree, w)
        required = set()
        for x in range(1 << n):
            size = x.bit_count()
            yes = any(K & x == K for K in cliques)
            assert (result >> x & 1) == (size >= stop or (size >= w and yes))
            checked += 1
            if size != w or not yes:
                continue
            # Direct signed branch, positive and negative thresholds separately.
            good = set()
            for t in range(8):
                raw = x & ~t
                if raw.bit_count() < w:
                    continue
                for j in range(4):
                    if (raw & 7).bit_count() < j or t.bit_count() < m-j:
                        continue
                    if any(not (need[J] & ~raw) and port[J, j][0] >> x & 1
                           for J in range(8)):
                        good.add(t)
            assert good == {7 & ~x}
            required.update(good)
            masks += 1
        assert required == set(range(8))
    print("native width-two inputs", checked, "forced-mask yes rows", masks)


def layer_counter():
    # Store both signs of every register bit, low bit first.
    total = 0
    for n in range(1, 13):
        for x in range(1 << n):
            register = [(False, True)] * n.bit_length()
            for i in range(n):
                c = bool(x >> i & 1)
                nc = not c
                fresh = []
                for a, na in register:
                    fresh.append(((a and nc) or (na and c), (a and c) or (na and nc)))
                    c, nc = a and c, na or nc
                assert (c, nc) == (False, True)
                register = fresh
            active = [j for j in range(n+1) if all(
                pair[0 if j >> i & 1 else 1] for i, pair in enumerate(register))]
            assert active == [x.bit_count()]
            total += 1
    print("two-rail counter words", total)


if __name__ == "__main__":
    random_joins()
    adverse()
    small_native()
    layer_counter()
