"""Exhaustive gate-pin checks on small test predicates. All wires are explicit.

A Python integer stores one bit for each possible input in numerical order.
The toy predicate compares two conjunctions. No MCSP computation is used.
"""

from itertools import combinations, product
from math import isqrt


class Circuit:
    def __init__(self, n):
        self.n = n
        self.gates = []
        self.full = (1 << (1 << n)) - 1
        self.inputs = [self.column(lambda x: x >> i & 1) for i in range(n)]

    def column(self, pred):
        return sum(1 << x for x in range(1 << self.n) if pred(x))

    def add(self, op, *wires):
        index = self.n + len(self.gates)
        assert all(0 <= i < index for i in wires)
        self.gates.append((op, wires))
        return index

    def chain(self, op, wires):
        result = wires[0]
        for v in wires[1:]:
            result = self.add(op, result, v)
        return result

    def trace(self, pins):
        value = self.inputs.copy()
        for i, (op, args) in enumerate(self.gates, self.n):
            if i in pins:
                value.append(self.full if pins[i] else 0)
                continue
            a = value[args[0]]
            if op == "!":
                out = self.full ^ a
            elif op == "&":
                out = a & value[args[1]]
            elif op == "|":
                out = a | value[args[1]]
            elif op == "any":
                out = 0
                for v in args:
                    out |= value[v]
            elif op == "at-least-two":
                out = 0
                for v, w in combinations(args, 2):
                    out |= value[v] & value[w]
            elif op == "guarded-all":
                # One opaque query. Only its answer can be observed.
                out = self.full
                for v in args[1:]:
                    out &= value[v]
                out |= a
            else:
                raise AssertionError(op)
            value.append(out)
        return value


def parts(sizes):
    buckets = []
    start = 0
    for row in sizes:
        groups = []
        for k in row:
            assert k > 0
            groups.append(list(range(start, start+k)))
            start += k
        buckets.append(groups)
    return buckets


def collisions_bit(g, buckets):
    collisions = []
    for bucket in buckets:
        roots = []
        for group in bucket:
            active = group[0]
            for bit in group[1:]:
                collisions.append(g.add("&", active, bit))
                active = g.add("|", active, bit)
            roots.append(active)
        collisions.extend(g.add("&", a, b) for a, b in combinations(roots, 2))
    return g.chain("|", collisions)


def ordinary(g, buckets):
    return g.add("!", collisions_bit(g, buckets))


def oracle(g, buckets):
    # A two-level activity tree. One collision query per internal node.
    assert len(buckets) == 1
    flags = []
    roots = []
    for group in buckets[0]:
        if len(group) > 1:
            flags.append(g.add("at-least-two", *group))
            roots.append(g.add("any", *group))
        else:
            roots.append(group[0])
    flags.append(g.add("at-least-two", *roots))
    return g.add("!", g.add("any", *flags))


