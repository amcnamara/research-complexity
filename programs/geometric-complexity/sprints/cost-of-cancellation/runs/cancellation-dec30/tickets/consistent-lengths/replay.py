"""Exact signed DAG for the length-price part of routing.md, one pair.

Uses Batcher's odd-even sorting network on small instances. No adaptive
indices. Each input has a common integer scale so all affine divisions
in the forward pass are exact. Reverse weights use rational arithmetic.
"""

from fractions import Fraction
from functools import reduce
from itertools import product, combinations
from random import Random


class Wire:
    def __init__(self, tape, op, i, j=0):
        self.tape = tape
        self.key = len(tape)
        tape.append((op, i, j))

    def __add__(self, other):
        return Wire(self.tape, "+", self.key, other.key)

    def __sub__(self, other):
        return Wire(self.tape, "-", self.key, other.key)

    def __rmul__(self, scalar):
        return Wire(self.tape, "*", self.key, scalar)

    def __truediv__(self, scalar):
        return Wire(self.tape, "/", self.key, scalar)

    def pos(self):
        return Wire(self.tape, "h", self.key)


def larger(a, b):
    return a + (b-a).pos()


def smaller(a, b):
    return a - (a-b).pos()


def top(values):
    return reduce(larger, values)


def forward(tape, inputs, policy=None):
    vals = []
    for g, (op, i, j) in enumerate(tape):
        if op == "x":
            z = inputs[i]
        elif op == "+":
            z = vals[i] + vals[j]
        elif op == "-":
            z = vals[i] - vals[j]
        elif op == "*":
            z = vals[i] * j
        elif op == "/":
            z, remainder = divmod(vals[i], j)
            assert not remainder
        else:
            assert op == "h"
            z = vals[i] if (policy[g] if policy is not None else vals[i] > 0) else 0
        vals.append(z)
    return vals


def switches(tape, values, output, base):
    """Return exact adjoint times switched slot and input gradient."""
    adj = [0] * len(tape)
    adj[output.key] = 1
    z, grad = {}, {}
    for g in reversed(range(len(tape))):
        w = adj[g]
        if not w:
            continue
        op, i, j = tape[g]
        if op == "x":
            grad[i] = w
        elif op == "+" or op == "-":
            adj[i] += w
            adj[j] += w if op == "+" else -w
        elif op == "*":
            adj[i] += j*w
        elif op == "/":
            adj[i] += Fraction(w, j)
        else:
            bit = int(values[i] > 0)
            if bit != base[g]:
                z[g] = w * (bit-base[g])
            adj[i] += bit*w
    return z, grad


