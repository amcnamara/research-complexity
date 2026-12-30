"""Exhaustive local tables and complete fixed correlation charts.

Coordinates use ports 0,1,2. The row of port p of label i is 3*i+p.
This is a reindexing of the public port injection. No optimization code.
"""
from collections import Counter
from itertools import combinations, product


def pair(a, b):
    assert a != b
    return ('edge', min(a, b), max(a, b))


def out(a, i):
    return ('exit', a, i)


def add(t, p, v):
    for j, a in p.items():
        t[j] += a*v


def data(m, bits, taken, exits, width):
    """Compressed, all designated, then all products on the mixed face."""
    s = 9*m//2
    used = [r for _, i, j in taken for r in (i, j)]
    assert sorted(used+list(exits)) == list(range(s))
    assert len(bits) == m and all(0 <= i < m for i in exits.values())
    raw = Counter({('x', i): 1 for i in range(m) if bits[i]})
    raw.update(taken)
    raw.update(out(a, i) for a, i in exits.items())
    z = {('z', a): 1 for a, i in exits.items() if a//3 == i and bits[i]}
    indiv = Counter(raw)
    indiv.update(z)
    display = Counter(raw)
    display.update({k: 1 for k in z if k[1] % 3 < width})
    display['aggregate'] = sum(k[1] % 3 >= width for k in z)
    full = Counter(indiv)
    full.update({('cross', a, i): 1 for a, i in exits.items() if bits[i] and a//3 != i})
    full.update({('xx', i, j): 1 for i, j in combinations(range(m), 2) if bits[i]*bits[j]})
    return display, indiv, full


def coefficients(points, n):
    """Interpolate on Hamming weights zero, one and two. Test the rest."""
    cols = {}
    for i, j in combinations(range(n+1), 2):
        e = frozenset({i, j}-{0})
        d = Counter(points[e])
        d.subtract(points[frozenset()])
        if i:
            d.subtract(cols[0, i])
            d.subtract(cols[0, j])
        cols[i, j] = {key: val for key, val in d.items() if val}
    for x, p in points.items():
        row = Counter(points[frozenset()])
        for e in combinations(sorted({0} | x), 2):
            row.update(cols[e])
        assert row == p, x
    return cols


def assignments(n):
    return [frozenset(i+1 for i, v in enumerate(b) if v)
            for b in product((0, 1), repeat=n)]


def layout(n, m, external, protect):
    """Use first ports as unbound readers, two path endpoints per incidence."""
    bad = {a//3 for rows in external.values() for a, _ in rows if a < 3*m}
    if protect:
        bad.update(t for rows in external.values() for _, t in rows)
    available = iter(i for i in range(m) if i not in bad)
    labels = [[next(available) for _ in range(2*n-2)] for _ in range(n+1)]
    paths, rest, readers = [], [], {}
    for i, group in enumerate(labels):
        for left, right in zip(group, group[1:]):
            paths.append((3*left+2, 3*right+1))
        free = [3*r for r in group]+[3*group[0]+1, 3*group[-1]+2]
        for j in range(i+1, n+1):
            readers[i, j] = free.pop(0)
        rest.append(iter(free))
    records = {}
    for (i, j), ext in external.items():
        records[i, j] = (readers[i, j], next(rest[j]), next(rest[i]), next(rest[j]), ext)
    assert all(next(it, None) is None for it in rest)
    return labels, paths, records


def chart(n, m, plan, x, switch, width):
    groups, links, records = plan
    bits = [0]*m
    active = set()
    for i, group in enumerate(groups):
        for b in group:
            bits[b] = int(i == 0 or i in x)
            active.add(b)
    taken, exits, occupied = set(), {}, set()

    def put(k):
        if k[0] == 'edge':
            taken.add(k)
            occupied.update(k[1:])
        else:
            _, r, v = k
            exits[r] = v
            occupied.add(r)

    def equal(a, b):
        if bits[b//3]:
            put(out(a, a//3))
            put(out(b, b//3))
        else:
            put(pair(a, b))

    for a, b in links:
        equal(a, b)
    for k, (reader, source, gate1, gate2, ext) in records.items():
        equal(reader, source)
        for gate, (a, fallback) in zip((gate1, gate2), ext):
            put(out(gate, gate//3) if bits[gate//3] else pair(gate, a))
        ((a, alpha), (b, beta)) = ext
        if a not in occupied and b not in occupied and k in switch:
            put(pair(a, b))
        for row, target in ext:
            if row not in occupied:
                put(out(row, target))
    for row in range(9*m//2):
        if row not in occupied:
            put(out(row, 0))
    p, indiv, full = data(m, bits, taken, exits, width)
    unbound = {z[0] for z in records.values()}
    bound = {3*i+j for i in active for j in range(3)}-unbound
    # Check the primary penalty as it is actually paid, with only one sum.
    spent = sum(bits[r//3]+(exits.get(r) == r//3) for r in bound)
    paid = sum(p['z', r] for r in bound if r % 3 < width)+p['aggregate']
    assert spent == 2*paid
    assert all(r % 3 < width for r in unbound)
    for (i, j), (reader, source, _, _, ((a, alpha), (b, beta))) in records.items():
        prod = int((i == 0 or i in x) and j in x)
        assert p['z', reader] == prod
        assert p[pair(a, b)] == prod*int((i, j) in switch)
        assert p[out(a, alpha)] == int(i == 0 or i in x)-p[pair(a, b)]
        assert p[out(b, beta)] == int(j in x)-p[pair(a, b)]
    assert bits[groups[0][0]] and not any(bits[i] for i in range(m) if i not in active)
    return p, indiv, full


def external_cases(n, m):
    keys = list(combinations(range(n+1), 2))
    q = len(keys)
    # Spread on otherwise unused third ports, each falling back to its own
    # unused label. Also use clustered rows and move their fallbacks.
    for case in range(3):
        rows = [(3*i+2, i) if case == 0 else (i, 2*q+i if case == 1 else 0)
                for i in range(2*q)]
        if case == 2:
            rows[-1] = (9*m//2-1, m-1)
        yield dict(zip(keys, zip(rows[::2], rows[1::2])))


def replay(n, width):
    keys = list(combinations(range(n+1), 2))
    q = len(keys)
    m = 4*((2*(n+1)*(n-1)+4*q+3)//4)
    masks = [frozenset(k for k, t in zip(keys, code) if t)
             for code in product((0, 1), repeat=q)] if n == 3 else [
                 frozenset(), frozenset(keys), frozenset(keys[::2])]
    count = 0
    for ext in external_cases(n, m):
        plan = layout(n, m, ext, True)
        for mask in masks:
            images = {x: chart(n, m, plan, x, mask, width) for x in assignments(n)}
            d, _, _ = [coefficients({x: row[j] for x, row in images.items()}, n)
                       for j in range(3)]
            if not mask:
                baseline = d
            for e in keys:
                row = Counter(baseline[e])
                (a, alpha), (b, beta) = ext[e]
                if e in mask:
                    row.update({pair(a, b): 1, out(a, alpha): -1, out(b, beta): -1})
                assert row == Counter(d[e])
                if e[0]:
                    assert baseline[e] == {('z', plan[2][e][0]): 1}
            count += len(images)
    print("full charts", n, width, count)


def cubic():
    n, m = 3, 28
    external = next(external_cases(n, m))
    plan = layout(n, m, external, False)
    ((a, _), right) = external[1, 2]
    label = plan[0][3][0]
    external[1, 2] = ((a, label), right)
    plan = layout(n, m, external, False)
    table = {x: chart(n, m, plan, x, {(1, 2)}, 2) for x in assignments(n)}
    for j in (0, 1):
        coefficients({x: p[j] for x, p in table.items()}, n)
    values = {x: p[2]['cross', a, label] for x, p in table.items()}
    assert sum((-1)**(n-len(x))*v for x, v in values.items()) == -1
    print("nonport cubic coefficient", -1)


def local():
    for w in (1, 2):
        for x in (0, 1):
            for flags in product((0, 1), repeat=3):
                # No aggregate penalty on a zero bit. Inactive pin overwhelms
                # every possible own fallback, even at all three slots.
                loss = (2*(3-w)+1)*x-2*x*sum(flags[w:])
                assert loss >= x and (loss == 0) == (x == 0)
    for x, y, e in product((0, 1), repeat=3):
        # For fixed gate flags test all allowed pair/fallback states.
        options = [(t, a, b) for t, a, b in product((0, 1), repeat=3)
                   if t+a == x and t+b == y]
        scored = [(t-x*y if e else -t, (t, a, b)) for t, a, b in options]
        assert max(z for z, _ in scored) == 0
        assert [v for z, v in scored if z == 0] == [(e*x*y, x-e*x*y, y-e*x*y)]
    assert 1-2 < 0  # Unit inactive pin alone loses to a third-port fallback.
    print("inactive tables", 32, "gate states", 8)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    local()
    cubic()
    for n in (3, 4, 5, 6):
        for w in (1, 2):
            replay(n, w)
