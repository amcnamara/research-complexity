"""Replay the labelled diagram and the operand operations on synthetic tables."""
from collections import Counter
from functools import lru_cache
from itertools import product
from partition import apply, bit, blocks, cases, coarse, failures, gathers, mark, mask, run

ZERO = (0, 0)


def operate(s, p, stats):
    # Replies packed for the check of pointwise operations.
    @lru_cache(maxsize=2048)
    def reply(j, x):
        return sum((a + 2*b) << (2*i) for i, (a, b) in
                   enumerate(gathers((p, s)[j], x)))

    def swap(a, b):
        first, second = a, b
        for side in (0, 1, 0):
            c = tuple(u ^ v for u, v in zip(a, b))
            for j in (0, 1):
                assert reply(j, c[j]) == reply(j, a[j]) ^ reply(j, b[j])
            if side:
                b = c
            else:
                a = c
        assert (a, b) == (second, first)
        stats['swaps'] += 1
        return a, b

    def change(a, b, j, x, refine=False):
        # New value x is computed before supplying its new reply.
        v = list(a)
        v[j] = x
        if refine:
            assert a[j] == x & ~b[j]
            assert reply(j, a[j]) == reply(j, x) & ~reply(j, b[j])
        else:
            assert a[j] == reply(j, a[j]) == 0
        stats['word changes'] += 1
        return tuple(v)

    def build(x, kind, stationary=ZERO):
        # A from blank. Stationary B is arbitrary. Reverse to erase A.
        if kind == 'out':
            a = change(ZERO, stationary, 1, x)
            y = apply(s, gathers(s, a[1]))
            a = change(a, stationary, 0, y)
            assert a == (run(s, x), x)
        else:
            a = change(ZERO, stationary, 0, x)
            r = gathers(p, a[0])
            if kind == 'mask':
                y = mark(r)
            elif kind == 'high':
                y = apply(p, r) & ~stationary[1]
            else:
                y = apply(p, r)
            a = change(a, stationary, 1, y)
        return a

    def hub(x):
        inc = build(x, 'in')
        z, inc = swap(inc, ZERO)
        assert z == ZERO
        out = build(x, 'out', inc)
        inc, out = swap(out, inc)
        assert inc == (x, run(p, x))
        assert out == (run(s, x), x)
        # Independently regenerate the incoming candidate with outgoing held.
        assert build(x, 'in', out) == inc
        return inc, out

    def block(base, low, words, open_block):
        m = build(low, 'mask')
        _, m = swap(m, ZERO)
        h = build(base, 'high', m)
        assert (h, m) == coarse(s, p, base, low)[1:]
        if open_block:
            for x in words:
                a = change(h, m, 0, x, True)
                y = apply(p, gathers(p, a[0]))
                a = change(a, m, 1, y, True)
                assert a == (x, run(p, x))
                if not failures(s, p, x):
                    z, e = swap(a, ZERO)
                    w = build(low, 'mask', e)
                    assert swap(w, e) == (a, m)
    return hub, block


def lanes(points, left, right, edge, hit_ports, emit=lambda x: True):
    # Each point has two *different* pairs of ports. A turn never touches
    # the ports of the following interval.
    n = len(points)
    p = lambda i, side: ('port', left, i, side)
    edge(left, p(0, '+'))
    edge(p(0, '-'), right)
    edge(p(n, '+'), p(n, '-'))
    for i, (x, hit) in enumerate(points):
        a, b, c, d = [p(i, side) for side in ('L+', 'L-', 'R+', 'R-')]
        edge(p(i, '+'), a)
        edge(b, p(i, '-'))
        edge(c, p(i+1, '+'))
        edge(p(i+1, '-'), d)
        if hit:
            edge(a, b)
            enter, leave = hit_ports(x)
            edge(enter, c)
            edge(d, leave)
        else:
            mid = p(i, 'pulse' if emit(x) else 'quiet')
            edge(a, mid)
            edge(mid, c)
            edge(d, b)


