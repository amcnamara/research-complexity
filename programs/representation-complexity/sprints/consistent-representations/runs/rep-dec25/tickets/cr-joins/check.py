"""Tree shape, exact value, slot reuse and explicit self-product checks."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import isqrt, prod


@cache
def shapes(n):
    if n == 1:
        return (None,)
    return tuple((a, b) for k in range(1, n)
                 for a in shapes(k) for b in shapes(n - k))


def graph(tree):
    adj, leaves = {}, []

    def visit(t, parent=None):
        v = len(adj)
        adj[v] = []
        if parent is not None:
            adj[parent].append(v)
            adj[v].append(parent)
        if t is None:
            leaves.append(v)
        else:
            for child in t:
                visit(child, v)

    visit(tree)
    return adj, leaves


def matching(adj, reverse):
    """Check the proposed eligible matching on the evolving contracted tree."""
    sets = {v: set(ns) for v, ns in adj.items()}
    d = 0
    while len(sets) > 1:
        n = len(sets)
        eligible = [(v, w) for v in sets for w in sets[v]
                    if v < w and len(sets[v]) + len(sets[w]) <= 4]
        assert 4 * len(eligible) >= n
        into = {}
        for v, w in sorted(eligible, reverse=reverse):
            if v not in into and w not in into:
                into[v] = into[w] = v
        assert 10 * len(into) >= n
        assert all(v in into or w in into for v, w in eligible)
        target = defaultdict(set)
        for v in sets:
            x = into.get(v, v)
            target[x].update(into.get(y, y) for y in sets[v] if into.get(y, y) != x)
        assert all(len(target[x]) <= 2 for x in into.values())
        assert sum(map(len, target.values())) == 2 * (len(target)-1)
        assert 20 * len(target) <= 19 * n
        sets = target
        d += 1
    return d


def separate(adj):
    """For two boundary edges find a weighted median on their path."""
    def component(v, avoid, part):
        nodes, todo = {v}, [v]
        while todo:
            for y in adj[todo.pop()]:
                if y in part and y != avoid and y not in nodes:
                    nodes.add(y)
                    todo.append(y)
        return nodes

    def choose(part):
        boundary = sorted((v, w) for v in part for w in adj[v] if w not in part)
        assert len(boundary) <= 2
        for v in sorted(part):
            cuts = [(w, component(w, v, part)) for w in adj[v] if w in part]
            def inherited(c):
                return sum(i in c for i, _ in boundary)
            if any(inherited(c) > 1 for _, c in cuts):
                continue
            if any(2*len(c) > len(part) and (len(boundary) < 2 or inherited(c))
                   for _, c in cuts):
                continue
            assert sum(len(c) for _, c in cuts) == len(part)-1
            return (v, len(part), boundary,
                    [(w, choose(c)) for w, c in cuts])
        raise AssertionError("no separator")

    def depth(node):
        _, t, _, children = node
        assert all(2 * g[1] <= t for _, child in children for _, g in child[3])
        return 1 + max((depth(c) for _, c in children), default=0)

    root = choose(set(adj))
    d = depth(root)
    assert d <= 2*(len(adj)-1).bit_length()+1
    return root, d


def shape_check():
    count, md, sd = 0, 0, 0
    for n in range(2, 10):
        for t in shapes(n):
            adj, _ = graph(t)
            md = max(md, matching(adj, False), matching(adj, True))
            sd = max(sd, separate(adj)[1])
            count += 1
    print("ordered shapes, max matching rounds, max separator levels:", count, md, sd)

    def balanced(h):
        if h == 0:
            return None
        subtree = balanced(h-1)
        return subtree, subtree

    comb = None
    for _ in range(127):
        comb = None, comb
    for tree in (comb, balanced(7)):
        adj, _ = graph(tree)
        print("128 leaves, matching and separator depths:",
              matching(adj, False), separate(adj)[1])


# Represent a * sqrt(b) by (a,b). All operations are exact. In this
# compiler different nonsquare radicals can be overlaid only on disjoint cases.
# Check the latter invariant numerically over the entire Boolean domain.
zero, one = (Q(0), Q(1)), (Q(1), Q(1))


def mul(x, y):
    if not x[0] or not y[0]:
        return zero
    return x[0]*y[0], x[1]*y[1]


def root(q):
    assert q >= 0
    return (Q(1), q) if q else zero


def rational_value(a, b):
    c = Q(isqrt(b.numerator), isqrt(b.denominator))
    assert c*c == b
    return a*c


def add(terms):
    a, b = zero
    for c, d in terms:
        if c:
            if a and b != d:  # the final sum adds different rational squares
                a, b = rational_value(a, b) + rational_value(c, d), Q(1)
            else:
                a, b = a+c, d
    return (a, b) if a else zero


def square(x):
    return x[0]**2 * x[1]


# The only gates are unary tables, smooth weighted sums and disjoint
# binary products. Every explicit self-product has to use this same API.
class Circuit:
    def __init__(self, gauges):
        self.gates = []
        self.tables = {}
        self.splits = {}
        self.gauges = gauges
        self.pairs = {}
        self.products = {}

    def put(self, op, scope, args=(), data=()):
        self.gates.append((op, scope, args, data))
        return len(self.gates)-1

    def table(self, v, values):
        key = v, values
        if key not in self.tables:
            self.tables[key] = self.put('t', 1 << v, (), values)
        return self.tables[key]

    def combine(self, terms):
        args, weights = zip(*terms)
        scope = self.gates[args[0]][1]
        assert scope and all(self.gates[i][1] == scope for i in args)
        return self.put('s', scope, args, weights)

    def times(self, a, b):
        if (a, b) not in self.products:
            left, right = self.gates[a][1], self.gates[b][1]
            assert left and right and not left & right
            assert self.splits.setdefault(left | right, (left, right)) == (left, right)
            self.products[a, b] = self.put('p', left | right, (a, b))
        return self.products[a, b]

    def join(self, inputs):
        gate = inputs[-1]
        for x in reversed(inputs[:-1]):
            gate = self.times(x, gate)
        return gate

    def pair(self, a, b):
        if (a, b) in self.pairs:
            return self.pairs[a, b]
        s, left, x, u = self.gates[a]
        t, right, y, v = self.gates[b]
        assert left == right
        if s == 's':
            # Distribute one side at a time, even for two sums.
            out = self.combine([(self.pair(i, b), w) for i, w in zip(x, u)])
        elif t == 's':
            out = self.combine([(self.pair(a, j), w) for j, w in zip(y, v)])
        elif s == 'p':
            assert t == 'p'
            out = self.times(*(self.pair(i, j) for i, j in zip(x, y)))
        else:
            assert s == t == 't'
            out = self.table(left.bit_length()-1, tuple(map(mul, u, v)))
        self.pairs[a, b] = out
        return out

    def count(self, outputs):
        todo, seen, edges = list(outputs), set(), 0
        while todo:
            i = todo.pop()
            if i not in seen:
                seen.add(i)
                children = self.gates[i][2]
                edges += len(children)
                todo.extend(children)
        return edges

    def evaluate(self, bits):
        ans = []
        for op, scope, args, data in self.gates:
            if op == 't':
                x = data[bits[scope.bit_length()-1]]
            elif op == 's':
                x = add(mul(w, ans[i]) for i, w in zip(args, data))
            else:
                x = mul(ans[args[0]], ans[args[1]])
            ans.append(x)
        return ans


def grid(x, m):
    assert x >= 0
    if not x:
        return Q(0)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2)**k:
        k -= 1
    step = Q(2)**k / (4*m)
    f = (x//step)*step
    assert f <= x <= (1+Q(1, 4*m))*f
    return f


def leaf(graph, v, values, m):
    d = Q(1, 4*m)
    labels = [tuple(grid(x, m) for x in row) for row in values]
    ports = {}
    for label in sorted(set(labels)):
        def masked(fn):
            return graph.table(v, tuple(mul(fn(i), (graph.gauges[v][i], Q(1)))
                                        if f == label else zero for i, f in enumerate(labels)))
        rows = []
        for j, f in enumerate(label):
            def z(i):
                err = (values[i][j]/f-1)/d if f else Q(0)
                assert 0 <= err <= 1
                return err
            rows.append((masked(lambda i: (z(i), Q(1))),
                         [masked(lambda i: root(1-z(i)**2))]))
        ports[label] = masked(lambda _: one), rows
    return 1, ports


def assemble(graph, children, tensor, m, seen):
    # A port is (indicator, [(deviation, list of complement gates), ...]).
    # Children can supply either a pair or a triple of inputs.
    t = 1 + sum(c[0] for c in children)
    q = 1 + Q(1, 4*m)
    ds = [q**c[0] - 1 for c in children]
    d = q**t - 1
    assert d < 1
    cases = defaultdict(list)
    for labels in product(*(c[1] for c in children)):
        ports = [c[1][f] for c, f in zip(children, labels)]
        masks = [p[0] for p in ports]
        mask = graph.join(masks)
        out, rows = [], []
        for row in tensor:
            s, raw = Q(0), []
            for indices, coefficient in row.items():
                mass = coefficient * prod(f[j] for f, j in zip(labels, indices))
                if not mass:
                    continue
                s += mass
                for flags in product(range(2), repeat=len(labels)):
                    if any(flags):
                        v = mass * prod(delta for delta, bit in zip(ds, flags) if bit)
                        raw.append((v, indices, flags))
            f = grid(s, m)
            out.append(f)
            assert s + sum(v for v, _, _ in raw) == s*prod(1+e for e in ds)
            assert s*prod(1+e for e in ds) <= f*(1+d)
            # Weight, masked observation, masked product-complement slots.
            obs = []
            if s > f:
                obs.append(((s-f)/(f*d), mask, []))
            for v, indices, flags in raw:
                factors, slots = masks.copy(), []
                for a, bit in enumerate(flags):
                    if bit:
                        z, previous = ports[a][1][indices[a]]
                        for entry in previous:
                            slots.append(graph.join(factors[:a] + [entry] + factors[a+1:]))
                        factors[a] = z
                obs.append((v/(f*d), graph.join(factors), slots))
            rem = 1 - sum(w for w, _, _ in obs)
            assert rem >= 0
            z = graph.combine([(g, (w, Q(1))) for w, g, _ in obs] or [(mask, zero)])
            terms = []
            for w, g, slots in obs:
                terms.append(graph.combine([(g, root(w)), (z, (-Q(1), w))]))
                terms.extend(graph.combine([(h, root(w))]) for h in slots)
            if rem:
                terms.extend([graph.combine([(z, root(rem))]), graph.combine([(mask, root(rem))])])
            rows.append((z, terms))
        cases[tuple(out)].append((mask, rows))

    outputs = {}
    for label, block in cases.items():
        seen.append(len(block))
        mask = graph.combine([(p[0], one) for p in block])
        rows = []
        for j in range(len(label)):
            z = graph.combine([(p[1][j][0], one) for p in block])
            lists = [p[1][j][1] for p in block]
            terms = [graph.combine([(a[i], one) for a in lists if len(a) > i])
                     for i in range(max(map(len, lists)))]
            rows.append((z, terms))
        outputs[label] = mask, rows
    return t, outputs


def run(name, data, H, G):
    # H and G are trivalent tensors joined via an identity matrix at
    # the original root. Contract the identity into G first. Split
    # H against two leaves and the G side, producing a ternary join.
    m = 7
    gauges = [(Q(2)**512, Q(2)**(-512))] + [(Q(1), Q(1))]*3
    graph = Circuit(gauges)
    seen = []
    x, y, z, w = [leaf(graph, v, rows, m) for v, rows in enumerate(data)]
    side = assemble(graph, [z, w], G, m, seen)
    t, results = assemble(graph, [x, y, side], [H], m, seen)
    assert t == 6  # one unobserved identity has already been suppressed
    d = (1+Q(1, 4*m))**t - 1
    outputs = defaultdict(list)
    for (f,), (indicator, ((u, slots),)) in results.items():
        if f:
            outputs[0].append((indicator, root(f*(1-d))))
            outputs[1].extend([(indicator, root(f*d/2)), (u, root(f*d/2))])
            for i, slot in enumerate(slots, start=2):
                outputs[i].append((slot, root(f*d/2)))
    amplitudes = [graph.combine(parts) for parts in outputs.values()]
    if not amplitudes:
        amplitudes = [graph.combine([(next(iter(results.values()))[0], zero)])]
    squares = [graph.pair(a, a) for a in amplitudes]
    total = graph.combine([(s, one) for s in squares])
    assert graph.gates[total][1] == 15
    separate_edges = len(squares) + sum(graph.count([s]) for s in squares)
    zeroes = 0
    for bits in product(range(2), repeat=4):
        # Sum over the five free hidden indices after applying root equality.
        A, B, C, D = [row[b] for row, b in zip(data, bits)]
        p = sum(A[i]*B[j]*C[l]*D[h]*H.get((i, j, k), 0)*G[k].get((l, h), 0)
                for i, j, k, l, h in product(range(len(A)), repeat=5))
        p *= prod(g[b]**2 for g, b in zip(gauges, bits))
        zeroes += (p == 0)
        ans = graph.evaluate(bits)
        for a, s in zip(amplitudes, squares):
            # Both the materialized square and the reference are nonnegative.
            assert rational_value(*ans[s]) == square(ans[a])
        assert rational_value(*ans[total]) == p
        assert sum(square(ans[a]) for a in amplitudes) == p
    print(name, "zeros, max overlay, squares, amplitude/compiled/separate edges:",
          zeroes, max(seen), len(squares), graph.count(amplitudes),
          graph.count([total]), separate_edges, flush=True)
    return zeroes, max(seen)


def examples():
    # In the dense pair, the two close positive values share a grid cell.
    # Bit-dependent factors are restored only at unary tables.
    a, b = Q(61, 64), Q(123, 128)
    q, o = Q(1), Q(0)
    dense = ((q, a), (q, b))
    flip = ((q, a), (b, q))
    hard = ((q, o), (o, q))
    H = {(i, j, i ^ j): q for i, j in product(range(2), repeat=2)}
    G = [{(i, j): q for i, j in product(range(2), repeat=2) if (i ^ j) == k}
         for k in range(2)]
    zeros, overlap = run("varying", [dense, flip, flip, dense], H, G)
    assert not zeros and overlap >= 2
    zeros, overlap = run("parity", [hard]*4, H, G)
    assert zeros == 8 and overlap >= 2
    gaps = ((o, o), (q, Q(1, 2**256)))
    zeros, _ = run("gaps", [gaps, hard, dense, hard], H, G)
    assert zeros == 8
    zeros, _ = run("bond one", [((q,), (q,))]*4, {(0, 0, 0): q}, [{(0, 0): q}])
    assert zeros == 0
    zeros, _ = run("empty", [hard]*4, {}, G)
    assert zeros == 16
    equal = {(k, k, k): q for k in range(3)}
    diagonal = [{(k, k): q} for k in range(3)]
    trit = ((q, a, b), (q, b, a))
    zeros, _ = run("three states", [trit]*4, equal, diagonal)
    assert zeros == 0


if __name__ == "__main__":
    shape_check()
    examples()
