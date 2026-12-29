"""Test synthetic fixed circuits, complete small meshes and literal projection."""
import gc
from itertools import combinations, product
from functools import reduce
from operator import and_, or_

from grid import Grid, Layout, bits, description
from routers import Tiny, Sparse, peel, packed, sorted_reads
from check_layout import row, explicit, value, routed
from check_print import template, verify
from layout import tiles
from expander import buckets, compile_grid, schedule
from controls import prefix as prefix_graph, tags


class Probe(Layout):
    """Pin-only circuit for testing a wiring operation in isolation."""
    def __init__(self, pins):
        self.start, self.gates, self.negations = pins+2, [], {}

    def eval(self, inputs):
        mask = (1 << len(inputs))-1
        planes = [0, mask]
        for col in zip(*inputs):
            digits = ''.join('1' if b else '0' for b in reversed(col))
            planes.append(int(digits, 2))
        assert len(planes) == self.start
        for kind, src in self.gates:
            if kind == 'not':
                a = mask ^ planes[src[0]]
            else:
                a = reduce(and_ if kind == 'and' else or_, map(planes.__getitem__, src))
            planes.append(a)
        return planes


def linear_buckets(p):
    # The single-evaluation graph of affine polynomials over F_p.
    return [[a*p+b for a in range(p) for b in [(v-a*y) % p]]
            for y in range(p) for v in range(p)]


def test_peeling():
    g = Probe(9)
    flags = list(range(2, 11))
    buckets = linear_buckets(3)
    _, first = peel(g, flags, [buckets])
    links, failed = peel(g, flags, [buckets]*2)
    inputs = [bits(s, 9) for s in range(512)]
    planes = g.eval(inputs)
    recovered, rejected = 0, 0
    for t, active in enumerate(inputs):
        chosen = []
        for slot in links:
            senders = [i for i, en in slot if (planes[en] >> t) & 1]
            assert len(senders) <= 1
            chosen.extend(senders)
        left = [i for i, f in enumerate(failed) if (planes[f] >> t) & 1]
        assert sorted(chosen + left) == [i for i, a in enumerate(active) if a]
        if sum(active) <= 3:
            assert not left
        if left:
            rejected += 1
        elif any((planes[f] >> t) & 1 for f in first):
            recovered += 1
    assert recovered and rejected
    policy = Sparse(6, 2, lambda length, k: buckets)
    _, ok = policy.pack(g, flags, 3)
    planes = g.eval(inputs)
    assert planes[ok].bit_count() == 512-rejected
    _, ok = Tiny.pack(g, flags, 2)
    planes = g.eval(inputs)
    assert (planes[ok] >> 7) & 1  # 3 marks, one isolated and two priority slots
    assert not (planes[ok] >> 15) & 1
    print('peeling', len(inputs), 'masks,', recovered, 'second-round recoveries,',
          rejected, 'incomplete matches flagged')


def test_graph():
    # Two evaluations, including the reduced square of the message polynomial.
    right = buckets(16, 4, 7, 2)
    adjacent = [set() for _ in range(16)]
    for dst, left in enumerate(right):
        for i in left:
            adjacent[i].add(dst)
    assert len(right) == 343 and all(len(x) == 7 for x in adjacent)
    cases = []
    for k in range(5):
        for group in combinations(range(16), k):
            assert len(set().union(*(adjacent[i] for i in group))) >= 5*k
            cases.append([int(i in group) for i in range(16)])
    g = Probe(16)
    policy = Sparse(3*343, 3, lambda length, cap: right)
    links, ok = policy.pack(g, list(range(2, 18)), 4)
    planes = g.eval(cases)
    assert planes[ok].bit_count() == len(cases)
    hits = [0]*16
    for slot in links:
        seen = 0
        for i, en in slot:
            assert not (seen & planes[en]) and not (hits[i] & planes[en])
            seen |= planes[en]
            hits[i] |= planes[en]
    assert hits == planes[2:18]
    # Evaluate the size branch on logarithms only, without building a
    # large layout. For fixed d the finite direct regime eventually ends.
    d, radix = 8, 1 << 8192
    p, h, slack, rounds = schedule(d, radix, upper_only=True)
    assert slack*radix**2 <= radix**(2*d) and p > h and rounds == 3*(16*d*d)**2
    print('expander', len(cases), 'subsets including empty, all matched')


