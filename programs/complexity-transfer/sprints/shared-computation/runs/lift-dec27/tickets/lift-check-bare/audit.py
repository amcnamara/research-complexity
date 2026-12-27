"""Adverse checks for the assigned pyramid statement. No third-party packages."""
from collections import Counter, deque
from itertools import product
from math import comb


def graph(n, opposite):
    """Each query is a genuine binary cover of cubes in the given product."""
    nodes = []
    entries = {}

    def sink(rect, requirements):
        for v, bit in requirements:
            a = rect['a', v]
            value = a ^ rect['b', v] if opposite else rect['table', v, a]
            assert value == bit
        nodes.append((rect, 1, 0))
        return len(nodes)-1

    def query(rect, key, sons):
        assert key not in rect and len(sons) == 2
        # Test containment on both outcomes. Descending into a common
        # entry can erase earlier tests and enlarge the current rectangle.
        for answer, son in enumerate(sons):
            ext = {**rect, key: answer}
            assert nodes[son][0].items() <= ext.items()
        count = sum(nodes[son][1] for son in sons)
        reads = max(nodes[son][2] for son in sons) + (key[0] == 'a')
        nodes.append((rect, count, reads))
        return len(nodes)-1

    def read(v, rect, on_zero):
        sons = []
        for a in (0, 1):
            half = {**rect, ('a', v): a}
            key = ('b', v) if opposite else ('table', v, a)
            zero = on_zero({**half, key: a if opposite else 0})
            pair = [zero, entries[v, a]]
            sons.append(query(half, key, pair[::-1] if opposite and a else pair))
        return query(rect, ('a', v), sons)

    for t in reversed(range(n)):
        for i in range(t+1):
            v, left, right = (i, t), (i, t+1), (i+1, t+1)
            for a in (0, 1):
                rect = {('a', v): a}
                if opposite:
                    rect['b', v] = a ^ 1
                else:
                    rect['table', v, a] = 1
                if t == n-1:
                    entry = sink(rect, [(v, 1)])
                else:
                    def finish(r):
                        return sink(r, [(v, 1), (left, 0), (right, 0)])
                    entry = read(left, rect, lambda r: read(right, r, finish))
                entries[v, a] = entry
    root = read((0, 0), {}, lambda r: sink(r, [((0, 0), 0)]))
    rect, count, reads = nodes[root]
    assert len(nodes) == 13*n*n-11*n+5
    assert not rect and reads == 2*n-1 and count <= 4**reads
    return len(nodes), count


def contour(s, reached, missing):
    """Pick a shortest return from the end of the root top edge."""
    edges = set()
    for x, y in reached:
        square = [(x, y), (x+1, y), (x+1, y+1), (x, y+1)]
        for a, b in zip(square, square[1:] + square[:1]):
            if (b, a) in edges:
                edges.remove((b, a))
            else:
                edges.add((a, b))
    out = {}
    for a, b in edges:
        out.setdefault(a, []).append(b)
    assert Counter(a for a, _ in edges) == Counter(b for _, b in edges)
    start, end = (0, 0), (1, 0)
    assert (start, end) in edges
    pred = {end: None}
    queue = deque([end])
    while start not in pred:
        u = queue.popleft()
        for v in out[u]:
            if v not in pred:
                pred[v] = u
                queue.append(v)
    cycle = [(start, end)]
    p = start
    while p != end:
        cycle.append((pred[p], p))
        p = pred[p]
    length = len(cycle)
    assert length >= 2*(s+1)
    assert len({u for u, v in cycle}) == length
    # A vertical line through a cell center meets no grid vertex.
    horizontal = [(min(x, u), y) for (x, y), (u, v) in cycle if y == v]
    for a, b in reached:
        assert sum(x == a and y <= b for x, y in horizontal) % 2 == 1
    charged = []
    for (x, y), (u, v) in cycle:
        if v > y:       # directed down, outward east
            charged.append((x, y))
        if u < x:       # directed left, outward south
            charged.append((u, y))
    assert 2*len(charged) == length
    assert max(Counter(charged).values()) <= 2
    interior = [p for p in charged if sum(p) < s]
    assert len(charged)-len(interior) <= 2
    forced = set(interior)
    assert forced <= missing and 4*len(forced) >= length-4
    return length, forced


