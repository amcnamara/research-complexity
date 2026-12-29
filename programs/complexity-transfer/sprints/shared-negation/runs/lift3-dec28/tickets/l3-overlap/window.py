"""Physical counts and packed truth tables for the width-eight application.

Each group in the small tests has one or two boundary coordinates. Inputs
are list flags, so the host's port-to-list price X is outside this check.
"""
from itertools import combinations, product
from math import comb
from random import Random


class Gates:
    def __init__(self, size):
        self.one = (1 << size)-1
        self.binary = self.unary = 0
        self.yes, self.no = (self.one, 0), (0, self.one)

    def both(self, a, b):
        self.binary += 1
        return a & b

    def either(self, a, b):
        self.binary += 1
        return a | b

    def inv(self, x):
        self.unary += 1
        return self.one ^ x

    def some(self, xs):
        it = iter(xs)
        y = next(it)
        for v in it:
            y = self.either(y, v)
        return y

    def every(self, xs):
        it = iter(xs)
        y = next(it)
        for v in it:
            y = self.both(y, v)
        return y

    def counts(self, xs):
        row = [self.one] + [0]*len(xs)
        for bit in xs:
            row = [self.one] + [self.either(t, self.both(bit, u))
                                for t, u in zip(row[1:], row)]
        return row

    def meet(self, x, y):
        return self.both(x[0], y[0]), self.either(x[1], y[1])

    def join(self, x, y):
        return self.either(x[0], y[0]), self.both(x[1], y[1])

    def parity(self, x, y):
        a, b = x
        c, d = y
        return (self.either(self.both(a, d), self.both(b, c)),
                self.either(self.both(a, c), self.both(b, d)))

    def eliminate(self, rows, order, remove):
        m = len(order)
        pivots = [[self.no]*m for _ in order]
        for old in rows:
            x = [old[j] for j in order]
            for j, y in enumerate(pivots):
                take = self.meet(x[j], y[j][::-1])
                use = self.meet(x[j], y[j])
                pivots[j] = [self.join(self.meet(take, a), self.meet(take[::-1], b))
                             for a, b in zip(x, y)]
                x = [self.meet(take[::-1], self.parity(a, self.meet(use, b)))
                     for a, b in zip(x, y)]
        return [row[remove:] for row in pivots[remove:]]

    def terminal(self, rows, member):
        # Add one coordinate to a previous dot product. Include the RHS
        # at assignment zero. Every pivot slot, even contradiction, is paid.
        valid = member.copy()
        for row in rows:
            dots = [row[-1]]
            for bit in row[:-1]:
                dots += [self.parity(x, bit) for x in dots]
            valid = [self.both(a, pair[1]) for a, pair in zip(valid, dots)]
        return self.some(valid)