def small_sparse():
    # Four ports, two rows. The first nontrivial trial uses the nine
    # destinations of the affine graph over F_3. A pair can collide on
    # at most one edge of each source, so one round suffices for cap 2.
    def graph(length, k):
        if length == k:
            return [[i] for i in range(length)]
        assert (length, k) == (4, 2)
        return buckets(4, 2, 3, 2)
    return Sparse(5, 1, graph)


def lookup_cases(n):
    # Four ports including all live masks and unused binary names.
    for data in product((0, 1), repeat=n):
        table = list(data) + [0]*(4-n)
        for names in product(range(4), repeat=4):
            for enable in range(16):
                calls = [[enable >> i & 1]+bits(a, 2) for i, a in enumerate(names)]
                output = [c[0] & table[a] for c, a in zip(calls, names)]
                yield table + sum(calls, []), output


def test_reads():
    g = Probe(16)
    ports = [[6+3*i+j for j in range(3)] for i in range(4)]
    table = list(range(2, 6))
    arrays = [packed(g, table, ports, 1, layer) for layer in (Tiny(), small_sparse())]
    arrays.append(sorted_reads(g, table, ports))
    total = 0
    for n in (3, 4):
        x, y = zip(*lookup_cases(n))
        planes = g.eval(x)
        for i, col in enumerate(zip(*y)):
            correct = int(''.join(map(str, reversed(col))), 2)
            assert all(planes[output[i]] == correct for output in arrays)
        total += len(x)
    print('lookup', total, 'complete patterns per router')


def rows_for(m, mode):
    if mode == 'repeat':
        j = m-1
        s = [row((j, j), lambda a, b: a ^ (i == 0)) for i in range(m)]
        p = [row((j, j), lambda a, b: b) for _ in range(m)]
    elif mode == 'permutation':
        def names(i):
            return tuple((m-1-t) % m for t in (2*i, 2*i+1))
        s = [row(names(i), lambda a, b: 1 ^ a ^ b) for i in range(m)]
        p = [row(names(i), lambda a, b: a ^ b) for i in range(m)]
        for start in (0, m):
            flat = [k for ns, _ in s for k in ns]
            assert sorted(flat[start:start+m]) == list(range(m))
    elif mode == 'invalid':
        return routed(m, 1)
    else:
        return routed(m, 0)
    assert value(p, m, 0) == 0 and value(s, m, 0) != 0
    assert value(p, m, value(s, m, 0)) == 0
    return s+p


def test_mesh():
    tests = [[(0, 1)], [(0, 2), (3, 1)], [(0, 1), (2, 3), (3, 2)], [(0, 2)]]
    pts = [(x, y) for x in range(257) for y in range(257-x)]
    layouts = [Grid(2, 1, Tiny()), Grid(2), Grid(2, 1, small_sparse())]
    for edges in tests:
        rows = explicit(2, edges)
        s = [value(rows[:2], 2, x) for x in range(4)]
        p = [value(rows[2:], 2, x) for x in range(4)]
        labels = tiles.check_mesh(s, p)
        want = [labels.get(pt, 0) for pt in pts]
        for g in layouts:
            assert g.batch(pts, description(2, 2, rows)) == want
    total = len(tests)*len(pts)
    # Force a nontrivial pair of packings at every point, including
    # the repeated destination, both permutation banks and a crossing.
    pts = [(x, y) for x in range(513) for y in range(513-x)]
    layouts = [Grid(3, 1, Tiny()), Grid(3), Grid(3, 1, small_sparse())]
    for mode in ('repeat', 'permutation', 'crossing'):
        rows = rows_for(3, mode)
        s = [value(rows[:3], 3, x) for x in range(8)]
        p = [value(rows[3:], 3, x) for x in range(8)]
        labels = tiles.check_mesh(s, p)
        data = description(3, 2, rows)
        for j in range(0, len(pts), 8192):
            block = pts[j:j+8192]
            expected = [labels.get(pt, 0) for pt in block]
            for g in layouts:
                assert g.batch(block, data) == expected
        total += len(pts)
    print('whole meshes', len(tests)+3, 'vertices per router', total)