def shape_test(s):
    # Enumerate all possible reached layers, allowing arbitrary other
    # unvisited cells. A completion is confined by the omitted next cells.
    vertices = [(i, t-i) for t in range(s) for i in range(t+1)]
    number = {p: 1 << i for i, p in enumerate(vertices)}
    full = (1 << len(vertices))-1
    maxima = [set() for _ in range(s)]
    lengths = Counter()

    def grow(t, reached, missing, row):
        if t == s-1:
            j, = row
            size, forced = contour(s, reached, missing)
            lengths[size] += 1
            if s <= 5:
                top = full ^ number[j, t-j] ^ sum(number[p] for p in missing)
                assert not top & sum(number[p] for p in forced)
                maxima[j].add(top)
            return
        children = set(row) | {x+1 for x in row}
        nxt = {x: (x, t+1-x) for x in children}
        options = sum(1 << x for x in children)
        bits = options
        while bits:
            if t < s-2 or bits.bit_count() == 1:
                chosen = {x for x in children if (bits >> x) & 1}
                grow(t+1, reached | {nxt[x] for x in chosen},
                     missing | {nxt[x] for x in children-chosen}, chosen)
            bits = (bits-1) & options
    grow(0, {(0, 0)}, set(), {0})
    print('side, shapes, perimeter range:', s, sum(lengths.values()),
          min(lengths), max(lengths))
    if s > 5:
        return

    # Independent definition of a live endpoint via all root paths.
    paths = [([], 0)]
    for t in range(s):
        paths = [(path + [(x, t-x)], x+step) for path, x in paths
                 for step in ((0, 1) if t < s-1 else (0,))]
    paths = [(sum(number[p] for p in path), j) for path, j in paths]
    c = []
    for a in range(full+1):
        ok = any(path & a == path for path, _ in paths)
        c.append((-1)**(len(vertices)-a.bit_count()) if ok else 0)
    assert c[full] == 1
    for a, val in enumerate(c):
        if not a & 1:
            assert val == 0
        for p in vertices[:-s]:
            x, y = p
            if not a & (number[x+1, y] | number[x, y+1]):
                assert val == -c[a ^ number[p]]
    for j, p in enumerate(vertices[-s:]):
        leaf = number[p]
        surviving = {a for a in range(full+1) if not a & leaf and c[a]+c[a|leaf]}
        # Independent downward closure by deleting one position at a time.
        def close(masks):
            union = set(masks)
            for v in number.values():
                union.update([a ^ v for a in union if a & v])
            return union
        assert close(surviving) == close(maxima[j])
        m = 256
        mass = sum((m-1)**a.bit_count() for a in close(surviving))
        assert mass * 16**(s+1) <= 1024 * 9**(s+1) * m**len(vertices)


