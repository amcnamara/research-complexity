"""Fixed examples with no individually retained products.
Check complete correlation charts by sparse interpolation.
"""
from collections import Counter
from itertools import combinations, product
from paired import assignments, coefficients, data, out, pair


def local():
    for x, y in product(range(2), repeat=2):
        rows = [(a, d, b, c) for a, d, b, c in product(range(2), repeat=4)
                if a+d == x and a+b == y and d+c == 1-y]
        assert rows == [(x*y, x-x*y, y-x*y, 1-x-y+x*y)]
    for x, count, bad in product(range(2), range(4), range(4)):
        if count <= 1+bad:
            assert 3*bad+3*x-2*x*count >= bad+x
    assert 3-2*2 == -1
    print("reader tables", 4, "two legal own exits save one")


def plan(n, m, ext):
    outside = {r for p in ext.values() for r, _ in p}
    banned = {r//3 for r in outside if r < 3*m}
    banned.update(fallback for p in ext.values() for _, fallback in p)
    available = iter(i for i in range(m) if i not in banned)
    groups = [[next(available) for _ in range(2*n+i-2)] for i in range(n+1)]
    live = {b for g in groups for b in g}
    assert len(live) == 2*(n+1)*(n-1)+len(ext)
    free = iter(r for r in range(9*m//2) if r//3 not in live and r not in outside)
    packets = {}
    for i, group in enumerate(groups):
        ports = [3*group[0]+1]+[3*g for g in group]+[3*group[-1]+2]
        for j in range(n+1):
            if j != i:
                count = 2+int(i > j)
                packets[i, j], ports = ports[:count], ports[count:]
        assert not ports
    idle = [b for b in range(m) if b not in live]
    fixed = {r: idle[int(r//3 == idle[0])] for r in range(9*m//2)}
    readers = {e: tuple(next(free) for _ in range(4)) for e in ext}
    return groups, packets, readers, fixed


def point(m, ext, spec, x, word):
    groups, packets, readers, fixed = spec
    bits = [0]*m
    selected, exits, seen = set(), {}, set()
    live = set()

    def join(a, b):
        selected.add(pair(a, b))
        seen.update((a, b))

    def leave(a, i):
        exits[a] = i
        seen.add(a)

    def gate(b, r):
        if bits[b//3]:
            leave(b, b//3)
        else:
            join(b, r)

    for i, group in enumerate(groups):
        for b in group:
            bits[b] = int(i == 0 or i in x)
            live.add(b)
        for a, b in zip(group, group[1:]):
            if bits[b]:
                leave(3*a+2, a)
                leave(3*b+1, b)
            else:
                join(3*a+2, 3*b+1)
    for (i, j), ((u, alpha), (v, beta)) in ext.items():
        g, left = packets[i, j]
        h, t, right = packets[j, i]
        a, b, c, bridge = readers[i, j]
        gate(g, a)
        gate(h, b)
        gate(t, bridge)
        if bridge not in seen:
            join(bridge, c)
        if a not in seen:
            join(a, b if b not in seen else c)
        for r in (b, c):
            if r not in seen:
                leave(r, fixed[r])
        gate(left, u)
        gate(right, v)
        if u not in seen and v not in seen and (i, j) in word:
            join(u, v)
        if u not in seen:
            leave(u, alpha)
        if v not in seen:
            leave(v, beta)

    for r in range(9*m//2):
        if r not in seen:
            leave(r, fixed[r])
    base, indiv, full = data(m, bits, selected, exits, 0)
    xor = sum(bits[b] ^ int(exits.get(3*b+j) == b)
              for b in range(m) for j in range(3))
    own = sum(r//3 == z for r, z in exits.items())
    k = xor-own
    assert k == 3*sum(bits)-2*base['aggregate']
    assert k == -sum(exits.get(3*b+j) == b for b in live for j in range(3))
    row = Counter({key: val for key, val in base.items()
                   if key != 'aggregate' and key[0] != 'x'})
    row['K'] = k
    for (i, j), (a, b, c, bridge) in readers.items():
        prod = int((i == 0 or i in x) and j in x)
        assert row[pair(a, b)] == prod
        ((u, alpha), (v, beta)) = ext[i, j]
        assert row[pair(u, v)] == prod*int((i, j) in word)
    return row, base, indiv, full


def test(n):
    edges = list(combinations(range(n+1), 2))
    q = len(edges)
    m = 4*((2*(n+1)*(n-1)+5*q+3)//4)
    samples = 0
    for case in range(3):
        # Distinct unused port groups, repeated targets, then concentrated
        # groups allowed in the raw-bit version (non-own exits here).
        if case == 0:
            rows = [(3*i+1, i) for i in range(2*q)]
        elif case == 1:
            rows = [(3*i, 0) for i in range(2*q)]
        else:
            rows = [(i, 2*q+i) for i in range(2*q)]
        ext = dict(zip(edges, zip(rows[::2], rows[1::2])))
        spec = plan(n, m, ext)
        words = list(product((0, 1), repeat=q)) if n == 3 else [
            [0]*q, [1]*q, [j % 2 for j in range(q)]]
        for word in words:
            enabled = {e for e, value in zip(edges, word) if value}
            images = {x: point(m, ext, spec, x, enabled) for x in assignments(n)}
            charts = [coefficients({x: p[j] for x, p in images.items()}, n) for j in range(4)]
            samples += len(images)
            if not enabled:
                baseline = charts
            for table, zero in zip(charts, baseline):
                for e, delta in table.items():
                    ((a, u), (b, v)) = ext[e]
                    target = Counter(zero[e])
                    if e in enabled:
                        target.update({pair(a, b): 1, out(a, u): -1, out(b, v): -1})
                    assert target == Counter(delta)
    print("availability", n, m, samples)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    local()
    for n in (3, 4, 5, 6):
        test(n)