def exercise(sizes, opaque=False, ignored=False):
    buckets = parts(sizes)
    n, t, q = sum(map(sum, sizes)), len(sizes), len(sizes[0])
    assert q >= 2 and all(len(row) == q for row in sizes)
    g = Circuit(n)
    left = list(range(0, n, 2))
    right = list(range(1, n, 2))
    assert not ignored or (not opaque and right[-1] == n-1)
    if ignored:
        right = right[:-1]
    assert min(len(left), len(right)) > max(2, t+1)
    sides = [left, right]
    indicators = [sum(1 << i for i in side) for side in sides]
    # A toy predicate accepting the ball and all ones, rejecting the hybrids.
    f = g.column(lambda x: ((x & indicators[0]) == indicators[0]) ==
                           ((x & indicators[1]) == indicators[1]))
    A = g.column(lambda x: all(sum((x >> i) & 1 for group in bucket for i in group) <= 1
                               for bucket in buckets))
    low = g.column(lambda x: x.bit_count() <= 2)
    assert (low | A) & ~f == 0
    guard = oracle if opaque else ordinary
    first, second = guard(g, buckets), guard(g, buckets)
    assert second-n+1 == 2*(first-n+1)
    if opaque:
        a, b = [g.add("guarded-all", w, *side) for w, side in zip((first, second), sides)]
        data, final_pins = [], {}
    else:
        assert first-n+1 == 3*n + t*(q*q-4*q)
        data = [g.add("|", i, (first, second)[i % 2]) for i in range(n)]
        assert len(g.gates) == 7*n + 2*t*(q*q-4*q)
        a, b = [g.chain("&", [data[i] for i in side]) for side in sides]
        final_pins = {data[-1]: 0} if ignored else {}
    # Equality via ordinary binary gates. Both outputs of the two AND trees
    # are used twice. Include every gate up through the output designation.
    yes = g.add("|", g.add("&", a, b), g.add("!", g.add("|", a, b)))
    normal = g.trace(final_pins)
    assert normal[first] == normal[second] == A
    assert normal[yes] == f
    for j in range(n, yes+1):
        if j in final_pins:
            continue
        for bit in (0, 1):
            bad = g.trace(final_pins | {j: bit})
            delta = bad[yes] ^ f
            assert delta, (sizes, j, bit)
            if j <= second:
                assert delta & low
                assert not (bad[yes] & (bad[first] ^ bad[second]) & low)
                assert (bad[first] ^ bad[second]) & low == delta & low
    # Two simultaneous pins bypass both guards. This identity is on the
    # unmodified toy tail, whose output is correct even outside the image.
    assert g.trace(final_pins | {first: 0, second: 0})[yes] == f
    # Hitting either guard alone with either polarity must change a decision.
    assert all(g.trace(final_pins | {w: bit})[yes] != f
               for w in (first, second) for bit in (0, 1))

    labels = [sum(1 << i for i in range(n) if ((v >> (1 << i)) ^ v) & 1)
              for v in normal]
    assert labels[:n] == [1 << i for i in range(n)]
    assert all(not lab for lab in labels[second+1:])
    assert all(a & b in (0, a, b) for a, b in combinations(set(labels), 2))
    if not opaque:
        group_masks = [sum(1 << i for i in group) for bucket in buckets for group in bucket]
        assert all(sum(bool(mask & lab) for mask in group_masks) <= 1 for lab in labels)
        # Adjoin a representation of the same decision on the original data.
        # (F and nonzero) or zero = F, since F accepts zero. The zero detector
        # can be pinned globally to 0 on the masked image. Doing this really
        # changes the tail on the missing zero vector. Pin nonzero to 1 next.
        nonzero = g.chain("|", data)
        zero = g.add("!", nonzero)
        result = g.add("|", g.add("&", yes, nonzero), zero)
        middle = final_pins | {zero: 0}
        after = middle | {nonzero: 1}
        assert all(g.trace(pins)[result] == f for pins in (final_pins, middle, after))
        # With the optional unused input already pinned, both raw words
        # over that input have the same zero projection.
        empty = 1 | (1 << (1 << (n-1))) if ignored else 1
        assert g.trace(middle | {first: 0, second: 0})[result] == f ^ empty
        for j in range(n, second+1):
            for bit in (0, 1):
                assert (g.trace(middle | {j: bit})[result] ^ f) & low
    live = yes-n+1-len(final_pins)
    return n, live, 2*live, 2*(second-n+1)


