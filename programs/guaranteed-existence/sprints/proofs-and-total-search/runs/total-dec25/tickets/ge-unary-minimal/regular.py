"""Finite certificates for minimality, projection and regularization.

All clauses are tuples of signed literals describing violations.
"""
from collections import Counter, defaultdict
from itertools import product

from guard import Guard, cube, poly, setbits, signs

OFF = ('0100', '0010', '0001', '0000', '1011', '1010')


def val(word, x):
    return word[abs(x)] == (x > 0)


def bad(word, q):
    return all(val(word, x) for x in q)


def initial(host):
    """A depth-three partition, with either shared or distinct questions."""
    return [(a, b, c) for a in signs(1) for b in signs(2 if host or a > 0 else 3)
            for c in signs(3 if host else 4+2*(a < 0)+(b < 0))]


def split_test():
    g = Guard(initial(True))
    extra = g.N
    groups = {}
    fixed = {abs(x): x > 0 for x in g.default}
    proj = {x: (lambda w, x=x: val(w, x)) for x in range(1, g.n+1)}
    for x, value in fixed.items():
        proj[x] = lambda _, value=value: value
    for key, v in g.sources.items():
        q = sorted(v, key=abs)
        if len(q) == 2:
            extra += 1
            groups[key] = ([(z, *q) for z in signs(extra)], [extra])
            proj[extra] = lambda _: True
        elif len(q) == 3:
            groups[key] = ([tuple(q)], [])
        else:
            if key[0] == 'main':
                x, y, z = g.raw[key[1]]
                q = [x, g.a, g.gs[key[1]], y, z]
            blocks = [q[:2], *[[x] for x in q[2:-2]], q[-2:]]
            aux = list(range(extra+1, extra+len(blocks)))
            extra += len(aux)
            triples = [(*(aux[i-1:i] if i else ()), *block, *([-aux[i]] if i < len(aux) else []))
                       for i, block in enumerate(blocks)]
            groups[key] = triples, aux
            if key[0] == 'main':
                for t in aux:
                    proj[t] = lambda w, u=q[0]: val(w, u)
            else:
                k = next(i for i, block in enumerate(blocks)
                         if any(abs(x) in fixed and not val(fixed, x) for x in block))
                for i, t in enumerate(aux):
                    proj[t] = lambda w, b=(i < k): b
    triples = [r for s, _ in groups.values() for r in s]
    assert all(len(set(map(abs, p))) == len(p) == 3 for p in triples)
    for r in g.raw:
        w = {abs(x): x > 0 for x in r}
        filled = {i: f(w) for i, f in proj.items()}
        for k, (s, _) in groups.items():
            assert sum(bad(filled, z) for z in s) == (k[0] == 'main' and g.raw[k[1]] == r)
    for chosen, (s, _) in groups.items():
        for want in s:
            w = {abs(x): x > 0 for x in g.private[chosen]}
            for k, (z, aux) in groups.items():
                for bits in product((False, True), repeat=len(aux)):
                    w.update(zip(aux, bits))
                    if [c for c in z if bad(w, c)] == ([want] if k == chosen else []):
                        break
                else:
                    raise AssertionError((k, chosen, want))
            assert [p for p in triples if bad(w, p)] == [want]
    print('split bits included, triples with private witnesses', extra, len(triples))
    return g, groups, triples


def frequencies(clauses):
    return Counter(abs(x) for p in clauses for x in p)


def orient(lit, positive):
    return lit if positive else -lit


