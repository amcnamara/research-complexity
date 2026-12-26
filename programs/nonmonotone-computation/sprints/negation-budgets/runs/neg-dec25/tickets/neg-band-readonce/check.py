"""Finite semantic controls for the BAND tree calculation. Standard library only."""
from collections import Counter
from functools import cache
from itertools import product
from math import prod


def inc(f, n):
    return all(f >> (x | 1 << i) & 1
               for x in range(1 << n) if f >> x & 1 for i in range(n))


def small_guards():
    return [f for f in range(256) if inc(f, 3)]


def patch():
    family = small_guards()
    legal = partial_fail = 0
    for h, j, a, b in product(family, repeat=4):
        if a & ~b:
            continue
        for is_or in (True, False):
            g = h | j if is_or else h & j
            f = a | (b & ~g)
            if not inc(f, 3):
                continue
            legal += 1
            partial_fail += not inc(a | (b & ~h), 3)
            if is_or:
                z = (a | j) | ((b | j) & ~h)
                assert z == f | j and a & ~z == 0 and a | (z & ~j) == f
            else:
                z = (a & j) | ((b & j) & ~h)
                assert z == f & j and z & ~b == 0 and z | (b & ~j) == f
            assert inc(z, 3)
    assert partial_fail
    print("legal patches, naive partial failures", legal, partial_fail)


def trees(lo, n):
    if n == 1:
        yield lo
    for k in range(1, n):
        for l, r, gate in product(trees(lo, k), trees(lo+k, n-k), ("or", "and")):
            yield gate, l, r


def evaluate(t, word):
    if isinstance(t, int):
        return bool(word & 1 << t)
    gate, l, r = t
    a, b = evaluate(l, word), evaluate(r, word)
    return a | b if gate == "or" else a & b


def boundary(vals, n, yes):
    return {x for x, v in enumerate(vals) if v == yes and
            all(vals[x ^ 1 << i] != yes for i in range(n)
                if bool(x & 1 << i) == yes)}


def wires(tree, red):
    """Return coalesced occurrence masks and an actual binary gate netlist."""
    @cache
    def slots(t):
        if isinstance(t, int):
            m = 1 << t
            return {m & red}, {m & ~red}
        gate, left, right = t
        a, b = slots(left)
        c, d = slots(right)
        if gate == "or":
            return a | c, {i | j for i in b for j in d}
        return {i | j for i in a for j in c}, b | d

    p, q = slots(tree)
    ps = {u: i for i, u in enumerate(sorted(p))}
    qs = {d: i for i, d in enumerate(sorted(q), len(p))}
    ops = []

    def emit(t, a, b):
        if isinstance(t, int):
            is_red = bool(red & 1 << t)
            ops.append((is_red, next(iter(a.values())), next(iter(b.values()))))
            return len(p) + len(q) + len(ops) - 1
        gate, h, j = t
        ph, qh = slots(h)
        pj, qj = slots(j)
        if gate == "or":
            aj = {u: a[u] for u in pj}
            bj = {d: emit(h, {u: a[u] for u in ph},
                          {e: b[d | e] for e in qh}) for d in qj}
        else:
            aj = {u: emit(h, {v: a[u | v] for v in ph},
                          {e: b[e] for e in qh}) for u in pj}
            bj = {d: b[d] for d in qj}
        return emit(j, aj, bj)

    output = emit(tree, ps, qs)
    assert output == len(p) + len(q) + len(ops) - 1
    return ps, qs, ops


def extremes(n, g, ps, qs):
    # Pack one full truth table for each slot. All passing replies
    # dominate the first vector, all failing replies lie below the second.
    def bits(f):
        return sum(int(f(x)) << x for x in range(1 << n))

    yield ([bits(lambda x: g[x | u]) for u in ps],
           [bits(lambda x: not (x & d)) for d in qs], (1 << (1 << n))-1)
    yield ([bits(lambda x: bool(u & ~x)) for u in ps],
           [bits(lambda x: g[x & ~d]) for d in qs], 0)