def unions(n):
    """Split a largest bin. Keep one incoming edge per nonroot union."""
    root = tuple(range(n))
    parts = [root[i*n//7:(i+1)*n//7] for i in range(7)]
    nodes, source = {}, {}
    while len(parts) < n:
        block = max(parts, key=len)
        parts.remove(block)
        halves = [block[:len(block)//2], block[len(block)//2:]]
        for other in combinations(parts, 6):
            bins = list(other) + halves
            u = tuple(sorted(sum(bins, ())))
            assert u not in nodes
            nodes[u] = []
            for b in bins:
                v = tuple(i for i in u if i not in b)
                nodes[u].append((b, v))
                source.setdefault(v, (u, b))
        parts.extend(halves)
    leaves = set(combinations(root, 7))
    assert len(nodes) == comb(n-1, 7)
    assert set(source) == (leaves | set(nodes)) - {root}
    return root, nodes, source, leaves


def selector(g, comparisons):
    depth = len(comparisons).bit_length()
    flags = [g.one]
    for level in range(depth):
        stride = 1 << (depth-level-1)
        y = g.some(g.both(f, comparisons[t-1] if t <= len(comparisons) else 0)
                   for i, f in enumerate(flags) for t in [(2*i+1)*stride])
        lo = g.inv(y)
        flags = [g.both(f, bit) for f in flags for bit in (lo, y)]
    assert not any(flags[len(comparisons)+1:])
    return flags[:len(comparisons)+1]


def plan(d, joins, moving=False):
    """Return transport bases, actual cut ranks and release ranks.
    The moving triple uses marker instead of the threshold -1.
    """
    B = 2*((d+2)//8)+1
    a = [i*(d-1)//B for i in range(B+1)]
    out = []
    j = 0
    if moving:
        assert joins
        out.extend([(0, 0, (a[1], -1)), (a[1], a[2], (d+1, a[2]))])
        joins -= 1
        j = 3
    while j < B:
        pair = joins > 0
        ends = [d+1, d+1]
        if pair:
            ends[j % 2] = a[j+1]
            joins -= 1
        else:
            ends[1-j % 2] = 0
        out.append((a[j], a[j], tuple(ends)))
        j += 1+pair
    assert not joins
    return a, out


def front(g, r, layout, moving, z):
    tests = [r[c] for _, c, _ in layout[1:]]
    if moving:
        tests[0] = g.either(tests[0], g.both(z, r[layout[1][0]]))
    flags = selector(g, tests)
    release = [g.some(g.both(f, z if ends[i] < 0 else r[ends[i]])
                      for f, (_, _, ends) in zip(flags, layout)) for i in (0, 1)]
    return flags, release


def local(g, dims, raw):
    # For dimensions 1 and 2 every set of j+1 distinct points, 1<=j<=d,
    # is affinely independent.
    def unit(xs, dim):
        return [g.some(g.every(c) for c in combinations(xs, j+1))
                for j in range(1, dim+1)]

    h, membership, units, exists = [], [], [], []
    for dim, xs in zip(dims, raw):
        units.append(unit(xs, dim))
        exists.append(g.some(xs))
        planes = []
        for a in range(1, 1 << dim):
            for b in (0, 1):
                outside = [((x & a).bit_count() % 2) != b for x in range(len(xs))]
                q = g.some(v for v, out in zip(xs, outside) if out)
                planes.append((a, b, outside, q))
        s = [g.every(q for _, _, out, q in planes if out[x]) for x in range(len(xs))]
        membership.append(s)
        h.append([])
        for a, b, outside, q in planes:
            clipped = [v if not out else 0 for out, v in zip(outside, s)]
            h[-1].append((a, b, q, g.some(clipped), unit(clipped, dim)))
    return g.every(exists), membership, units, h


def inputs(dims, size):
    bits = sum(1 << d for d in dims)
    if size == 1 << bits:
        one = (1 << size)-1
        cols = [(one//((1 << (2 << i))-1))*(((1 << (1 << i))-1) << (1 << i))
                for i in range(bits)]
    else:
        rng = Random(352)
        cols = [rng.getrandbits(size) for _ in range(bits)]
    result = []
    for d in dims:
        result.append(cols[:1 << d])
        cols = cols[1 << d:]
    return result


def run(dims, size, joins, moving):
    d, n = sum(dims), len(dims)
    assert d % 2 == 0
    g = Gates(size)
    raw = inputs(dims, size)
    live, points, units, planes = local(g, dims, raw)
    rank = g.counts(sum(units, []))
    root, nodes, source, leaves = unions(n)
    cap = lambda u: sum(dims[i] for i in u)
    unit = lambda u: sum((units[i] for i in u), [])
    # Equal addresses on paired coordinates. The assigned pairs are
    # separated in the order, to include genuine crossing constraints.
    initial = [[g.yes if j == i or j == i+d//2 else g.no for j in range(d+1)]
               for i in range(d//2)]
    initial += [[g.no]*(d+1) for _ in range(d+1-len(initial))]
    expected = 0
    for half in range(1 << (d//2)):
        val = half | (half << (d//2))
        ok = g.one
        for i, dim in enumerate(dims):
            ok &= points[i][val % (1 << dim)]
            val >>= dim
        expected |= ok

    # Price from the independent expressions in price.md. No port builder.
    local_cost = 2*d*d+n-1
    for r in dims:
        h = 2*((1 << r)-1)
        m = (1 << r)-1 + sum((j+1)*comb(1 << r, j+1)-1 for j in range(1, r+1))
        local_cost += (h+1)*m + h*((1 << (r-1))-1) + (1 << r)*((1 << r)-2)
    assert g.binary == local_cost

    shared, once = local_cost, 0
    weight, tests = {}, {}
    for u, links in nodes.items():
        m = cap(u)+1
        once += m*(2*cap(u)+8+2*(cap(u)+8)**2)
        for b, v in links:
            weight[u, b] = g.counts(unit(b))
            shared += 2*cap(b)**2
            if source[v] != (u, b):
                continue
            tests[v] = []
            for i in b:
                others = unit(tuple(j for j in b if j != i))
                for a, rhs, q, exists, clipped in planes[i]:
                    pos = sum(dims[j] for j in u if j < i)
                    mask = (a << pos) + (rhs << cap(u))
                    neg = [g.both(exists, val) for val in g.counts(others+clipped)]
                    tests[v].append((mask, q, neg))
            h, l = len(tests[v]), cap(b)+1
            shared += h*(2*cap(b)**2+l)
            once += (cap(v)+1)*((1+2*m*m+h)*(2*l-1)+(m+h)*m*(4+16*m))

    member = {}
    for u in leaves:
        coords = cap(u)
        m, length = coords+1, 1 << coords
        shared += 6*length
        once += m*(6*m*(length-1)+m*length+length-1)
        member[u] = []
        for x in range(length):
            vals = []
            for i in u:
                vals.append(points[i][x % (1 << dims[i])])
                x >>= dims[i]
            member[u].append(g.every(vals))
    assert g.binary == shared

    a, layout = plan(d, joins, moving)
    k = len(layout)
    depth = (k-1).bit_length()
    z = raw[0][0]
    flags, releases = front(g, rank+[0], layout, moving, z)
    select = 4*((1 << depth)-1) + 2*int(moving) + 2*(2*k-1)
    assert g.unary == depth and g.binary+g.unary == shared+select
    terms = []
    for offset in range(8):
        starts = [base+offset for base, _, _ in layout]
        prefix = [flags[0]]
        for f in flags[1:]:
            prefix.append(g.either(prefix[-1], f))
        guard = {root: [next((prefix[j] for j in reversed(range(k)) if starts[j] <= t), 0)
                        for t in range(d+1)]}
        data = {root: [initial]*(d+1)}
        before = g.binary
        for v in sorted(source, key=len, reverse=True):
            u, b = source[v]
            m, l = cap(u)+1, cap(b)+1
            order = [j for first in (True, False) for i in u if (i in b) == first
                     for j in range(cap(tuple(x for x in u if x < i)),
                                    cap(tuple(x for x in u if x <= i)))] + [m-1]
            data[v], guard[v] = [], []
            for t in range(cap(v)+1):
                choices = [g.both(guard[u][t+j], wt) for j, wt in enumerate(weight[u, b])]
                guard[v].append(g.some(choices))

                def pick(values):
                    return g.some(g.both(f, y) for f, y in zip(choices, values, strict=True))

                rows = [[tuple(pick(data[u][t+j][i][h][s] for j in range(l)) for s in (0, 1))
                         for h in range(m)] for i in range(m)]
                for mask, q, neg in tests[v]:
                    pair = (pick(neg), q)
                    rows.append([pair if mask >> i & 1 else g.no for i in range(m)])
                data[v].append(g.eliminate(rows, order, l-1))
        out = {u: [g.terminal(eq, member[u]) for eq in data[u]] for u in leaves}
        for u in reversed(nodes):
            out[u] = []
            for t in range(cap(u)+1):
                scores = []
                for b, v in nodes[u]:
                    checks = [g.both(w, out[v][t-j] if 0 <= t-j <= cap(v) else 0)
                              for j, w in enumerate(weight[u, b])]
                    for j in reversed(range(len(checks)-1)):
                        checks[j] = g.either(checks[j], checks[j+1])
                    scores += checks
                out[u].append(g.counts(scores)[t+8])
        assert g.binary-before == once
        terms.extend(g.both(f, g.both(rank[t], out[root][t]))
                     for t, f in zip(starts, flags) if t < d-1)

    hits = sum(min(8, d-1-c) for c, _, _ in layout)
    assert len(terms) == hits
    base = g.some([rank[d-1]]+terms)
    pair = [g.both(live, g.either(base, signal)) for signal in releases]
    assert g.both(*pair) == expected
    assert 0 < expected < g.one
    for j, (lo, hi) in enumerate(zip(a, a[1:])):
        failures = rank[lo] & ~rank[hi] & live & ~expected
        assert not pair[j % 2] & failures
        if moving and j < 3:
            mask = [~z, z, 0][j]
        else:
            mask = g.one if int(moving) <= j < 2*joins and j % 2 == int(moving) else 0
        assert (pair[1-j % 2] ^ ~mask) & failures == 0
    exact = shared+select+8*(once+k-1)+3*hits+5
    assert exact == g.binary+g.unary
    print(f"dims={dims}, words={size}, moving={moving}, slots={hits}, "
          f"terminals={len(leaves)}, gates={exact}, NOTs={depth}")


if __name__ == "__main__":
    run((1,)*8, 65536, 1, False)
    run((2,)+(1,)*8, 256, 1, True)