def test_live():
    # Two fixed template lengths. Compare entire binary strings under
    # query changes, then check the actual terminal patch.
    tested = 0
    for m, family, outside, queries in [
            (10, tags, (1, 0, 1), (0, 1, 2)),
            (31, prefix_graph, (3, 4, 3, 4, 3, 4), list(product((0, 5), (3, 4))))]:
        net = Grid(m, 2, Tiny()) if m == 10 else compile_grid(m, 8)
        head, body = template(net)
        for r in (0, len(outside)-1):
            frozen = None
            colours = set()
            for j in queries:
                rows, edges, slots, _, _ = family(outside, r, j)
                data = description(m, 2, rows)
                stream = head + ''.join(map(str, data)) + body
                h = (m-1).bit_length()
                block = [len(head)+i*(2*h+4)+t for i in slots for t in range(h)]
                if frozen is None:
                    frozen = stream
                # Compare long runs between the marked positions as slices.
                pos = 0
                for index in sorted(block)+[len(stream)]:
                    assert frozen[pos:index] == stream[pos:index]
                    pos = index+1
                v = edges[-1][1]
                x, y = (24 << m)+16*v, 1+16*v
                points = [(x+i, y+k) for i in range(17) for k in range(17)]
                labels = net.batch(points, data)
                hits = []
                for i, k in product(range(16), repeat=2):
                    w = 17*i+k
                    signs = tiles.square(*(labels[w+t] for t in (0, 17, 18, 1)), False)
                    hits.extend((sign, int(x+i >= 32 << m)) for sign in signs if sign)
                assert hits == [(1, v >> (m-1))]
                colours.add(v >> (m-1))
                tested += 1
            assert len(colours) == 2
    print('live queries', tested, 'with names confined to marked slots and correct signed sink')


def test_grid(m, digit):
    half, all_points = 1 << (m-1), 64 << m
    start, end = 24 << m, 40 << m
    pts = {(start+16*half+b, 1+16*(half//2-1)+c)
           for b, c in product(range(17), repeat=2)}
    for u in (0, 1, half-1, half, 2*half-1, 2*half):
        for v in (0, 1, half//2-1, half, 2*half-1, 2*half):
            for a, b in ((0, 7), (8, 0), (7, 0), (8, 8), (15, 9), (16, 8)):
                pts.add((start+16*u+a, 1+16*v+b))
    for k in range(m+7):
        for j in (-1, 0, 1):
            x = (1 << k)+j
            pts.update([(x, 0), (0, x), (x, all_points-x), (start+7, x), (x, 1)])
    pts.update((v, y) for v in (start+7, start+8, end) for y in (0, 1, 2))
    pts = sorted((x, y) for x, y in pts if min(x, y) >= 0 and x+y <= all_points)
    modes = ['repeat', 'permutation', 'crossing']
    if m & (m-1):
        modes.append('invalid')
    cases = []
    old = Layout(m, 2)
    for mode in modes:
        data = description(m, 2, rows_for(m, mode))
        if mode == 'invalid':
            h = (m-1).bit_length()
            for i in range(2*m):
                j = (2*h+4)*i+(i % 2)*h
                data[j:j+h] = [1]*h
        cases.append((data, old.batch(pts, data)))
    for router in ('packing', 'sorting', 'initial'):
        if router == 'initial':
            net = compile_grid(m, 8)
        else:
            net = Grid(m, digit, Tiny()) if router == 'packing' else Grid(m)
        assert len(net.banks) == 8
        info = net.costs()
        for data, expected in cases:
            assert net.batch(pts, data) == expected
        if m <= 5:
            head, body = template(net)
            for data, _ in cases:
                stream = head + ''.join(map(str, data)) + body
                assert info['bits'] == len(stream)
                verify(net, data, stream)
            print('binary', m, router, info)
        del net
        gc.collect()
    print('sparse', m, len(cases)*len(pts), 'per router', modes)
    return len(cases)*len(pts)


if __name__ == '__main__':
    test_peeling()
    test_graph()
    test_reads()
    test_mesh()
    test_live()
    total = sum(test_grid(m, digit) for m, digit in ((3, 1), (4, 1), (5, 1), (9, 2)))
    print('total sparse', total, 'per router')
