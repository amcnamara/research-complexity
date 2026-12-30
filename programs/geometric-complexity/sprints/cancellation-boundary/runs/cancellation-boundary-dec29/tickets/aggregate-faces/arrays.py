"""Finite tests for the specified matching arrays and their moment coordinates.
No optimization over general three-port configurations.
"""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import factorial, prod


def add(*forms):
    out = Counter()
    for f in forms:
        out.update(f)
    return {k: v for k, v in out.items() if v}


def scale(c, f):
    return {k: c*v for k, v in f.items() if c*v}


def mul(f, g):
    out = Counter()
    for a, u in f.items():
        for b, v in g.items():
            w = tuple(sorted(set(a+b)))
            assert len(w) <= 2
            out[w] += u*v
    return {k: v for k, v in out.items() if v}


def value(f, state):
    return sum(v for k, v in f.items() if all(state[i] for i in k))


def var(i):
    return {(i,): 1}


def cells(p):
    return [[(a, c-a) for a in range(p) if 0 <= c-a < p] for c in range(2*p-1)]


class Moments:
    """Sparse quadratic expressions just for the dyadic matching counters."""

    def __init__(self, p):
        self.p = p
        h = p.bit_length()-1
        assert 2**h == p and h >= 1
        self.names = {}
        self.external = {}
        self.blocks = {}
        self.equations = []

        def bit(name):
            i = len(self.names)
            self.names[i] = name
            return i

        def word(name, length):
            t = tuple(bit((name, j)) for j in range(length))
            self.blocks[name] = t
            return {(i,): 1 << j for j, i in enumerate(t)}

        def merge(side, lo, j):
            if j == 0:
                i = bit(('vacant', side, lo))
                self.external[side, lo] = i
                return {(): 1, (i,): -1}, {}
            width = 2**(j-1)
            lc, la = merge(side, lo, j-1)
            rc, ra = merge(side, lo+width, j-1)
            count = word(('count', side, lo, j), j+1)
            moment = word(('moment', side, lo, j), 2*j)
            self.equations.extend([add(lc, rc, scale(-1, count)),
                                   add(la, ra, scale(width, rc), scale(-1, moment))])
            return count, moment

        t, sa = merge(0, 0, h)
        _, sb = merge(1, 0, h)
        c = word('c', h+1)
        z = word('slack', 2*h+1)
        self.equations.append(add(c, z, scale(1-2*p, t)))
        parts = [mul(f, f) for f in self.equations]
        c2 = {}
        self.ands = {}
        for (i,), a in c.items():
            c2[i,] = a*a
        for (i,), (j,) in combinations(c, 2):
            k = bit(('both', i, j))
            self.ands[k] = i, j
            parts.append({(i, j): 1, (i, k): -2, (j, k): -2, (k,): 3})
            c2[k,] = 2*c[i,]*c[j,]
        self.g = add(*parts)
        self.v = add(mul(scale(-2, c), add(sa, sb)), mul(t, c2))
        f = add(mul(t, t), t)
        assert all(v % 2 == 0 for v in f.values())
        self.height = {k: v//2 for k, v in f.items()}
        self.pairs = sorted(k for k in set(self.g) | set(self.v) | set(self.height) if len(k) == 2)

    def encode(self, matching, c):
        p = self.p
        occupied = [{e[side] for e in matching} for side in (0, 1)]
        t = len(matching)
        assert all(len(s) == t for s in occupied)
        state = {i: int(a not in occupied[side]) for (side, a), i in self.external.items()}
        for name, ids in self.blocks.items():
            if name == 'slack':
                v = (2*p-1)*t-c
            elif name == 'c':
                v = c
            else:
                kind, side, lo, j = name
                data = [a-lo for a in occupied[side] if lo <= a < lo+2**j]
                v = len(data) if kind == 'count' else sum(data)
            assert 0 <= v < 2**len(ids)
            state.update({i: (v >> j) & 1 for j, i in enumerate(ids)})
        for k, (i, j) in self.ands.items():
            state[k] = state[i]*state[j]
        assert len(state) == len(self.names)
        return state


class Rows:
    """One physical port per incidence, connections specified before the ranks."""

    def __init__(self, model):
        demand = Counter(i for e in model.pairs for i in e)
        demand.update(model.external.values())
        self.copy = {}
        self.links, self.double, self.readers = [], {}, {}
        self.allbound = set()
        self.ext = {}
        idx = 0
        first = {}
        for i in model.names:
            block = range(idx, idx+max(2, demand[i]))
            self.copy[i] = block
            first[i] = iter((b, 1) for b in block)
            for b in block[:-1]:
                a, z = (b, 3), (b+1, 3 if b == block[-2] else 2)
                self.links.append((a, z))
                self.allbound.update((a, z))
                if z[1] == 3:
                    self.double[i] = (a, z)
            idx += len(block)
        self.active = idx
        self.m = 4*((idx+3)//4)
        for k, i in model.external.items():
            self.ext[k] = next(first[i])
            self.allbound.add(self.ext[k])
        for i, j in model.pairs:
            a, z = next(first[i]), next(first[j])
            self.links.append((a, z))
            self.allbound.add(z)
            self.readers[i, j] = a
        used = [v for link in self.links for v in link]+list(self.ext.values())
        assert len(used) == len(set(used)) and set(used) == self.allbound | set(self.readers.values())
        assert all((b, 3) in self.allbound for b in range(self.active))
        assert len(self.double) == len(model.names)
        assert self.m >= self.active and self.m % 4 == 0
        assert 2*len(model.names) <= self.active <= (
            2*len(model.names)+2*len(model.pairs)+2*model.p)

    def check(self, state, matching):
        x = {b: state[i] for i, copies in self.copy.items() for b in copies}
        flags = {v: x[v[0]] for v in self.allbound}
        matched = [(self.ext[0, a], self.ext[1, b]) for a, b in matching]
        for a, z in self.links:
            if a in flags:
                assert flags[a] == flags[z]
            flags[a] = flags[z]
            if flags[z] == 0:
                matched.append((a, z))
        deg = Counter(v for pair in matched for v in pair)
        assert all(flags[v]+deg[v] == 1 for v in flags)
        assert all(x[v[0]]*flags[v] == state[i]*state[j] for (i, j), v in self.readers.items())
        # Unspecified ports, all padding and centers use one fixed non-own exit.
        agg = sum(x[b]*flags[b, 3] for b in x)
        linear = sum(x[b]+flags[b, t] for b, t in self.allbound)
        old = sum(x[b]*flags[b, t] for b, t in self.allbound if t != 3)
        assert linear-2*old-2*agg == 0 and agg == sum(x.values())


def check_labels(p):
    model = Moments(p)
    rows = Rows(model)
    visits = 0
    for k in range(p+1):
        for left, right in product(combinations(range(p), k), permutations(range(p), k)):
            matching = tuple(zip(left, right, strict=True))
            for c in range(2*p if k else 1):
                state = model.encode(matching, c)
                assert value(model.g, state) == 0
                var0 = value(model.v, state) + sum((a+b)**2 for a, b in matching)
                assert var0 == sum((a+b-c)**2 for a, b in matching)
                assert value(model.height, state) == k*(k+1)//2
                if not var0:
                    rows.check(state, matching)
                visits += 1
    # Every one-bit counter or product error must be detected, including at zero.
    for matching, c in [((), 0), (tuple((i, p-1-i) for i in range(p)), p-1)]:
        state = model.encode(matching, c)
        for i in model.names:
            if i not in model.external.values():
                state[i] ^= 1
                assert value(model.g, state) > 0
                state[i] ^= 1
    print("side, matching/selector labels checked", p, visits)


def prefix_tests(p):
    groups = cells(p)
    ties = set()
    for orders in product(*(permutations(group) for group in groups)):
        face = {()}
        for order in orders:
            ranks = {e: i+1 for i, e in enumerate(order)}
            for k in range(1, len(order)+1):
                for subset in combinations(sorted(order), k):
                    score = k*(k+1)//2-sum(ranks[e] for e in subset)
                    assert score <= 0 and (score == 0) == (set(subset) == set(order[:k]))
                    if score == 0:
                        face.add(subset)
        assert len(face) == p*p+1
        ties.add(frozenset(face))
    assert len(ties) == prod(factorial(len(g)) for g in groups)
    print("side, distinct tied simplices", p, len(ties))


if __name__ == "__main__":
    assert __debug__
    for p in (2, 4):
        check_labels(p)
        prefix_tests(p)
    for h in range(1, 10):
        p = 2**h
        model = Moments(p)
        rows = Rows(model)
        print("side, signals, products, padded labels", p, len(model.names), len(model.pairs), rows.m)
        assert rows.m <= 1100*p