class Regular:
    def fresh(self):
        self.last += 1
        return self.last

    def __init__(self, raw):
        self.last = 0
        self.raw = raw
        self.paths, self.sub, self.origin = {}, {}, {}
        self.tri, self.edge, self.root = [], {}, {}
        self.clauses, self.loads, self.port = {}, defaultdict(list), {}
        self.true = max(frequencies(raw))+1
        for i, r in enumerate(raw):
            local = []
            for u in r:
                p = self.fresh()
                self.port[i, abs(u)] = p
                self.origin[p] = abs(u)
                self.loads[abs(u)].append((i, u))
                local.append(orient(p, u > 0))
            self.clauses['raw', i] = tuple(local)

        def grow(x, k, items, path, top=False):
            node = self.fresh()
            self.origin[node] = x if k == 0 else self.true
            self.sub[node] = (x, k, items)
            if len(items) == 1:
                self.paths[items[0][0], x, k] = path+[node]
                return node
            if top:
                bins = [[p for p in items if (p[1] > 0) == side] for side in (True, False)]
            else:
                bins = (items[:len(items)//2], items[len(items)//2:])
            assert all(bins)
            left, right = [grow(x, k, side, path+[node]) for side in bins]
            tri = node, left, right
            self.tri.append(tri)
            for u, v in zip(tri, tri[1:]+tri[:1]):
                self.edge[u, v] = (v if u == node else u)
                t, a, b, c, d = [self.fresh() for _ in range(5)]
                for z in (t, a, b, c, d):
                    self.origin[z] = -self.true
                block = ((u, -v, t), (-t, -a, b), (-a, -b, c), (-b, -c, d),
                         (-b, -c, -d), (-t, a, d), (-t, a, -d))
                for j, p in enumerate(block):
                    self.clauses['edge', u, v, j] = p
            return node

        for x, loads in self.loads.items():
            for k in (0, 1):
                self.root[x, k] = grow(x, k, loads, [], True)
            for i, u in loads:
                a, b = [self.paths[i, x, k][-1] for k in (0, 1)]
                for f in (True, False):
                    g = f ^ (u > 0)
                    self.clauses['decoder', i, u, f] = (orient(a, f), orient(b, g),
                                                        orient(self.port[i, x], u < 0))

        used = frequencies(self.clauses.values())
        assert len(used) == self.last and min(used.values()) == 2 and max(used.values()) == 4
        self.pre = self.last
        self.final = dict(self.clauses)
        self.patch, self.replaced = [], []
        self.parent = {k: k for k in self.clauses}
        self.pattern = {k: () for k in self.clauses}
        for v, freq in used.items():
            for _ in range(4-freq):
                k = next(k for k, p in self.final.items() if v in p or -v in p)
                p = self.final.pop(k)
                x, y, z = sorted(p, key=lambda h: abs(h) != v)
                a, b = self.fresh(), self.fresh()
                self.patch.append((x, y, a, b))
                self.replaced.append((k, p, a))
                for lit, j in ((x, a), (y, b)):
                    self.origin[j] = orient(self.origin[abs(lit)], lit < 0)
                for j, q in enumerate(((z, -a, -b), (y, -a, b), (x, a, -b), (x, a, b))):
                    child = ('fill', a, j)
                    self.parent[child] = self.parent[k]
                    self.pattern[child] = (*self.pattern[k], *q[1:])
                    self.final[child] = q
        assert set(frequencies(self.final.values()).values()) == {4}
        assert len(self.final)*3 == self.last*4
        assert len({frozenset(q) for q in self.final.values()}) == len(self.final)
        self.desc = defaultdict(list)
        surviving = Counter()
        for k, q in self.final.items():
            assert len(set(map(abs, q))) == 3 and len(self.pattern[k]) <= 12
            self.desc[self.parent[k]].append(k)
            p = cube(-self.true, *(orient(self.origin[abs(x)], x > 0) for x in q))
            if p is not None:
                surviving[p - {-self.true}] += 1
        assert surviving == Counter(frozenset(p) for p in raw)

    def private(self, k):
        """Construct the actual witness, including every enforcer and padding bit."""
        tag, *args = self.parent[k]
        flip, wanted = (), {}
        if tag == 'edge':
            u, v, j = args
            child = self.edge[u, v]
            x, h, items = self.sub[child]
            assert len({z > 0 for _, z in items}) == 1
            i = items[0][0]
            wanted[x, h] = child == v
            flip = [z for z, (y, b, sub) in self.sub.items()
                    if (y, b) == (x, h) and set(sub) <= set(items)]
        elif tag == 'decoder':
            i, lit, f = args
            wanted[abs(lit), 0] = f
        else:
            i, = args
        old = setbits(self.true-1, cube(*self.raw[i]))
        assert [p for p in self.raw if set(p) <= old] == [self.raw[i]]
        for x in self.loads:
            h = 1 if (x, 1) in wanted else 0
            wanted.setdefault((x, h), False)
            wanted[x, 1-h] = wanted[x, h] ^ (x in old)
        w = [True]*(self.last+1)
        for z, (x, h, _) in self.sub.items():
            w[z] = wanted[x, h] ^ (z in flip)
        for (l, x), r in self.port.items():
            w[r] = w[self.paths[l, x, 0][-1]] ^ w[self.paths[l, x, 1][-1]]
        if tag == 'decoder':
            r = self.port[i, abs(lit)]
            w[r] = not w[r]
        if tag == 'edge' and j:
            t = self.clauses['edge', u, v, 0][2]
            w[t:t+5] = [False, *(z == '1' for z in OFF[j-1])]
        forced = {abs(z): z > 0 for z in self.pattern[k]}
        for x, y, a, b in self.patch:
            w[a], w[b] = forced.get(a, not val(w, x)), forced.get(b, not val(w, y))
        return w

    def audit(self):
        for k in self.final:
            w = self.private(k)
            assert [h for h, p in self.final.items() if bad(w, p)] == [k], k
        print('triangles, padding replacements, variables, private clauses',
              len(self.tri), len(self.patch), self.last, len(self.final))

    def certificate(self):
        """Check the whole signed list by eliminating the fresh bits in stages."""
        # The padding selectors partition the fresh assignments at each old source.
        for k, desc in self.desc.items():
            assert poly([(1, cube(*self.pattern[h])) for h in desc]) == {frozenset(): 1}
        # Prove the seventeen-term identity separately at every implication.
        edge_terms = {}
        for u, v in self.edge:
            k = ('edge', u, v, 0)
            t = self.clauses[k][2]
            terms = [(k, self.clauses[k])]
            for word in product(*map(signs, range(t+1, t+5))):
                p = (u, -v, -t, *word)
                keys = [('edge', u, v, j) for j in range(1, 7)]
                terms.append((next(h for h in keys if set(self.clauses[h]) <= set(p)), p))
            assert poly([(1, cube(*p)) for _, p in terms]) == poly([(1, cube(u, -v))])
            edge_terms[u, v] = terms

        reduced = []
        term_count = max_degree = 0

        def emit(k, p):
            nonlocal term_count, max_degree
            assert set(self.clauses[k]) <= p
            for h in self.desc[k]:
                q = cube(*p, *self.pattern[h])
                assert set(self.final[h]) <= q
                assert len(q) == len(p) + len(self.pattern[h])
                term_count += 1
                max_degree = max(max_degree, len(q))

        def edge(u, v, c, ctx):
            # The exact local identities just checked can be multiplied by ctx.
            reduced.append((c, cube(u, -v, *ctx)))
            for k, p in edge_terms[u, v]:
                q = cube(*p, *ctx)
                assert len(q) == len(p)+len(ctx)
                emit(k, q)

        def step(x, y, c, ctx):
            if (x, y) not in self.edge:
                x, y, c = y, x, -c
            z, = next(set(t)-{x, y} for t in self.tri if x in t and y in t)
            edge(x, y, c, ctx)
            edge(y, z, -c, (*ctx, -x))
            edge(z, x, -c, (*ctx, y))

        # The old eight violations partition. Lift to root pairs, then move
        # one coordinate at a time onto the appropriate leaf.
        for i, r in enumerate(self.raw):
            for masks in product((True, False), repeat=3):
                paths = [(self.paths[i, abs(u), k], b)
                         for u, f in zip(r, masks) for k, b in enumerate((f, f ^ (u > 0)))]
                q = [orient(path[0], b) for path, b in paths]
                for j, (path, b) in enumerate(paths):
                    for x, y in zip(path, path[1:]):
                        step(x, y, 1 if b else -1, q[:j]+q[j+1:])
                    q[j] = orient(path[-1], b)
                for port in product((True, False), repeat=3):
                    p = cube(*q, *(orient(self.port[i, abs(u)], b) for u, b in zip(r, port)))
                    k = next((('decoder', i, u, f) for u, f, b in zip(r, masks, port)
                              if (u > 0) != b), ('raw', i))
                    emit(k, p)
                    reduced.append((1, p))
        assert poly(reduced) == {frozenset(): 1}
        print('expanded source uses, maximum degree, terms after fresh block sums',
              term_count, max_degree, len(reduced))


if __name__ == '__main__':
    split_test()
    for host in (True, False):
        f = Regular(initial(host))
        f.audit()
        f.certificate()
