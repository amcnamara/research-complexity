"""Exhaustive finite checks of the two different wire charges."""
from itertools import product


class Net:
    """Integer literals, positive IDs, sign denotes polarity on the wire."""
    def __init__(self, n):
        self.n = n
        self.gates = {}
        self.level = {i: 0 for i in range(1, 3*n+1)}

    def gate(self, ctrl, *src):
        k = len(self.level)+1
        self.level[k] = 1+max(self.level[abs(p)] for p in src)
        self.gates[k] = (ctrl, src)
        return k

    def evaluate(self, x, y, shift):
        v = dict(enumerate(x+y+tuple(int(i == shift) for i in range(self.n)), 1))
        win = {}
        for k, (ctrl, src) in self.gates.items():
            win[k] = next((j for j, p in enumerate(src, 1)
                           if v[abs(p)] ^ int(p < 0) == ctrl), 0)
            v[k] = ctrl if win[k] else 1-ctrl
        return v, win

    def cuts(self, roots, cap):
        return set(roots) | {k for k, (_, src) in self.gates.items()
                             if self.level[k] >= 2 and len(src) > cap}

    def paths(self, marks):
        paths = {}
        for k in self.level:
            if k in marks:
                paths[k] = []
            elif self.level[k] <= 1:
                paths[k] = [k]
            else:
                paths[k] = [q for p in self.gates[k][1] for q in paths[abs(p)]]
        return paths


def shift_network(n):
    g = Net(n)
    read = []
    for i in range(n):
        cells = [g.gate(0, 1+(i+r) % n, 2*n+1+r) for r in range(n)]
        read.append(g.gate(1, *cells))
    # A real shared nonlinear gate, used twice for each answer.
    control = g.gate(0, *read[:2])
    outputs = [g.gate(1, g.gate(0, u, control), g.gate(0, u, -control)) for u in read]
    return g, outputs


def toggle(x, i):
    return x[:i]+(1-x[i],)+x[i+1:]


def check_reads(n):
    g, outputs = shift_network(n)
    tests = hits = low = 0
    for cap in (1, 2, n):
        marks = g.cuts([], cap)-set(outputs)
        paths = g.paths(marks)
        for shift in range(n):
            for x in product((0, 1), repeat=n):
                a, _ = g.evaluate(x, (0,)*n, shift)
                for i, out in enumerate(outputs):
                    j = (i+shift) % n
                    b, _ = g.evaluate(toggle(x, j), (0,)*n, shift)
                    tests += 1
                    assert a[out] == x[j] and a[out] != b[out]
                    if any(a[h] != b[h] for h in marks):
                        hits += 1
                    else:
                        assert any(a[q] != b[q] for q in paths[out])
                        low += 1
    assert hits and low
    print('vector', tests, 'edges,', hits, 'marked,', low, 'low')


def relation(n, variant):
    g = Net(n)
    clauses = []
    if variant == 0:
        for i, shift in product(range(n), repeat=2):
            y, x, s = n+i+1, 1+(i+shift) % n, 2*n+shift+1
            clauses.extend([g.gate(1, -s, x, -y), g.gate(1, -s, -x, y)])
    else:
        for i in range(n):
            y = n+i+1
            bit = g.gate(1, *(g.gate(0, 1+(i+r) % n, 2*n+1+r) for r in range(n)))
            clauses.extend([g.gate(1, bit, -y), g.gate(1, -bit, y)])
    return g, g.gate(0, *clauses)


def check_relation(n):
    codes = pairs = masked = tests = 0
    for mode, cap in product((0, 1), (1, 2, n, n+1)):
        g, out = relation(n, mode)
        # Also mark the implication clauses while leaving the multiplexer
        # gates unmarked. Paired flips can then change only priority indices.
        extra = [abs(v) for v in g.gates[out][1]] if cap > n else []
        marks = sorted(g.cuts([out]+extra, cap))
        paths = g.paths(marks)
        for s in range(n):
            for x in product((0, 1), repeat=n):
                y = x[s:]+x[:s]
                a, ka = g.evaluate(x, y, s)
                for i in range(n):
                    tests += 1
                    z = toggle(x, (s+i) % n)
                    b, _ = g.evaluate(z, y, s)
                    c, kc = g.evaluate(z, toggle(y, i), s)
                    assert a[out] == c[out] == 1 and b[out] == 0
                    if any(ka[v] != kc[v] for v in marks):
                        masked += all(a[v] == c[v] for v in marks)
                        codes += 1
                        continue
                    v = next(v for v in marks if a[v] != b[v])
                    children = g.gates[v][1]
                    if ka[v]:
                        child = abs(children[ka[v]-1])
                    else:
                        child = next(abs(u) for u in children if a[abs(u)] != b[abs(u)])
                    assert a[child] == c[child] != b[child]
                    assert any(a[t] != b[t] for t in paths[child])
                    assert any(b[t] != c[t] for t in paths[child])
                    pairs += 1
    assert codes and pairs and masked
    print('paired', tests, 'edges,', codes, 'index changes,', masked,
          'invisible in marked values,', pairs, 'common children')


def check_claims():
    # A bottom conjunction with each variable absent, positive or negative.
    # Repeated literals add nothing. Contradictions cost zero.
    n = 3
    literals = list(product((-1, 0, 1), repeat=2*n))
    edges = []
    for s in range(n):
        for i in range(n):
            for x in product((0, 1), repeat=n):
                y = x[s:]+x[:s]
                z = toggle(x, (s+i) % n)
                edges.append((x+y, z+y, z+toggle(y, i)))
    first, second = [], []
    for term in literals:
        def test(w):
            return all(l == 0 or (l > 0) == bool(bit) for l, bit in zip(term, w))
        left = right = 0
        for idx, (a, b, c) in enumerate(edges):
            mid = test(b)
            left |= int(test(a) != mid) << idx
            right |= int(mid != test(c)) << idx
        first.append(left)
        second.append(right)
    most = max((x & y).bit_count() for x in first for y in second)
    assert most <= 16*(1 << n)
    print('ordered terminal pairs', len(first)*len(second), 'max integrated charge',
          most, '/', 1 << n)


if __name__ == '__main__':
    check_reads(5)
    check_relation(5)
    check_claims()
