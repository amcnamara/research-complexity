"""Pointed graph controls with actual labels and unordered edges.

The arm parser and matched-column tests adapt the pinned quarter fixture.
The data roles are indexed here by word patterns. The value M codes a
placeholder, while concrete group letters start at M as well.
"""
from functools import cache
from itertools import combinations, product
from random import Random

from powers import passes


def book(d, r):
    m = 2
    while True:
        bits = ((m+1)**d-m**d).bit_length()
        g = bits+r
        small = list(range(3, g+3))
        f = g+3
        f += (m**d-sum(small)-f-2) % 2
        guide = (m**d-sum(small)-f-2)//2
        if guide > g+4 and d*m**(d-1) >= d+3:
            return m, bits, small+[f, guide, guide+1]
        m += 1


class Roles:
    def __init__(self, d):
        self.d = d
        m, self.bits, self.arms = book(d, 2)
        self.m = m
        self.fixed = list(product(range(m), repeat=d))
        assert 1+sum(self.arms) == len(self.fixed)
        self.patterns = [p for p in product(range(m+1), repeat=d) if m in p]
        self.num = {p: i+1 for i, p in enumerate(self.patterns)}
        self.indices = {p: [i for i, a in enumerate(p) if a == m] for p in self.patterns}
        self.one = [p for p in self.patterns if p.count(m) == 1]
        self.coords = [tuple(m if i == j else 0 for j in range(d)) for i in range(d)]
        self.root = self.coords[0]
        self.a, self.b, self.c = [p for p in self.one if p not in self.coords][:3]
        self.parent = {p: self.drop(p) for p in self.patterns if p.count(m) > 1}
        allowed = [(p, self.root) for p in self.one if p != self.root]
        allowed.extend([(self.a, self.b), (self.a, self.c)])
        for p, q in self.parent.items():
            allowed.append((p, q))
            allowed.extend((p, self.coords[i]) for i in self.indices[p])
        self.allowed = {frozenset(pair) for pair in allowed}

    def drop(self, w):
        j = max(i for i, v in enumerate(w) if v >= self.m)
        return w[:j]+(0,)+w[j+1:]

    def fill(self, p, i):
        return tuple(self.m+i if v == self.m else v for v in p)

    def coord(self, i, v):
        return (0,)*i+(v,)+(0,)*(self.d-i-1)


def link(g, u, v):
    assert u != v
    g[u].add(v)
    g[v].add(u)


def build(book, groups, seed, forged=False, reverse=False):
    """One vertex per concrete word. Use arbitrary hidden labels."""
    m = book.m
    labels = list(range((m+groups)**book.d))
    Random(seed).shuffle(labels)
    g = [set() for _ in labels]
    ids = dict(zip(product(range(m+groups), repeat=book.d), labels, strict=True))
    slots = [ids[w] for w in book.fixed]
    k, marks = 1, []
    for length in book.arms:
        prev = slots[0]
        marks.append(slots[k])
        for v in slots[k:k+length]:
            link(g, prev, v)
            prev = v
        k += length

    for w, v in ids.items():
        ps = [i for i, a in enumerate(w) if a >= m]
        if not ps:
            continue
        p = tuple(min(a, m) for a in w)
        for j in range(book.bits):
            if book.num[p] >> j & 1:
                link(g, v, marks[j])
        if len(ps) >= 2:
            # set union, since the parent can also be a coordinate slot
            to = {book.coord(i, w[i]) for i in ps} | {book.drop(w)}
            for other in to:
                link(g, v, ids[other])
        elif p != book.root:
            link(g, v, ids[book.coord(0, w[ps[0]])])
    for i in range(groups):
        a = ids[book.fill(book.a, i)]
        for j in range(groups):
            if j <= i:
                link(g, a, ids[book.fill(book.b, j)])
            if (j >= i if reverse else j <= i):
                link(g, a, ids[book.fill(book.c, j)])
        if i+1 < groups or forged:
            link(g, a, marks[book.bits])
        if not forged:
            link(g, a, marks[book.bits+1])
    return g, ids