def patterns():
    for n in range(1, 10):
        for hits in product((False, True), repeat=n):
            arrows = {}

            def link(a, b):
                assert a not in arrows
                arrows[a] = b

            lanes(list(enumerate(hits)), -1, 'end', link, lambda i: (i, ('end', i)))
            assert len(set(arrows.values())) == len(arrows)
            owners = [-1] + [i for i in range(n) if hits[i]]
            for i, owner in enumerate(owners):
                z = owner
                pulses = []
                while z in arrows:
                    z = arrows.pop(z)
                    if isinstance(z, tuple) and z[-1] == 'pulse':
                        pulses.append(z[-2])
                assert z == ('end' if owner == -1 else ('end', owner))
                assert pulses == list(range(owner+1, (owners+[n])[i+1]))
            assert not arrows


def diagram(s, p, r, k, stats, selected=None):
    def emit(x):
        return selected is None or bool(x & selected)

    h = 1 << (len(s)-1)
    old = {x: run(s, x) for x in range(2*h) if run(p, run(s, x)) == x}
    assert 0 in old and old[0] != 0 and 0 not in old.values()
    endpoints = (set(old) ^ set(old.values())) - {0}
    stats['mixed'] += len({x & 1 for x in endpoints}) > 1
    stats['loops'] += sum(x == y for x, y in old.items())
    stats['isolates'] += 2*h - len(set(old) | set(old.values()))
    hub, block = operate(s, p, stats)
    links, colors = {}, {}

    def edge(a, b):
        assert a not in links
        links[a] = b

    def colour(z):
        return colors.get(z, int(isinstance(z, tuple) and z[-1] == 'pulse'))

    def ports(x):
        return ('start', x), ('return', x)

    for x in range(2*h):
        inc, out = hub(x)
        colors[x] = x & 1
        if x in old:
            y = old[x]
            assert out == (y, x)
            middle = ('before', x)
            edge(x, middle)
            colors[middle] = x & 1
            start, stop = ports(y)
            colors[start] = colors[stop] = y & 1
            edge(middle, start)
            if not (x & 1 and not y & 1):
                edge(start, stop)
            edge(stop, y)

    cur = 'first'
    for base, words in sorted(blocks(s, p, r, k).items()):
        low = mask(base, r, k)
        veto = coarse(s, p, base, low)[0]
        block(base, low, words, not veto)
        end = ('exit', base)
        if veto:
            for i in range(len(words)):
                mid = (base, i, 'pulse' if emit(words[i]) else 'quiet')
                edge(cur, mid)
                cur = (base, i, 'blue')
                edge(mid, cur)
            edge(cur, end)
        else:
            lanes([(x, not failures(s, p, x)) for x in words], cur, end, edge, ports, emit)
        cur = end
    edge(cur, 0)
    assert len(set(links.values())) == len(links)
    assert 'first' not in links.values()
    # Split all arrows with two private vertices as for the interior colour switch.
    # No large trace or inactive slot cube is enumerated here.
    extended = {}
    for a, b in links.items():
        u, v = ('tail', a), ('head', a)
        colors[u], colors[v] = colour(a), colour(b)
        extended[a], extended[u], extended[v] = u, v, b
    embed = lambda x: x if x else 'first'
    hubs = {embed(x) for x in range(2*h)}
    assert all(colour(embed(x)) == x & 1 for x in range(2*h))
    assert hubs & set(extended) == {embed(x) for x in old}
    assert hubs & set(extended.values()) == set(old.values())
    counts = [0, 0]
    used = set()
    first_count = 0
    for x, y in old.items():
        v = embed(x)
        while True:
            u = extended.pop(v)
            if colour(u) != colour(v):
                counts[colour(v)] += 1
                first_count += (x == 0)
                assert not (used & {v, u})
                used.update((v, u))
            if u in hubs:
                assert u == y
                break
            v = u
    assert not extended
    delta = sum((y & 1)-(x & 1) for x, y in old.items())
    target = h if selected is None else h - (h >> min(2, len(s)-1))
    assert counts == [target+delta, target]
    stats['cases'] += 1
    stats['arrows'] += len(links)
    return old, first_count, tuple(counts)


if __name__ == '__main__':
    patterns()
    stats = Counter()
    for case in cases():
        diagram(*case, stats)
    print('lane patterns', 1022)
    print(dict(stats))
