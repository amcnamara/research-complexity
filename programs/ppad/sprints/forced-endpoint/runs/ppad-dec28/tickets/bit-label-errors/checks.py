"""Small synthetic checks for the relative error bounds. No external inputs."""
from collections import defaultdict
from math import exp, log, sqrt


def bit(x, i):
    return (x >> i) & 1


def pack(bits):
    return sum(v << i for i, v in enumerate(bits))


class Example:
    def __init__(self, n):
        self.n = n
        # Zero-based vertices. Word bit zero is colour. Edge indices start at 1.
        edges = [(i, (i + t) % n) for t in (0, 1) for i in range(n)]
        edges += [(i, (i + 2) % n) for i in range((n + 1) // 2)]
        self.m = 1 + len(edges)
        self.edges = dict(enumerate(edges, 1))
        self.pi = [next(k for k, (i, _) in self.edges.items() if i == t)
                   for t in range(n)]
        self.rho = [next(k for k, (i, j) in self.edges.items() if j == t and i)
                    for t in range(n)]
        self.layers = [[2 * pack((e[0] == 0) ^ bit(z, e[d]) for e in edges)
                        for z in range(1 << n)] for d in (0, 1)]
        a, b = map(set, self.layers)
        self.common = a & b
        self.answers = (a ^ b) - {0}
        assert 0 in a - b and self.s(0) in self.common and len(self.common) == 2
        assert len(self.answers) == (2 << n) - 5

    def s(self, x):
        return 2 * pack((i == 0) ^ bit(x, self.pi[j]) for i, j in self.edges.values())

    def p(self, x):
        return 2 * pack(bit(x, self.rho[i]) for i, _ in self.edges.values())


def cut_rows(words, mask):
    rows = defaultdict(set)
    for x in words:
        rows[x & mask].add(x & ~mask)
    return {prefix: frozenset(row) for prefix, row in rows.items()}


def width(words, order):
    mask, peak = 0, 1
    for j in order:
        mask |= 1 << j
        rows = cut_rows(words, mask)
        peak = max(peak, len(set(rows.values())) + (len(rows) < 1 << mask.bit_count()))
    return peak


def cap(table, d):
    names = [0] * d
    for i in range(d):
        changes = 0
        for x, y in enumerate(table):
            changes |= y ^ table[x ^ (1 << i)]
        for j in range(d):
            names[j] += bit(changes, j)
    return max(names)


def phase(n, t):
    eg = Example(n)
    # The prescribed cycle gives a choice using just 2t+1 left indices.
    pairs = [(n + 2*j + 2, 2*j + 3) for j in range(t)]
    controls = [i for pair in pairs for i in pair]
    for i, j in pairs:
        assert eg.edges[i][1] == eg.edges[j][1]
    assert len({eg.edges[i][0] for i in controls} - {0}) == 2*t
    # One zero suffix bit, the last position.
    d = eg.m + 1
    order = controls + [j for j in reversed(range(d)) if j not in controls]
    assert sorted(order) == list(range(d))
    masks = []
    for shore in (0, 1):
        pivots = {}
        for i in controls + list(eg.edges):
            pivots.setdefault(eg.edges[i][shore], i)
        tests = {}
        for i, e in eg.edges.items():
            j = pivots[e[shore]]
            if i != j and i not in controls:
                wanted = shore * ((e[0] == 0) ^ (eg.edges[j][0] == 0))
                tests[i] = (j, wanted)
        masks.append(tests)

    def change(x):
        branch = int(all(bit(x, i) == bit(x, j) for i, j in pairs))
        return x ^ sum(bit(x, j) << i for i, (j, _) in masks[branch].items())

    common = [change(x) for x in eg.common]

    def scan(y):
        last, equal, valid, same0, same1 = 0, True, True, True, True
        for pos, i in enumerate(order):
            value = bit(y, i)
            same0 &= value == bit(common[0], i)
            same1 &= value == bit(common[1], i)
            if pos < 2*t:
                if pos % 2:
                    equal &= value == last
                else:
                    last = value
            elif i in (0, eg.m):
                valid &= value == 0
            elif i in masks[int(equal)]:
                valid &= value == masks[int(equal)][i][1]
        return valid and not (same0 or same1)

    cube = range(1 << d)
    h = list(map(change, cube))
    assert h[0] == 0 and all(h[y] == x and (x ^ y) % 2 == 0 for x, y in enumerate(h))
    a = cap(h, d)
    assert a <= 2*t + 3
    f, g = ([h[func(h[y])] for y in cube] for func in (eg.s, eg.p))
    assert g[0] == 0 and f[0] != 0 and g[f[0]] == 0
    assert max(cap(f, d), cap(g, d)) <= a*a
    actual = {y for y in cube if y and ((g[f[y]] == y) != (f[g[y]] == y))}
    assert actual == {h[x] for x in eg.answers}
    claimed = {y for y in cube if scan(y)}
    assert not claimed - actual
    assert len(actual - claimed) == (1 << (n-t)) - 3
    assert not {h[x] for x in set(eg.layers[1]) - eg.common} - claimed
    w = width(claimed, order)
    assert w <= 32
    print("phase n t bits cap answers FP FN width", n, t, d, a, len(actual),
          len(claimed - actual), len(actual - claimed), w)

    # Left branch now uses identity. Put the two distinct left groups of
    # each selected pair next to one another in the order.
    masks[0].clear()
    row_order = [eg.edges[i][0] for i in controls]
    row_order += [v for v in range(n) if v not in row_order]
    rows = [[i for i, e in eg.edges.items() if e[0] == v] for v in row_order]
    by_row = [0, eg.m] + [j for row in rows for j in row]
    assert sorted(by_row) == list(range(d))
    firsts = {row[0] for row in rows}
    control_index = {i: j for j, i in enumerate(controls)}
    k = list(map(change, cube))
    assert k[0] == 0 and all(k[y] == x and (x ^ y) % 2 == 0 for x, y in enumerate(k))
    assert all(k[x] == h[x] for x in eg.common)
    b = cap(k, d)
    assert b <= 2*t + 2

    def scan_rows(y):
        stored, matched, first = 0, True, 0
        left, right, same0, same1 = True, True, True, True
        for i in by_row:
            value = bit(y, i)
            same0 &= value == bit(common[0], i)
            same1 &= value == bit(common[1], i)
            if i in (0, eg.m):
                left &= value == 0
                right &= value == 0
                continue
            if i in firsts:
                first = value
            else:
                left &= value == first
            if i in control_index:
                if control_index[i] % 2:
                    matched &= stored == value
                else:
                    stored = value
            if i in masks[1]:
                right &= value == masks[1][i][1]
        return (right if matched else left) and not (same0 or same1)

    target = {k[x] for x in eg.answers}
    accepted = {y for y in cube if scan_rows(y)}
    assert not accepted - target
    assert {k[y] for y in target - accepted} == {h[y] for y in actual - claimed}
    w2 = width(accepted, by_row)
    assert w2 <= 128
    print("row order cap width", b, w2)


def exact_rank(rows):
    """Fraction-free elimination, so this tests rank in characteristic zero."""
    basis = {}
    for row in rows.values():
        v = dict.fromkeys(row, 1)
        while v:
            j = max(v)
            if j not in basis:
                basis[j] = v
                break
            b = basis[j]
            v = {i: value for i in v.keys() | b.keys()
                 if (value := v.get(i, 0)*b[j] - b.get(i, 0)*v[j])}
    return len(basis)


def four_entries(words, mask):
    rows = cut_rows(words, mask)
    count = sum(len(a & b)**2 for a in rows.values() for b in rows.values())
    direct = sum(((x & mask) | (y & ~mask)) in words and
                 ((y & mask) | (x & ~mask)) in words for x in words for y in words)
    assert count == direct
    return count


def affine():
    eg = Example(3)
    m = eg.m

    def flags(x):
        left = eg.p(eg.s(x)) ^ x ^ eg.p(eg.s(0))
        right = eg.s(eg.p(x)) ^ x ^ eg.s(eg.p(0))
        return x | (left << m) | (right << (2*m))

    for name, encode in (("plain", lambda x: x), ("flags", flags)):
        if name == "plain":
            masks = set(range(1 << m))
        else:
            masks = {0}
            for order in (list(range(3*m)), [i + j*m for i in range(m) for j in range(3)],
                          list(reversed(range(3*m)))):
                mask = 0
                for j in order:
                    mask |= 1 << j
                    masks.add(mask)
        u, v = ({encode(x) for x in layer} for layer in eg.layers)
        f = {encode(x) for x in eg.answers}
        # A scan keeping one layer and another with both kinds of error.
        approx = (u - {min(u)}) | {encode(1)}
        for mask in masks:
            r_u, r_v = (exact_rank(cut_rows(layer, mask)) for layer in (u, v))
            assert exact_rank(cut_rows(f, mask)) <= r_u + r_v + 3
            for layer, rank in ((u, r_u), (v, r_v)):
                fourth = four_entries(layer, mask)
                assert fourth * rank == len(layer)**2
                for g in (v - u, approx, f):
                    w = exact_rank(cut_rows(g, mask))
                    assert len(layer & g)**4 <= w * len(g)**2 * fourth
        print("affine layer checks", name, len(masks), "cuts")


def shared_pin():
    eg = Example(9)
    base = (1 << eg.m) - 1
    n = 1 << eg.n
    t = 3
    count = 1 << t

    def label(z, start):
        return (z >> start) & 7

    def flags(x):
        # For either layer, bit 4 is label 3 and bits 7..9 are labels 6..8.
        return 0 if bit(x, 4) else label(x, 7)

    def change(y):
        return y ^ (flags(y) << eg.m)

    def pins(x):
        # Three labels 3,4,5. Only label 3 affects the helper checks.
        return label(x, 4)

    f = {change(x) for x in eg.answers}
    images = [[change(x) for x in layer] for layer in eg.layers]
    assert change(0) == 0 and all(change(change(x)) == x for x in eg.answers)
    for checked in (0, 1, 3):
        # At the cut before the helpers, deliberately reject the entire
        # zero-pin slice. Test just the first 'checked' helper identities.
        selected = (1 << checked) - 1
        g = {x | (y << eg.m) for x in eg.answers if pins(x)
             for y in range(count) if not (flags(x) ^ y) & selected}
        groups = defaultdict(set)
        for prefix, suffixes in cut_rows(g, base).items():
            groups[suffixes].add(prefix)
        rectangles = [{x | y for x in prefixes for y in suffixes}
                      for suffixes, prefixes in groups.items()]
        assert sum(map(len, rectangles)) == len(g) and set.union(*rectangles) == g
        lookup = {w: j for j, r in enumerate(rectangles) for w in r}
        false = len(g - f)
        crosses = 0
        for layer in images:
            assert all(y not in g for y in layer if not pins(y))
            # In each context labels 1,2 differ and the first raw bit is
            # one, excluding the other layer and the deleted source.
            def context(z):
                return bit(z, 1) and not bit(z, 2) and not bit(z, 3)

            assert all(y in f for z, y in enumerate(layer) if context(z))
            choices = []
            for r in rectangles:
                row = []
                for i in range(t):
                    kinds = [[y for z, y in enumerate(layer)
                              if context(z) and bit(z, 6+i) == v and y in r]
                             for v in range(2)]
                    left, right = kinds
                    recovered = set()
                    for u in left:
                        for v in right:
                            bad = (u & base) | (v & ~base)
                            rest = (v & base) | (u & ~base)
                            assert bad in r and rest in r and bad not in f
                            assert bit(change(bad), eg.m+i)
                            recovered.add((bad, rest))
                    assert len(recovered) == len(left) * len(right) <= len(r - f) * len(r)
                    crosses += len(recovered)
                    row.append(int(len(right) < len(left)))
                choices.append(row)
            choices.append([0]*t)  # rejected state
            actual = [lookup.get(y, len(rectangles)) for y in layer]
            hits = [[int(context(z) and bit(z, 6+i) == choices[actual[z]][i])
                     for z in range(n)] for i in range(t)]
            missed = len((set(layer) & f) - g)
            for i in range(t):
                assert sum(hits[i]) <= missed + sqrt(false * len(g))
            for row in choices:
                moment = sum(exp(t/4 - sum(bit(z, 6+i) == row[i] for i in range(t)))
                             if context(z) else 1 for z in range(n)) / n
                assert moment <= 1 + 1e-12
            deficit = sum((t/4 if context(z) else 0) - sum(h[z] for h in hits)
                          for z in range(n)) / n
            assert deficit <= log(len(choices)) + 1e-12

            # Each surviving check has one free bit. Inspect every pin slice.
            slices = []
            for p in range(8):
                words = {y for y in layer if pins(y) == p}
                assert len(words) == n // 8
                active = not bit(p, 0)
                fourth = four_entries(words, base)
                assert fourth * (count if active else 1) == len(words)**2
                assert len(words & g)**4 <= len(rectangles) * len(g)**2 * fourth
                slices.append((active, len(words & g)))
            assert slices[0] == (True, 0)
            assert any(active and good == n // 8 for active, good in slices)
        print("shared pin checked, FP, FN, crossed pairs", checked, false, len(f-g), crosses)


def main():
    if not __debug__:
        raise SystemExit("run with assertions enabled")
    for n, t in ((3, 1), (4, 1), (5, 1), (5, 2), (6, 2)):
        phase(n, t)
    affine()
    shared_pin()


if __name__ == "__main__":
    main()