def layers(g, start, limit):
    seen = {start}
    out = [seen.copy()]
    for _ in range(limit):
        nxt = {w for v in out[-1] for w in g[v]} - seen
        seen.update(nxt)
        out.append(nxt)
    return out, len(seen)


def parse(g, book, all_starts=True):
    guide = book.arms[-2]

    @cache
    def center(hub):
        lev, _ = layers(g, hub, guide+2)
        fixed, heads, paths = [hub], [], []
        for d in book.arms:
            group = {x for x in lev[d] if not g[x] & lev[d+1]}
            path = []
            for depth in range(d, 0, -1):
                if len(group) != 1:
                    return None
                v, = group
                path.append(v)
                group = g[v] & lev[depth-1]
            path.reverse()
            paths.append(path)
            heads.append(path[0])
            fixed += path
        if len(fixed) != len(set(fixed)) or g[hub] != set(heads):
            return None
        data = set(range(len(g)))-set(fixed)
        if not data <= lev[2]:
            return None
        for j, path in enumerate(paths):
            for i, v in enumerate(path):
                actual = g[v]-data if not i and j < len(heads)-3 else g[v]
                need = {path[i-1] if i else hub}
                if i+1 < len(path):
                    need.add(path[i+1])
                if actual != need:
                    return None
        roles = {p: set() for p in book.patterns}
        kind = {}
        for v in data:
            num = sum(1 << i for i in range(book.bits) if heads[i] in g[v])
            if not 1 <= num <= len(book.patterns):
                return None
            p = book.patterns[num-1]
            roles[p].add(v)
            kind[v] = p
        flags = [g[u] & data for u in heads[book.bits:book.bits+2]]
        if not roles[book.root] or any(not flag <= roles[book.a] for flag in flags):
            return None
        if any(frozenset((kind[v], kind[w])) not in book.allowed
               for v in data for w in g[v] & data):
            return None
        return dict(zip(fixed, book.fixed, strict=True)), roles, kind, flags

    @cache
    def tip(f):
        lev, _ = layers(g, f, guide+1)
        layer = lev[-1] if len(lev[-1]) == 1 else lev[-2]
        return center(next(iter(layer))) if len(layer) == 1 else None

    def point(v):
        lev, size = layers(g, v, 2*guide+1)
        end = next(group for group in reversed(lev) if group)
        if size != len(g) or len(end) != 1:
            return None
        return tip(next(iter(end)))

    result = point(0)
    if all_starts:
        assert all(point(v) is result for v in range(1, len(g)))
    return result


def count(g, book, forged=False, all_starts=True):
    layout = parse(g, book, all_starts)
    if layout is None:
        return 0, [0]*(book.d-1)
    fixed, roles, kind, flags = layout

    def source(group):
        a = group[book.a]
        rows = roles[book.a]
        for p in (book.b, book.c):
            y = roles[p]
            for v in rows:
                first, second = g[a] & y, g[v] & y
                if v != a and not (first < second or second < first):
                    return False
                if (v in g[group[p]]) != (v == a or first < second):
                    return False
        # Test the inner bit for existence of a next row in order one.
        cols = roles[book.b]
        later = {v for v in rows if g[a] & cols < g[v] & cols}
        common = {v for v in cols if all(v in g[u] for u in later)}
        has_next = any(g[v] & cols <= common for v in later)
        inner, outer = flags
        return ((a in inner) == has_next and
                (a in outer) == bool(rows-inner) and
                (a in outer) != forged)

    @cache
    def cert(u):
        group = {book.root: u}
        for p in book.one:
            if p == book.root:
                continue
            partners = g[u] & roles[p]
            if len(partners) != 1:
                return False
            v, = partners
            if g[v] & roles[book.root] != {u}:
                return False
            group[p] = v
        if not source(group):
            return False
        # Checking the whole star never calls cert at a different vertex.
        for p, q in book.parent.items():
            coords = book.indices[p]
            j = coords[-1]
            for i in coords:
                pos = book.coords[i]
                slot = group[pos]
                if any(g[v] & roles[pos] != {slot} for v in roles[p] & g[slot]):
                    return False
            for v in roles[q]:
                links = g[v] & roles[p]
                if not links & g[group[book.coords[j]]]:
                    return False
                for i in coords[:-1]:
                    slot = group[book.coords[i]]
                    before = v == group[q] if q in group else slot in g[v]
                    if any(before != (slot in g[w]) for w in links):
                        return False
        return True

    def belongs(v):
        roots = {v} if kind[v] == book.root else g[v] & roles[book.root]
        return len(roots) == 1 and cert(next(iter(roots)))

    def vote(v, p):
        if p in book.one:
            return belongs(v)
        same = roles[p].copy()
        for i in book.indices[p]:
            reads = g[v] & roles[book.coords[i]]
            if len(reads) != 1:
                return False
            endpoint, = reads
            if not belongs(endpoint):
                return False
            same &= g[endpoint]
        return same == {v}

    x = sum(cert(u) for u in roles[book.root])
    alphabet = book.m + x
    assert alphabet**book.d <= len(g)
    scores = []
    for a in range(1, book.d):
        candidates = [v for v, p in kind.items() if not any(p[a:])]
        total = sum(not any(w[a:]) for w in fixed.values())
        total += sum(vote(v, kind[v]) for v in candidates)
        assert total <= alphabet**a
        assert passes(len(g), total, a, book.d) == (
            len(g) == alphabet**book.d and total == alphabet**a)
        scores.append(total)
    return x, scores