def dual(sizes):
    """Opposite polarities, without merging any equal gates post hoc."""
    buckets = parts(sizes)
    n, t, q = sum(map(sum, sizes)), len(sizes), len(sizes[0])
    left, right = list(range(0, n, 2)), list(range(1, n, 2))
    assert len(right) > max(2, t+1)
    L, H = [sum(1 << i for i in side) for side in (left, right)]
    g = Circuit(n)
    f = g.column(lambda x: ((x & L) == L) == ((x & H) == H))
    low = g.column(lambda x: x.bit_count() <= 2)
    positive = collisions_bit(g, buckets)
    orig = list(g.gates)
    partner = [g.add("!", i) for i in range(n)]
    for op, (a, b) in orig:
        partner.append(g.add({"|": "&", "&": "|"}[op], partner[a], partner[b]))
    negative = partner[positive]
    # Each right-hand leaf NOT feeds the negative copy AND its own mask.
    lbits = [g.add("|", i, negative) for i in left]
    rbits = [g.add("!", g.add("&", partner[i], positive)) for i in right]
    assert len(g.gates) == 8*n + len(right) + 2*t*(q*q-4*q) - 2
    a, b = g.chain("&", lbits), g.chain("&", rbits)
    out = g.add("|", g.add("&", a, b), g.add("!", g.add("|", a, b)))
    w = g.trace({})
    assert w[out] == f
    assert len(set(w)) == len(w)
    assert all(w[i] ^ w[j] == g.full for i, j in enumerate(partner))
    assert all((c ^ (c >> ((1 << n)-1))) & 1 for c in w[:negative+1])
    assert not any((c ^ (c >> ((1 << n)-1))) & 1 for c in w[negative+1:])
    labels = [sum(1 << i for i in range(n) if ((v >> (1 << i)) ^ v) & 1)
              for v in w]
    assert all(a & b in (0, a, b) for a, b in combinations(set(labels), 2))
    for i in range(n, out+1):
        for v in (0, 1):
            delta = g.trace({i: v})[out] ^ f
            assert delta
            if i <= negative:
                assert delta & low
    return n, len(g.gates), 2*len(g.gates), 2*(negative-n+1)


def incidence():
    """All ordered triples of binary message maps on five symbols.
    Accept exactly the union of fibers of the five repeated words."""
    M, symbols = 3, 5
    U = range(symbols)
    rows = []
    for table in product(range(2), repeat=symbols):
        rows.append([[v for v in U if table[v] == table[u]] for u in U])
    checks = 0
    for cells in product(rows, repeat=M):
        accepted = set()
        counts = []
        for u in U:
            choices = [row[u] for row in cells]
            counts.append(sum(len(c) > 1 for c in choices))
            accepted.update(product(*choices))
        K = len(accepted).bit_length()-1
        assert all(k <= K for k in counts)
        assert sum(counts) <= K*symbols
        assert all(sum(len(c) == 1 for c in row) <= 2 for row in cells)
        assert M <= 2*K
        checks += 1
    return checks


def scales():
    for n in range(64, 1025):
        s, N, w = n*n, 1 << n, n.bit_length()-1
        h = (n+w-1)//w
        t = (s-4*h*(1 << w))//h - 1
        q = isqrt(N//t)
        assert t+1 > 2 and q >= 2 and 4*h*(1 << w) + (t+1)*h <= s
        assert 7*N + 2*t*(q*q-4*q) + 2 < 9*N
        bits = (s+1)*(2*(n+s).bit_length()+3)
        # V_t <= (N+1)^t and |Y| V_2 <= 2^bits (N+1)^2.
        assert 2 + max((n+1)*t, bits + 2*(n+1)) < N
        if n >= 128:
            b = 1 << (3*(s.bit_length()-1))
            blocks = N//b
            j = s//16
            assert j >= 2 and b >= j and 28*n + 7*j <= s
            assert b.bit_length()-1 <= 7*w
            assert b > 2 and 2 + bits + 2*(n+1) < blocks


if __name__ == "__main__":
    scales()
    print("incidence controls", incidence())
    rows = []
    for layout, ignored in (([[5, 1]], False), ([[2, 2], [1, 3]], False),
                            ([[1, 2, 1], [2, 1, 3]], False), ([[4, 4]], True)):
        rows.append(exercise(layout, ignored=ignored))
    for layout in ([[2, 2, 2]], [[1, 3, 4]]):
        rows.append(exercise(layout, opaque=True))
    for layout in ([[5, 1]], [[2, 2], [1, 3]], [[1, 2, 1], [2, 1, 3]]):
        rows.append(dual(layout))
    print("inputs, live gates, individual pins, guard pins")
    for row in rows:
        print(*row)
    print("totals", *(sum(r[i] for r in rows) for i in range(1, 4)))
