"""Finite controls for Window.lean and proof.md. Python 3, no packages."""
from itertools import product
from math import comb


def splits(n, g):
    """Each union is split exactly once until it consists of g singletons."""
    bins = [tuple(range(i*n//g, (i+1)*n//g)) for i in range(g)]
    steps = []
    while len(bins) < n:
        big = max(bins, key=len)
        bins.remove(big)
        half = len(big)//2
        halves = big[:half], big[half:]
        bins.extend(halves)
        steps.append((big, halves))
    return steps


def graph(n, g, late):
    root = tuple(range(n))
    frontier = [tuple(range(i*n//g, (i+1)*n//g)) for i in range(g)]
    active = {root}
    edges, source = {}, {}
    for big, halves in splits(n, g):
        for u in sorted(active):
            if big[0] not in u:
                continue
            active.remove(u)
            # Determine the other bins from their current partition.
            bins = [b for b in frontier if b[0] in u and b != big] + list(halves)
            assert len(bins) == g+1 and sorted(sum(bins, ())) == list(u)
            edges[u] = []
            for b in bins:
                v = tuple(i for i in u if i not in b)
                edges[u].append((b, v))
                active.add(v)
                if late or v not in source:
                    source[v] = (u, b)
        frontier.remove(big)
        frontier.extend(halves)
    assert len(edges) == comb(n-1, g) and len(active) == comb(n, g)
    assert all(len(u) == g for u in active)
    assert set(source) == (active | set(edges)) - {root}
    return root, edges, source, active


class Gates:
    """One bit per input word in every wire. No complement except inv()."""
    def __init__(self, words):
        self.one = (1 << words)-1
        self.binary = self.nots = 0

    def both(self, a, b):
        self.binary += 1
        return a & b

    def either(self, a, b):
        self.binary += 1
        return a | b

    def inv(self, a):
        self.nots += 1
        return a ^ self.one

    def any(self, xs):
        out = 0
        for x in xs:
            out = self.either(out, x)
        return out

    def all(self, xs):
        out = self.one
        for x in xs:
            out = self.both(out, x)
        return out

    def count(self, xs):
        out = [self.one]
        for x in xs:
            out = [self.one] + [self.either(a, self.both(b, x))
                                for a, b in zip(out[1:] + [0], out)]
        return out

    def selector(self, totals, width):
        k = (len(totals) + width-1)//width
        depth = (k-1).bit_length()
        flags = [self.one]
        for level in range(depth):
            stride = width << (depth-level-1)
            bit = self.any(self.both(f, totals[(2*i+1)*stride])
                           for i, f in enumerate(flags) if (2*i+1)*stride < len(totals))
            low = self.inv(bit)
            flags = [self.both(f, z) for f in flags for z in (low, bit)]
        assert self.nots == depth and not any(flags[k:])
        return flags[:k]


def check(dims, g, late=False):
    # One raw bit for each local vector. In two dimensions three points
    # generate the whole plane. Enumerate every raw word including empty lists.
    n, d = len(dims), sum(dims)
    total = sum(1 << r for r in dims)
    words = 1 << total
    c = Gates(words)
    raw = [(c.one // ((1 << (2 << j))-1)) * (((1 << (1 << j))-1) << (1 << j))
           for j in range(total)]
    local, units = [], []
    for r in dims:
        block, raw = raw[:1 << r], raw[1 << r:]
        count = c.count(block)
        local.append([c.either(b, count[3]) for b in block] if r == 2 else block)
        units.append(count[2:r+2])
    live = c.all(c.any(b) for b in local)
    total_rank = c.count(sum(units, []))
    flags = c.selector(total_rank, g+1)
    # A fixed affine relation, with local group coordinates kept separate.
    def legal(x):
        val = sum(z << sum(dims[:i]) for i, z in enumerate(x))
        return all(((val & mask).bit_count() & 1) == rhs
                   for mask, rhs in ((0b11101011, 1), (0b10111110, 0), (0b1101101, 1)))

    def assignments(u):
        return product(*(range(1 << dims[i]) for i in u))

    root, edges, source, leaves = graph(n, g, late)
    ref = 0
    for x in assignments(root):
        if legal(x):
            good = c.one
            for i, z in enumerate(x):
                good &= local[i][z]
            ref |= good

    def cap(u):
        return sum(dims[i] for i in u)

    def realize(u, x):
        return c.all(local[i][z] for i, z in zip(u, x))

    # For this finite gate test the signed residual relation is stored as a
    # full truth table, avoiding any linear algebra implementation assumptions.
    def pair(a, b, op):
        return (c.both(a[0], b[0]), c.either(a[1], b[1])) if op == 'and' else (
            c.either(a[0], b[0]), c.both(a[1], b[1]))

    rel0 = {x: (c.one if legal(x) else 0, 0 if legal(x) else c.one) for x in assignments(root)}
    weight = {}
    for _, b in source.values():
        if b not in weight:
            weight[b] = c.count(sum((units[i] for i in b), []))
    ans = []
    for offset in range(g+1):
        starts = {j*(g+1)+offset: f for j, f in enumerate(flags) if j*(g+1)+offset <= d}
        a = {root: [c.any(f for j, f in starts.items() if j <= t) for t in range(d+1)]}
        rel = {root: [rel0]*(d+1)}
        for u in sorted(source, key=len, reverse=True):
            p, b = source[u]
            # Certify absence on the matched bin rank by counting the
            # maximum local dimension still witnessed without the point.
            neg = {}
            for i in b:
                rest = sum((units[k] for k in b if k != i), [])
                for z in range(len(local[i])):
                    # Singleton or pair missing z generates an affine set
                    # avoiding z in dimensions one or two.
                    others = [r for j, r in enumerate(local[i]) if j != z]
                    k = c.count(others)
                    neg[i, z] = [c.both(k[1], t) for t in
                                 c.count(rest + ([k[2]] if dims[i] == 2 else []))]
            a[u], rel[u] = [], []
            for t in range(cap(u)+1):
                ok = [c.both(a[p][t+j], weight[b][j]) for j in range(cap(b)+1)]
                a[u].append(c.any(ok))
                table = {}
                for x in assignments(u):
                    result = [0, 0]
                    for j, guard in enumerate(ok):
                        value = (0, c.one)
                        for y in assignments(b):
                            fixed = dict(zip(u+b, x+y))
                            term = rel[p][t+j][tuple(fixed[i] for i in p)]
                            for i, z in zip(b, y):
                                row = neg[i, z]
                                term = pair(term, (local[i][z], row[j] if j < len(row) else 0), 'and')
                            value = pair(value, term, 'or')
                        for k in (0, 1):
                            result[k] = c.either(result[k], c.both(guard, value[k]))
                    table[x] = result
                rel[u].append(table)
                # Independent diagnostic, outside the gate construction.
                ext = tuple(i for i in root if i not in u)
                counts = c.count(sum((units[i] for i in ext), []))
                exact = live & c.any(f & counts[j-t] & ~(counts+[0])[j-t+1]
                                     for j, f in starts.items() if 0 <= j-t < len(counts))
                for pos, opposite in table.values():
                    assert (pos ^ opposite) & exact == exact
        out = {u: [c.any(c.both(realize(u, x), data[x][0]) for x in assignments(u))
                   for data in rel[u]] for u in leaves}
        for u in reversed(edges):
            out[u] = []
            for t in range(cap(u)+1):
                items = []
                for b, v in edges[u]:
                    seen = 0
                    for j in reversed(range(min(t, cap(b))+1)):
                        if t-j <= cap(v):
                            seen = c.either(seen, c.both(weight[b][j], out[v][t-j]))
                        items.append(seen)
                count = c.count(items)
                out[u].append(count[t+g+1] if t+g+1 < len(count) else 0)
        for j, f in starts.items():
            ans.append(c.all([f, total_rank[j], out[root][j]]))
    final = c.both(live, c.any(ans))
    assert final == ref and 0 < ref < c.one
    print(dims, g, late, words, ref.bit_count(), c.nots, len(leaves))


if __name__ == '__main__':
    for sizes, gap in [((1,)*6, 1), ((1,)*6, 2), ((2, 1, 1, 2, 1), 2),
                       ((2, 1, 1, 1, 1, 1), 3), ((1,)*7, 5), ((1,)*8, 7)]:
        for last in (False, True):
            check(sizes, gap, last)