def exercises():
    graphs = starts = 0
    for d in (2, 3, 4):
        book = Roles(d)
        m = book.m
        print("arity", d, "M", m, "structural", m**d, "roles", len(book.patterns))
        for groups in ((1, 2, 3) if d < 4 else (2,)):
            for reverse in (False, True):
                for forged in (False, True):
                    g, ids = build(book, groups, 35+groups+reverse, forged, reverse)
                    x, scores = count(g, book, forged)
                    assert x == groups-int(forged)
                    assert scores == [(m+x)**a for a in range(1, d)]
                    assert all(passes(len(g), v, a, d) != forged
                               for a, v in enumerate(scores, 1))
                    graphs += 1
                    starts += len(g)
        # Each mutation is made separately on a full layout.
        g, ids = build(book, 2, 81, reverse=True)
        def damaged(h):
            nonlocal starts, graphs
            x, scores = count(h, book)
            assert not any(passes(len(h), v, a, d) for a, v in enumerate(scores, 1))
            starts += len(h)
            graphs += 1
            return x, scores

        def toggle(u, v):
            h = [row.copy() for row in g]
            i, j = ids[u], ids[v]
            h[i] ^= {j}
            h[j] ^= {i}
            return damaged(h)

        # Clone a complete tuple, a slot and a root. The extra tuple
        # leaves all roots certified, but cannot buy the extra vote.
        for w in [(m,)*d, book.fill(book.a, 0), book.fill(book.root, 0)]:
            h = [row.copy() for row in g]+[set()]
            for v in g[ids[w]]:
                link(h, v, len(g))
            x, scores = damaged(h)
            if w == (m,)*d:
                assert x == 2 and scores == [(m+2)**a for a in range(1, d)]
        toggle(book.fill(book.a, 0), book.fill(book.b, 0))
        toggle(book.fill(book.root, 1), book.fill(book.b, 0))
        toggle((m,)*d, book.coord(0, m+1))
        toggle((m,)*d, book.drop((m,)*d))
        toggle(book.fixed[0], book.fixed[-1])
        if d >= 3:
            # Add an edge from a distinct earlier tuple with the same last entry.
            wrong = (m+1,)+(m,)*(d-2)+(0,)
            toggle((m,)*d, wrong)
            # Clone an eligible tuple and copy its extension edges too.
            w = (m, m)+(0,)*(d-2)
            h = [row.copy() for row in g]+[set()]
            for v in g[ids[w]]:
                link(h, v, len(g))
            x, scores = damaged(h)
            assert x == 2 and scores[1] == (m+2)**2-1
    print("graphs checked from every start", graphs, "starts", starts, flush=True)


if __name__ == "__main__":
    exercises()
