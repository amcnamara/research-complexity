"""Small structural controls for short paths and the shared physical selector."""
from collections import Counter
from itertools import product


def signs(n, left, right):
    assert n >= 3
    return [left, left ^ 1] + [right ^ ((n-i) & 1) for i in range(2, n+1)]


def wire_checks():
    total = 0
    for n in range(3, 11):
        for left, right in product(range(2), repeat=2):
            a = signs(n, left, right)
            accepted = set()
            for row in product(range(2), repeat=n+1):
                total += 1
                dec = [r ^ s for r, s in zip(row, a)]
                fails = [i for i in range(n) if dec[i] != dec[i+1]]
                if not fails:
                    accepted.add(row)
                    assert row[0] != row[1] and row[-2] != row[-1]
                    assert all(sum(row[i:i+3]) <= 2 for i in range(n-1))
            assert accepted == {tuple(b ^ s for s in a) for b in range(2)}
            for j in range(n):
                row = [s ^ int(i > j) for i, s in enumerate(a)]
                assert row[0] == left and row[-1] != right
                assert [i for i in range(n) if row[i] ^ row[i+1] != a[i] ^ a[i+1]] == [j]
    print("wire words", total)


def odd(rows):
    vals = set()
    for mask in range(1, 1 << len(rows)):
        if mask.bit_count() % 2:
            vals.add(tuple(sum(row[j] for k, row in enumerate(rows) if mask >> k & 1) % 2
                           for j in range(len(rows[0]))))
    return vals


def network():
    # First and last site of each wire are terminals.
    # x0 can feed two parity checks, x1 and x2 feed one each, x3 is unused.
    edges = [('x0', 'copy'), ('copy', 'a'), ('copy', 'b'), ('x1', 'a'),
             ('x2', 'b'), ('pin', 't'), ('t', 'a'), ('t', 'b'), ('x3', 'sink')]
    inc = {v: [i for i, e in enumerate(edges) if v in e] for edge in edges for v in edge}
    masks = {v: (1, 0, 0) if v in ('copy', 't') else (0,)*len(es)
             for v, es in inc.items()}
    seq = [signs(3+i, masks[u][inc[u].index(i)], masks[v][inc[v].index(i)])
           for i, (u, v) in enumerate(edges)]
    physical = []
    for i, (u, v) in enumerate(edges):
        path = [u] + [(i, j) for j in range(len(seq[i])-1)] + [v]
        physical.extend(zip(path, path[1:]))

    def allowed(v, x, row):
        z = tuple(b ^ s for b, s in zip(row, masks[v]))
        if v.startswith('x'):
            return z[0] <= x[int(v[1:])]
        if v in ('copy', 't'):
            return len(set(z)) == 1
        if v in ('a', 'b'):
            return sum(z) % 2 == 0
        return v == 'sink' or z == (1,)

    yes = rows = repairs = 0
    base = None
    for x in product(range(2), repeat=4):
        tables = {v: [r for r in product(range(2), repeat=len(inc[v])) if allowed(v, x, r)]
                  for v in inc}
        for vals in tables.values():
            assert set(vals) == odd(vals) and (1, 1, 1) not in vals
        for s in seq:
            for p, q in zip(s, s[1:]):
                vals = [(p, q), (1-p, 1-q)]
                assert set(vals) == odd(vals)
        size = sum(map(len, tables.values())) + sum(2*(len(s)-1) for s in seq)
        if base is None:
            base = size
        assert size == base + sum(x)

        def fits(labels):
            for v, wires in inc.items():
                row = tuple(labels[i][0 if edges[i][0] == v else -1] for i in wires)
                if row not in tables[v]:
                    return False
            return True

        count = 0
        for bits in product(range(2), repeat=len(edges)):
            labels = [[s ^ b for s in word] for word, b in zip(seq, bits)]
            if not fits(labels):
                continue
            count += 1
            active = [e for e, on in zip(physical, sum(labels, [])) if on]
            deg = Counter(v for e in active for v in e)
            assert max(deg.values()) <= 2
            assert all(deg[u] + deg[v] <= 3 for u, v in active)
        assert bool(count) == bool(x[0] or x[1] and x[2])
        yes += bool(count)
        rows += count

        # Join the pin 1 to the homogeneous zero choice beyond an unseen site.
        i = edges.index(('pin', 't'))
        for j in range(len(seq[i])-1):
            labels = [s.copy() for s in seq]
            labels[i] = [s ^ int(k <= j) for k, s in enumerate(seq[i])]
            assert fits(labels)
            assert [(e, k) for e, word in enumerate(labels) for k in range(len(word)-1)
                    if word[k] ^ word[k+1] != seq[e][k] ^ seq[e][k+1]] == [(i, j)]
            repairs += 1
    print("network words", 16, "yes", yes, "rows", rows, "repairs", repairs, "base", base)


def selectors(p):
    # Truth columns over all raw port words. All uncounted operations below
    # define the layout, the input columns or the independent test oracle.
    count = 1 << p
    top = (1 << count) - 1
    raw = [sum(1 << z for z in range(count) if z >> i & 1) for i in range(p)]
    gates = Counter()

    def meet(a, b):
        gates['binary'] += 1
        return a & b

    def join(ts):
        it = iter(ts)
        a = next(it, 0)
        for b in it:
            a |= b
            gates['binary'] += 1
        return a

    def invert(a):
        gates['not'] += 1
        return top ^ a

    T = [top]
    for x in raw:
        T = [top] + [join((a, meet(b, x))) for a, b in zip(T[1:]+[0], T)]
    assert gates['binary'] == p*(p+1)
    tests = 0
    for w0 in range(1, p+2):
        for w in range(1, p+2):
            gates.clear()
            starts = [i for j in range(0, p+1, w0)
                      for i in range(j, min(p+1, j+w0), w)]
            r = len(starts)
            k = (r-1).bit_length()
            live = [top]
            for depth in range(k):
                jump = 1 << (k-1-depth)
                cuts = [(2*i+1)*jump for i in range(len(live))]
                bit = join(meet(flag, T[starts[j]] if j < r else 0)
                           for flag, j in zip(live, cuts))
                signs_for_level = (invert(bit), bit)
                live = [meet(flag, b) for flag in live for b in signs_for_level]
            assert gates['not'] == k and gates['binary'] <= 4*((1 << k)-1)
            coarse = [join(flag for s, flag in zip(starts, live) if s//w0 == j)
                      for j in range(p//w0+1)]
            bits = [join(flag for s, flag in zip(starts, live) if (p-s) >> i & 1)
                    for i in range(p.bit_length())]
            assert gates['binary'] <= 4*((1 << k)-1) + r*(1+p.bit_length())
            for z in range(count):
                t = z.bit_count()
                assert [i for i, b in enumerate(coarse) if b >> z & 1] == [t//w0]
                assert sum(b >> z & 1 for b in live) == 1
                shift = sum((b >> z & 1) << i for i, b in enumerate(bits))
                assert 0 <= t + shift - p < w
                tests += 1
    return tests


if __name__ == "__main__":
    wire_checks()
    network()
    print("selector comparisons", sum(selectors(p) for p in range(1, 13)))