def guards():
    # Enumerate complete logical input words locally.  All patterns,
    # including the unused mixed encodings, occur in the split.
    checked = spare = marked = 0
    for count in (1, 2):
        d = 2
        h = d * count
        values = range(1 << h)
        alice = [sum(u << (i*d) for i, u in enumerate(xx))
                 for xx in product(range(3), repeat=count)]
        bob = list(values)
        for x, y in product(alice, bob):
            for p, q in ([(1, 0)] if count == 1 else product(range(2), repeat=2)):
                incoming = []
                failed = []
                produced = []
                for t in values:
                    up, down = int(x == t), int(y == t)
                    pair = p & up, q & down
                    incoming.append(pair)
                    if pair[0] != pair[1] and up == down:
                        failed.append(t)
                    literals = [(int((x >> j & 1) == (t >> j & 1)),
                                 int((y >> j & 1) == (t >> j & 1))) for j in range(h)]
                    assert (all(a for a, b in literals), all(b for a, b in literals)) == (up, down)
                    normalized = [(a ^ (1-(t >> j & 1)), b ^ (1-(t >> j & 1)))
                                  for j, (a, b) in enumerate(literals)]
                    assert normalized == [(x >> j & 1, y >> j & 1) for j in range(h)]
                    produced.append(normalized)
                assert all(row == produced[0] for row in produced)
                assert (any(a for a, b in incoming), any(b for a, b in incoming)) == (p, q)
                assert failed == ([x] if x == y and p != q else [])
                checked += 1
                spare += y not in alice
                marked += bool(failed)
    print('guards: private cases, spare among child words, failures:', checked, spare, marked)

    # An adjacent exchange consists of three updates on local pairs.
    def bit(x):
        return x[0] ^ x[1]

    def change(u, v):
        w = (u[0] ^ v[0], u[1] ^ v[1])
        after_fork = [u, u, w]
        assert not bit(v) or bit(after_fork[1]) or bit(after_fork[2])
        assert after_fork[0] == after_fork[1]
        return u, w

    for a, b, c, d in product(range(2), repeat=4):
        u, v = (a, b), (c, d)
        x, y = change(u, v)
        y, x = change(y, x)
        assert change(x, y) == (v, u)


def constants():
    d = 9
    R = 2*d*d*2**(2*d)
    cap = R+2
    pitch = 8*(cap+1)
    L = 4*pitch
    dilation = 32*cap**2*(L+2)
    # A word of h keys is repeated r times. Inversions come from two
    # different copies with two different keys in reverse order.
    def order_cost(h, r):
        return 6*comb(h, 2)*comb(r, 2) + h*(r-1)
    for inputs, h in [(1, d), (d, 2*d)]:
        copies = inputs * (1 << h)
        width = copies*h
        assert width+1 < cap
        added = width-inputs
        guard_steps = copies
        collect = order_cost(h, copies)
        transfer = 1
        at_child = order_cost(d, 2)
        total = added+guard_steps+collect+transfer+at_child
        assert total <= 32*cap**2
        print('bits, maximum ordinary slots, transition allowance used:', h, width, total)
    print('frame levels, dilation:', L+2, dilation)
    for s in (2, 3, 42, 101, 10**12):
        for n in (s*dilation+1, (s+1)*dilation):
            assert (n-1)//dilation == s
            if n >= 42*dilation:
                assert n <= (2*(s+1)-40)*dilation
    # Use a second ordered interpolation, descending as long as the
    # target remains reachable. Check extremal positions at full scale.
    examples = 0
    for sign in (-1, 0, 1):
        for p in (-7*pitch, 0, 9*pitch):
            q = p+sign*pitch
            for a, b in product((0, cap-1), repeat=2):
                r, u = p+8*a-1, q+8*b-1
                assert abs(u-r) <= L
                times = {0, 1, L//2, L-1, L, (L+r-u)//2}
                def steps(start, end, i):
                    return (start+i+2*(i*(end-start-L)//(2*L)),
                            max(start-i, end-L+i))
                for i in times:
                    x = steps(r, u, i)
                    assert all((z-r-i) % 2 == 0 for z in x)
                    if i in (0, L):
                        assert x == ((r, r) if not i else (u, u))
                    if i < L:
                        assert all(abs(z-w) == 1 for z, w in zip(x, steps(r, u, i+1)))
                    for da, db in ((2, 8), (8, 2), (8, 8)):
                        other = steps(r+da, u+db, i)
                        assert all(y >= z+2 for z, y in zip(x, other))
                    examples += 1
    print('interpolation probes:', examples)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable the checks')
    for n in range(2, 33):
        result = graph(n, False)
        assert result == graph(n, True)
        if n in (2, 3, 7, 32):
            print('either domain, side, physical nodes, unfolded leaves:', n, *result)
    guards()
    constants()
    for s in range(2, 8):
        shape_test(s)