def sorter(wires, record):
    """Ascending odd-even merges. Omitted final wires are positive infinity."""
    a = list(wires)
    path = []

    def compare(i, j):
        if j < len(a):
            h = (a[i]-a[j]).pos()
            a[i], a[j] = a[i]-h, a[j]+h
            if record:
                path.append((i, j, h))

    def merge(lo, n, step):
        if step*2 >= n:
            compare(lo, lo+step)
        else:
            merge(lo, n, 2*step)
            merge(lo+step, n, 2*step)
            for i in range(lo+step, lo+n-step, 2*step):
                compare(i, i+step)

    def sort(lo, n):
        if n > 1:
            sort(lo, n//2)
            sort(lo+n//2, n//2)
            merge(lo, n, 1)

    sort(0, 1 << (len(a)-1).bit_length())
    return a, path


def coverage(intervals, markers, zero):
    starts, path = sorter([a for a, _ in intervals] + markers, True)
    ends, _ = sorter([b for _, b in intervals] + markers, False)
    out, total = [], zero
    for a, b in zip(starts, ends):
        out.append(total)
        total = total + (b-a)
    for i, j, h in reversed(path):
        transfer = smaller(out[j]-out[i], h)
        out[i], out[j] = out[i]+transfer, out[j]-transfer
    return out[len(intervals):]


def markers(scores, priorities, H, R, zero):
    p = len(scores)-1
    d = [3*smaller(H, u.pos()) for u in priorities]
    grid = [i*H for i in range(3*R+1)]
    starts, acc = [], zero
    for length in d:
        starts.append(acc)
        acc = acc + length

    def tag(bounds):
        left, right = [], []
        for s, length, bound in zip(starts, d, bounds):
            v = smaller(length/2, bound)
            left.append((s, s+v))
            right.append((s+length-v, s+length))
        return [a-b for a, b in zip(coverage(left, grid, zero),
                                    coverage(right, grid, zero))]

    return list(zip(tag([H]*(p+1)), tag([(i*H)/p for i in range(p+1)]),
                    tag([(a+H)/2 for a in scores])))


def read_all(receiving, requests, H, zero):
    p = len(receiving)-1
    spans = [(4*i*H, 4*i*H+b+H) for i, b in enumerate(receiving)]
    grid = [4*p*index for _, index, _ in requests]
    prefix = coverage(spans, grid+[w+2*H for w in grid], zero)
    return [2*price-H + (prefix[i+len(grid)]-prefix[i]-H) - 8*p*(H-v)
            for i, (v, _, price) in enumerate(requests)]


def masks(p):
    """A strength-two family for the finite tests."""
    full = set(range(1, p+1))
    result = [set(), full]
    for k in range((p-1).bit_length()):
        bits = {i for i in full if (i-1) >> k & 1}
        result.extend([bits, full-bits])
    for i, j in combinations(full, 2):
        assert len({(i in s, j in s) for s in result}) == 4
    return result


class Pair:
    def __init__(self, p, modes, R):
        self.p, self.modes = p, modes
        self.tape = []
        self.d = p*p + modes*(2*p+1) + 2
        raw = [Wire(self.tape, "x", i) for i in range(self.d)]
        zero = 0*raw[0]
        C = [[zero]*(p+1)] + [[zero]+raw[i*p:(i+1)*p] for i in range(p)]
        start = p*p
        X, Y, offsets = [], [], []
        for _ in range(modes):
            X.append([zero]+raw[start:start+p])
            Y.append([zero]+raw[start+p:start+2*p])
            offsets.append(raw[start+2*p])
            start += 2*p+1
        t = top(larger(c, zero-c) for row in C for c in row)
        H = 2*t
        mx, my = list(map(top, X)), list(map(top, Y))
        x = [[larger(zero-H, v-mx[k]) for v in row] for k, row in enumerate(X)]
        y = [[larger(zero-H, v-my[k]) for v in row] for k, row in enumerate(Y)]
        estimates = [[] for _ in X]

        def private(a, b, table, orig, best):
            requests, owners = [], []
            for k, row in enumerate(orig):
                high = top([t, mx[k], my[k]])
                for u in ([2*(3*t+v-best[k]) for v in row],
                          [zero]+[32*v+8*t for v in row[1:]],
                          [zero]+[32*v-16*high for v in row[1:]]):
                    group = markers(a[k], u, H, R, zero)
                    requests.extend(group)
                    owners.extend([k]*len(group))
            for j, col in enumerate(zip(*table)):
                for k, value in zip(owners, read_all(col, requests, H, zero)):
                    estimates[k].append(value+b[k][j])

        private(x, y, C, X, mx)
        private(y, x, list(zip(*C)), Y, my)
        requests, indices = [], []
        for i, row in enumerate(C):
            u = [8*c-(16*t)/3 for c in row]
            group = markers(row, u, H, R, zero)
            requests.extend(group)
            indices.extend([i]*len(group))
        for k in range(modes):
            for i, value in zip(indices, read_all(y[k], requests, H, zero)):
                estimates[k].append(value+x[k][i])
        self.route = [top([top(row)+mx[k]+my[k], mx[k], my[k]])
                      for k, row in enumerate(estimates)]
        offers = [[value] for value in self.route]
        for mask in masks(p):
            for diff in (False, True):
                B = [sum(((C[i][j]-C[i-1][j] if diff else C[i][j])
                          for i in mask), zero) for j in range(p+1)]
                A = [reduce(smaller, (v-w for v, w in zip(row, B))) for row in C]
                for k in range(modes):
                    offers[k].append(top(u+v for u, v in zip(X[k], A)) +
                                     top(u+v for u, v in zip(Y[k], B)))
        self.pairs = list(map(top, offers))
        self.output = top(raw[-2:]+[o+a for o, a in zip(offsets, self.pairs)])
        self.labels = {g: i for g, (op, i, _) in enumerate(self.tape) if op == "h"}

    def evaluate(self, C, X, Y, offsets, ends, exact=False, routes=False):
        p = self.p
        raw = sum(C, [])
        for a, b, offset in zip(X, Y, offsets):
            raw.extend(a+b+[offset])
        raw.extend(ends)
        assert len(raw) == self.d
        scale = 6*p
        values = forward(self.tape, [v*scale for v in raw])
        best = max(ends)
        for k, (a, b) in enumerate(zip(X, Y)):
            opt = max(u+v+(C[i-1][j-1] if i and j else 0)
                      for i, u in enumerate([0]+a) for j, v in enumerate([0]+b))
            score, routed = values[self.pairs[k].key], values[self.route[k].key]
            assert routed <= score <= opt*scale
            if routes:
                assert routed == opt*scale
            best = max(best, offsets[k]+opt)
        delta = best*scale - values[self.output.key]
        assert delta >= 0 and (not exact or delta == 0)
        return values, Fraction(delta, scale)


def rank(rows):
    basis = {}
    for row in rows:
        a = list(map(Fraction, row))
        for j in range(len(a)):
            if not a[j]:
                continue
            if j not in basis:
                basis[j] = [v/a[j] for v in a]
                break
            a = [v-a[j]*b for v, b in zip(a, basis[j])]
    return len(basis)


def ranks(tensor):
    return [rank([[v for bits, v in sorted(tensor.items()) if bits[i] == j]
                  for j in range(4)]) for i in range(3)]


def intersections():
    graph = Pair(2, 6, 1)
    scale = 12
    print('one physical graph', len(graph.labels), 'hinges')
    for seed in (787, 934):
        test_baseline(graph, scale, seed)


def test_baseline(graph, scale, seed):
    rng = Random(seed)
    baseline = forward(graph.tape, [rng.randint(-99, 99)*scale
                                    for _ in range(graph.d)])
    policy = {g: int(baseline[i] > 0) for g, i in graph.labels.items()}
    slopes = {}
    for j in range(4):
        ray = [int(i == j)*scale for i in range(graph.d)]
        values = forward(graph.tape, ray, policy)
        slopes[j] = {g: Fraction(values[i], scale) for g, i in graph.labels.items()
                     if values[i]}

    totals, live = [], [set(), set()]
    for beta in (5, 4):
        for v in range(4):
            tables, signs = test_grid(graph, policy, slopes, beta, v)
            used = set().union(*(t.keys() for t in tables.values()))
            live[beta-4].update(used)
            totals.append((beta, v, tables, signs))
    common = set.intersection(*live)
    combined, sign_seen = [], {}
    for beta, v, tables, signs in totals:
        support = sorted(set().union(*(t.keys() for t in tables.values())))
        switched_rank = rank([[t.get(g, 0) for g in support] for t in tables.values()])
        part = {g: {k: t.get(g, 0)*slopes[v].get(g, 0) for k, t in tables.items()}
                for g in set().union(*(t.keys() for t in tables.values())) if g in slopes[v]}
        for g, table in part.items():
            sign_seen.setdefault(g, set()).update(x > 0 for x in table.values() if x)
        if beta == 5 and v == 0:
            assert signs > 0
            print("baseline", seed, "initial case, mixed signs", signs, "of 256,",
                  len(part), "target contributors")
        common_response = {}
        for key, t in tables.items():
            row = [sum(w*slopes[j].get(g, 0) for g, w in t.items() if g in common)
                   for j in range(4)]
            combined.append(row)
            common_response[key] = row[v]
        print("  mode", beta, "cell", v, "mixed", signs, "Z rank", switched_rank,
              "target labels", len(part),
              "full ranks", sum(ranks(table) == [4]*3 for table in part.values()),
              "common net ranks", ranks(common_response))
        assert ranks(common_response) == [4, 4, 4]
    assert rank(combined) == 4
    print("common labels", len(common), "net mixed span", rank(combined),
          "target sign changes", sum(len(s) == 2 for s in sign_seen.values()))


def test_grid(graph, policy, slopes, beta, v):
    unit = 10000
    tensor, tables = {}, {}
    cancellations = 0
    for first, second, third in product(range(4), repeat=3):
        # Before swapping modes and permuting rows and columns, the
        # low bit on each private side tests a matched length in mode 4.
        # The high bits test C[1][0] and C[0][1] in modes 0 and 2.
        C = [[24, 8*(third >> 1)], [8*(third & 1), 24]]
        X = [[-40, -40] for _ in range(6)]
        Y = [[-40, -40] for _ in range(6)]
        Y[0][0], Y[1][1], X[2][0], X[3][1] = [-2]*4
        if first & 2:
            X[0][1] = -2
        if second & 2:
            Y[2][1] = -2
        if first & 1:
            X[4][0] = -8
        if second & 1:
            Y[4][0] = -8
        no_hit = not ((first & second & 1) or ((first >> 1) & third) or
                      (second & third & 2))

        def run(on):
            sentinel = -21*unit//2 if on else -40*unit
            shift = Random(21)

            def perturb(row):
                return [x*unit+shift.randint(-9, 9) for x in row]

            def private_input(side, reverse):
                raw = [[a*unit for a in r] for r in side[:5]] + [[sentinel, -40*unit]]
                raw[beta], raw[5] = raw[5], raw[beta]
                return [[a+shift.randint(-9, 9) for a in (r[::-1] if reverse else r)]
                        for r in raw]

            price = [perturb(row[::-1] if v % 2 else row)
                     for row in (C[::-1] if v//2 else C)]
            values, _ = graph.evaluate(price, private_input(X, v//2),
                                       private_input(Y, v % 2),
                                       perturb([-2]*6), perturb([0, -1]),
                                       exact=True, routes=True)
            return switches(graph.tape, values, graph.output, policy)

        plus, grad_p = run(True)
        minus, grad_m = run(False)
        key = (first, second, third)
        tensor[key] = int(no_hit)
        diff = {g: plus.get(g, 0)-minus.get(g, 0) for g in plus.keys() | minus.keys()}
        tables[key] = {g: w for g, w in diff.items() if w and any(g in s for s in slopes.values())}
        for j in range(4):
            contributions = {}
            for g, w in tables[key].items():
                value = w*slopes[j].get(g, 0)
                if value:
                    contributions[g] = value
            actual = sum(contributions.values())
            assert actual == grad_p.get(j, 0)-grad_m.get(j, 0)
            assert actual == int(no_hit and j == v)
            if any(v < 0 for v in contributions.values()) and any(
                    v > 0 for v in contributions.values()):
                cancellations += 1
    assert ranks(tensor) == [4, 4, 4]
    return tables, cancellations


def crossed():
    graph = Pair(2, 2, 1)
    incompatible = 0
    for a, b, c in product(range(4), repeat=3):
        X = [[int(2*k+i == a) for i in range(2)] for k in range(2)]
        Y = [[int(2*k+j == b) for j in range(2)] for k in range(2)]
        C = [[int(2*i+j == c) for j in range(2)] for i in range(2)]
        values, _ = graph.evaluate(C, X, Y, [0, 0], [0, 0], exact=True)
        feasible = (a//2 == b//2 and a % 2 == c//2 and b % 2 == c % 2)
        assert (values[graph.output.key] == 3*12) == feasible
        incompatible += int(not feasible)
    assert incompatible == 56
    # Parent private controls, with the boosts together and in opposite modes.
    for k in range(2):
        X = [[2, -1], [-1, -1]]
        Y = [[-1, -1], [-1, -1]]
        Y[k][1] = 2
        values, _ = graph.evaluate([[0, 0], [0, 0]], X, Y, [-3, -3], [0, -1],
                                   exact=True)
        assert values[graph.output.key] == (1-k)*12
    print("crossed 64 unit assignments,", incompatible, "incompatible, 2 private tests")


def verify_intervals():
    # Empty intervals inside real intervals and coincident requests.
    rng = Random(51)
    tape = []
    a = [Wire(tape, "x", i) for i in range(22)]
    out = coverage(list(zip(a[:12:2], a[1:12:2])), a[12:], 0*a[0])
    for _ in range(100):
        endpoints = sorted(rng.choices(range(11), k=8))
        intervals = list(zip(endpoints[::2], endpoints[1::2]))
        intervals.extend([(3, 3), (5, 5)])
        rng.shuffle(intervals)
        markers_in = rng.choices(range(-1, 12), k=10)
        row = forward(tape, [v for pair in intervals for v in pair]+markers_in)
        assert [row[w.key] for w in out] == [
            sum(max(0, min(m, y)-x) for x, y in intervals) for m in markers_in]
    print("prefixes 1000 including empty and duplicate intervals")


def other_prices():
    rng = Random(99)
    graph = Pair(4, 3, 2)
    for test in range(80):
        def grid(count):
            return [[rng.randint(-9, 9) for _ in range(4)] for _ in range(count)]

        C, X, Y = grid(4), grid(3), grid(3)
        if test < 40:
            active = rng.sample(range(4), 2)
            C = [row if i in active else [0]*4 for i, row in enumerate(C)]
            if test % 2:
                for i in range(1, 4):
                    C[i] = [x+y for x, y in zip(C[i], C[i-1])]
        elif test < 60:
            for k in range(3):
                row = (X if (test+k) % 2 else Y)[k]
                for j in rng.sample(range(4), 2):
                    row[j] += 100
        offsets = [rng.randint(-15, 15) for _ in X]
        graph.evaluate(C, X, Y, offsets, [1, -2], exact=test < 60,
                       routes=40 <= test < 60)
    print("other 40 sparse tables, 20 changing private lists, 20 arbitrary lower tests")

    p, i0, j0 = 8, 6, 6
    graph = Pair(p, 1, 1)
    assert all(m != {i0} and m != set(range(1, i0+1)) for m in masks(p))
    unit = 100*3**(p-1)
    C = [[unit+3**i*(int(j == 0)-int(j == 1)) for j in range(p)] for i in range(p)]
    X, Y = [[unit]*p], [[unit]*p]
    X[0][i0-1] += unit//20
    Y[0][j0-1] += unit//20
    _, gap = graph.evaluate(C, X, Y, [0], [0, 0])
    assert gap > 0
    print("dense loss relative to unit", gap/unit)


if __name__ == "__main__":
    verify_intervals()
    crossed()
    intersections()
    other_prices()
