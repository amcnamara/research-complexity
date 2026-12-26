"""Exact arithmetic replay for scale.md. Run python3 -B scale.py."""
from fractions import Fraction as F
from itertools import product
from math import ceil, prod


def mv(a, x):
    return tuple(sum(c*y for c, y in zip(row, x, strict=True)) for row in a)


def tr(a):
    return tuple(zip(*a))


def pair(c, a, d, b):
    return tuple(tuple(c*u+d*v for u, v in zip(x, y)) for x, y in zip(a, b))


def round_dir(a, x, grid):
    y = mv(a, x)
    m = max(y)
    label = tuple(F(ceil(grid*v/m), grid) for v in y)
    for v, w in zip(y, label):
        assert v <= w*m <= (1+F(9, grid))*v
    return m, label


def weighted(w, left, right):
    return tuple(tuple(right[i]*s*left[j] for j, s in enumerate(row))
                 for i, row in enumerate(w))


def total(w):
    return sum(map(sum, w))


def coordinate(r, i):
    return r[0][i], r[1][i]


def sumrow(ab, i):
    return sum(ab[0][i]), sum(ab[1][i])


def orientation(pairs, grid):
    a = prod(x for x, y in pairs)
    b = prod(y for x, y in pairs)
    return (int(b > a), F(ceil(grid*min(a, b)/max(a, b)), grid))


class Stretch:
    """The graph for a fixed interval, output label and orientation.

    mode 'votes' stores the number of ones. The final bit breaks ties.
    mode 'trie' uses the exact local word for small controls.
    mode 'split' uses a single selected product.
    """
    def __init__(self, sites, bits, grid, mode, choice=None):
        n = len(bits)
        self.edges = [dict() for _ in bits]
        self.path = None
        self.mode = mode
        labels = set()
        selected = tuple(s[b] for s, b in zip(sites, bits))
        if mode == 'split':
            self.flip, self.up = choice, F(0)
        else:
            self.flip, self.up = orientation(selected, grid)
        for word in product(range(2), repeat=n):
            raw = tuple(s[b] for s, b in zip(sites, word))
            if mode == 'votes':
                sign = 2*sum(word)-n
                flip = int(sign < 0 or (sign == 0 and word[-1] == 0))
                assert orientation(raw, grid) == (flip, F(1, grid))
            if mode != 'split' and orientation(raw, grid) != (self.flip, self.up):
                continue
            path = []
            for i, b in enumerate(word):
                if mode == 'votes':
                    u = sum(word[:i])
                    v = u+b if i+1 < n else -1
                elif mode == 'split':
                    u = v = 0
                else:
                    u, v = word[:i], word[:i+1]
                a, c = raw[i]
                if self.flip:
                    a, c = c, a
                edge = (u, b, v)
                self.edges[i][edge] = a, c
                path.append(edge)
            if word == bits:
                self.path = path
            labels.add(word)
        # Independently check that merging the vertices adds no new words
        # or accepting runs in this small graph.
        assert self.path
        start = self.path[0][0]
        for word in product(range(2), repeat=n):
            counts = {start: 1}
            for b, edges in zip(word, self.edges):
                nxt = {}
                for u, bit, v in edges:
                    if bit == b:
                        nxt[v] = nxt.get(v, 0) + counts.get(u, 0)
                counts = nxt
            assert sum(counts.values()) == int(word in labels)
        self.local = [layer[e] for layer, e in zip(self.edges, self.path)]
        self.H = prod(r[0] for r in self.local)
        self.L = prod(r[1] for r in self.local)

    def price(self, c, d):
        """Sum squares of the separate local square roots of c H+d L."""
        if c >= 0 and d >= 0:
            return c*self.H+d*self.L
        rev = c < 0
        a, b = (d, -c) if rev else (c, -d)
        assert a > 0 and b > 0
        # Reverse scan over the whole fixed label class, not the current word.
        next_price = {v: F(1) for u, bit, v in self.edges[-1]}
        values = []
        for layer, path_edge in reversed(list(zip(self.edges, self.path))):
            prices = {}
            for edge, pair0 in layer.items():
                u, _, v = edge
                h, l = pair0[::-1] if rev else pair0
                prices[u] = max(prices.get(u, 0), l*next_price[v]/h)
            u, _, v = path_edge
            h, l = layer[path_edge][::-1] if rev else layer[path_edge]
            values.append((h, l, h*prices[u]-l*next_price[v]))
            next_price = prices
        values.reverse()
        hprod = prod(h for h, l, gap in values)
        pieces = [(a-b*next_price[self.path[0][0]])*hprod]
        prefix = F(1)
        for h, l, gap in values:
            hprod /= h
            pieces.append(b*prefix*gap*hprod)
            prefix *= l
        assert min(pieces) >= 0 and sum(pieces) == c*self.H+d*self.L
        return sum(pieces)