def trace():
    shapes = nets = gates = 0
    for n in range(1, 6):
        full = (1 << n)-1
        for t in trees(0, n):
            shapes += 1
            g = [evaluate(t, x) for x in range(1 << n)]
            ones = boundary(g, n, True)
            zeros = boundary(g, n, False)
            for red in range(1 << n):
                ps, qs, ops = wires(t, red)
                assert ps.keys() == {m & red for m in ones}
                assert qs.keys() == {(full ^ z) & ~red for z in zeros}
                assert len(ops) <= n*len(ps)*len(qs)
                for a, b, expected in extremes(n, g, ps, qs):
                    data = a+b
                    for is_and, i, j in ops:
                        data.append(data[i] & data[j] if is_and else data[i] | data[j])
                    assert data[-1] == expected
                nets += 1
                gates += len(ops)
    print("trees, colored nets, binary gates", shapes, nets, gates)


def bit_positions(m):
    return [1 << i for i in range(m.bit_length()) if m >> i & 1]


def weighted(repeated):
    """Rows (1,2,3), (2,2), (1,1). Exact products replace real logarithms."""
    n = 8 if repeated else 12
    labels = iter([1 << (i % n) for i in range(12)])
    rows = [[sum(next(labels) for _ in range(r)) for r in shape]
            for shape in ((1, 2, 3), (2, 2), (1, 1))]
    terms = []
    ps = {0}
    for row, cap in zip(rows, [3, 2, 1]):
        tests = []
        for chosen in product([False, True], repeat=len(row)):
            inside = [c for c, b in zip(row, chosen) if b]
            outside = [c for c, b in zip(row, chosen) if not b]
            if any(c.bit_count() == 1 for c in outside):
                continue
            if prod(c.bit_count() for c in inside) > cap:
                continue
            masks = {sum(ports) for ports in product(*map(bit_positions, inside))}
            tests.append((outside, masks))
            ps |= masks
        terms.append(tests)

    def union(items):
        out = 0
        for item in items:
            out |= item
        return out

    patterns = list(product(*[[0]+[c for c in row if c.bit_count() > 1]
                              for row in rows]))
    qs = {union(w) for w in patterns}
    vals = [any(all(x & c for c in row) for row in rows) for x in range(1 << n)]
    for x, high in enumerate(vals):
        for passing in (True, False):
            a = {u: vals[x | u] if passing else bool(u & ~x) for u in ps}
            b = {d: not (d & x) if passing else vals[x & ~d] for d in qs}
            passed = [any(all(x & c for c in outside) and all(a[u] for u in mask)
                          for outside, mask in tests) for tests in terms]
            hit = any(b[union(w)] and all(c or ok for c, ok in zip(w, passed))
                      for w in patterns)
            if passing and not high:
                assert hit
            assert (a[0] or hit) == passing
    print("rows, repeated, words, insertions, patterns", repeated, len(vals), len(ps), len(patterns))


def four_ports():
    # Independent, equiprobable (x,y) pairs in three four-port blocks.
    pairs = [(x, i | j) for i in [1, 2] for j in [4, 8] for x in (i, j)]
    xy = [(sum(a << (4*i) for i, (a, b) in enumerate(z)),
           sum(b << (4*i) for i, (a, b) in enumerate(z))) for z in product(pairs, repeat=3)]
    lx, ly, cw, dw = Counter(), Counter(), Counter(), Counter()
    for x, y in xy:
        lx[x] += 1
        ly[y] += 1
        # Enlarging a lower query to include x preserves being high and
        # contained in y. The dual reduction holds on the upper side.
        m = x ^ y
        while True:
            w = x | m
            cw[x, w] += 1
            dw[y, w] += 1
            if not m:
                break
            m = (m-1) & (x ^ y)

    def blocks(w):
        return sum(1 << i for i in range(3)
                   if w & (3 << (4*i)) and w & (12 << (4*i)))

    checks = 0
    for k in small_guards():
        if k in (0, 255):
            continue
        a = min(x.bit_count() for x in range(8) if k >> x & 1)
        b = min(3-x.bit_count() for x in range(8) if not k >> x & 1)
        for (x, w), mass in cw.items():
            if k >> blocks(w) & 1:
                assert mass << a <= lx[x]
                checks += 1
        for (y, w), mass in dw.items():
            if not k >> blocks(w) & 1:
                assert mass << b <= ly[y]
                checks += 1
    print("ordered pairs, conditional inequalities", len(xy), checks)


if __name__ == "__main__":
    patch()
    trace()
    weighted(False)
    weighted(True)
    four_ports()