def run(blocks, grid):
    B = ((2, 1), (1, 3))
    h = len(blocks)
    p, q = [(F(1),)], [None]*h+[(F(1),)]
    for i, block in enumerate(blocks):
        def outer(k):
            left = B[k] if i else (1,)
            right = B[k] if i+1 < h else (1,)
            return tuple(tuple(l*r for l in left) for r in right)
        block.A = outer(block.flip)
        block.C = outer(1-block.flip)
        if block.mode == 'split':
            block.C = pair(0, block.A, 0, block.C)
        block.estimate = pair(1, block.A, block.up, block.C)
        block.u, label = round_dir(block.estimate, p[-1], grid)
        p.append(label)
    for i in reversed(range(h)):
        block = blocks[i]
        block.v, q[i] = round_dir(tr(block.estimate), q[i+1], grid)
    forward = [F(1)]
    for b in blocks:
        forward.append(forward[-1]*b.u*b.H)
    back = [None]*h+[F(1)]
    for i in reversed(range(h)):
        back[i] = back[i+1]*blocks[i].v*blocks[i].H
    exact = scaled = (F(1),)
    squared = F(0)
    for t, block in enumerate(blocks, 1):
        u, v, H, L = block.u, block.v, block.H, block.L
        transfer = pair(H, block.A, L, block.C)
        exact = mv(transfer, exact)
        x = tuple(z/f for z, f in zip(scaled, p[t-1]))
        scaled = mv(pair(1/u, block.A, L/(H*u), block.C), scaled)
        assert exact == tuple(forward[t]*z for z in scaled)
        y = tuple(z/f for z, f in zip(scaled, p[t]))
        left, right = p[t-1], q[t]
        w = tuple(weighted(table, left, right) for table in (block.A, block.C))
        m = tuple(u*f*b for f, b in zip(p[t], right))
        old = tuple(v*f*b for f, b in zip(left, q[t-1]))
        cost = block.price
        new_energy = cost(F(t-h, h)*sum(m)-F(t-1, h)*sum(old)+total(w[0]),
                          total(w[1]))
        for i, yi in enumerate(y):
            a, b = sumrow(w, i)
            new_energy += cost(m[i]-a, -b)*yi**2
            for j, xj in enumerate(x):
                new_energy += cost(w[0][i][j], w[1][i][j])*(xj-yi)**2
        for j, xj in enumerate(x):
            a, b = sumrow(tuple(map(tr, w)), j)
            new_energy += cost(old[j]-a, -b)*(1-xj)**2
        squared += forward[t-1]*back[t]*new_energy
    squared = (squared+forward[-1]*scaled[0]**2)/2
    assert squared == exact[0]
    return squared/5**(h-1)


def check(sites, mode):
    n = len(sites)
    grid = 128*n
    cache = {}
    expansions = 0
    for word in product(range(2), repeat=2*n-1):
        data = word[::2]
        switches = word[1::2]
        p, q = F(1), F(1)
        intervals = []
        start = 0
        for i, bit in enumerate(data):
            a, b = sites[i][bit]
            p *= a
            q *= b
            if i == n-1 or switches[i]:
                intervals.append((start, i+1))
                start = i+1
                if i != n-1:
                    p, q = p+q, p+2*q
        # In mixed mode, force a path expansion on all long stretches.
        kinds = [('split' if r-l >= 2 else 'trie') if mode == 'mixed'
                 else mode for l, r in intervals]
        full = F(0)
        for hard in product(range(2), repeat=kinds.count('split')):
            expansions += 1
            it = iter(hard)
            blocks = []
            for (l, r), kind in zip(intervals, kinds):
                bits = data[l:r]
                choice = next(it) if kind == 'split' else None
                key = (l, r, bits, kind, choice)
                if key not in cache:
                    cache[key] = Stretch(sites[l:r], bits, grid, kind, choice)
                blocks.append(cache[key])
            full += run(blocks, grid)
        assert full == p+q
    print(mode, 2**(2*n-1), "words,", expansions, "branches,", len(cache), "cached stretches")


if __name__ == '__main__':
    count = 5
    sites = [((F(1+i, 7), F(3, 2+i)), (F(5, i+2), F(2*i+1, 4)))
             for i in range(count)]
    sites[0] = tuple((a*4, b*11) for a, b in sites[0])
    sites[-1] = tuple((a/8, b*19) for a, b in sites[-1])
    check(sites, 'trie')
    check(sites, 'mixed')
    big = [F(1024**(2**count+2**i)) for i in range(count)]
    check([((F(1), w), (w, F(1))) for w in big], 'votes')
