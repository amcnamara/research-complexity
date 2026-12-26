"""Independent finite circuit checks for sim-check-masks. Standard library only."""

from itertools import combinations
from decimal import Decimal, ROUND_CEILING, localcontext
from math import comb, isqrt


def increasing(m):
    if not m:
        return [0, 1]
    prev = increasing(m - 1)
    return [lo | (hi << (1 << (m - 1))) for lo in prev for hi in prev if lo & hi == lo]


def positions(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x -= low


def size(m, k):
    with localcontext() as ctx:
        ctx.prec = 50
        y = Decimal(1).exp() * (k + 1) * Decimal(2 * m).ln()
        assert abs(y - round(y)) > Decimal("1e-35")
        return int(y.to_integral_value(rounding=ROUND_CEILING))


def choose_books(m, width):
    """Small overlapping families. No one book covers all witnesses.
    Additional rows are repetitions and empty sets to stress the DAG keys.
    """
    full = (1 << m) - 1
    books = []
    for i in range(m):
        others = full ^ (1 << i)
        rows = [1 << j for j in positions(others)] + [others]
        books.append(tuple((rows + [others, 0] * width)[:width]))
    books.append(tuple(([full, 0, full] * width)[:width]))
    return books


def separated(m, S, rows):
    union = 0
    for row in rows:
        if not row & S:
            union |= row
    return union | S == (1 << m) - 1


class Gates:
    """A new wire per binary operation, with immutable earlier wire indices.
    Lane (f, x) is one function on one word. Table entries are hardwired
    constants for that function, replicated over words. No gate mixes lanes.
    """

    def __init__(self, m, functions, style):
        self.m = m
        self.style = style
        self.functions = functions
        self.val = [0, (1 << (len(functions) << m)) - 1]
        self.bits = [self.pack(lambda f, x: (x >> i) & 1) for i in range(m)]
        self.table = [self.pack(lambda f, x: (f >> y) & 1) for y in range(1 << m)]
        self.ninputs = len(self.val)
        self.uses = [0] * self.ninputs

    def pack(self, fn):
        v = sum(int(fn(f, x)) << ((j << self.m) + x)
                for j, f in enumerate(self.functions) for x in range(1 << self.m))
        self.val.append(v)
        return len(self.val) - 1

    def gate(self, u, v, is_or):
        self.uses[u] += 1
        self.uses[v] += 1
        a, b = self.val[u], self.val[v]
        self.val.append(a | b if is_or else a & b)
        self.uses.append(0)
        return len(self.val) - 1

    def meet(self, u, v):
        return self.gate(u, v, False)

    def join(self, u, v):
        return self.gate(u, v, True)

    def thresholds(self, wires):
        # Compute all cuts by binary insertion comparators.
        sorted_bits = []
        for carry in wires:
            for i, wire in enumerate(sorted_bits):
                sorted_bits[i], carry = self.join(wire, carry), self.meet(wire, carry)
            sorted_bits.append(carry)
        return [1] + sorted_bits + [0] * (self.m - len(sorted_bits))

    def signed(self, z, neg):
        """Two exact signed expansions by successive Shannon choices.
        Switch the AND/OR order or alternate it with the variable.
        """
        layer = self.table
        for i, (u, v) in enumerate(zip(z, neg, strict=True)):
            if self.style == 1 or (self.style == 2 and i % 2):
                layer = [self.meet(self.join(u, lo), self.join(v, hi))
                         for lo, hi in zip(layer[::2], layer[1::2], strict=True)]
            else:
                layer = [self.join(self.meet(v, lo), self.meet(u, hi))
                         for lo, hi in zip(layer[::2], layer[1::2], strict=True)]
        return layer[0]

    def dictionary(self, rows, d, fault=None):
        g = self
        m, J = g.m, len(rows)
        nodes = {}
        for level in range(min(J, d), -1, -1):
            for I in combinations(range(J), level):
                dead = 0
                for j in I:
                    dead |= rows[j]
                z = [0 if dead >> i & 1 else u for i, u in enumerate(g.bits)]
                weight = g.thresholds(z)
                options = [[] for _ in z]
                if level == d:
                    base = [g.thresholds(z[:i] + z[i+1:]) for i in range(m)]
                else:
                    for j, mask in enumerate(rows):
                        if j in I:
                            continue
                        child = tuple(sorted((*I, j)))
                        for i in positions(mask & ~dead):
                            erased = [z[h] for h in positions(mask) if h != i]
                            if fault == "count self":
                                erased.append(z[i])
                            elif fault == "ignore others":
                                erased = []
                            debit = g.thresholds(erased)
                            options[i].append((debit, child))
                for p in range(m + 1):
                    neg = []
                    for i in range(m):
                        if dead >> i & 1:
                            neg.append(1)
                        elif level == d:
                            neg.append(base[i][p])
                        else:
                            flag = 0
                            for cuts, child in options[i]:
                                for q in range(p + 1):
                                    flag = g.join(flag, g.meet(cuts[p - q], nodes[child, q]))
                            neg.append(flag)
                    assert (I, p) not in nodes
                    nodes[I, p] = g.meet(weight[p], g.signed(z, neg))
        assert len(nodes) == (m + 1) * sum(comb(J, i) for i in range(min(d, J) + 1))
        shared = max((self.uses[w] for w in nodes.values()), default=0)
        return [nodes[(), i] for i in range(m + 1)], shared

    def all_outputs(self, books, d):
        """Check both the single cut and the pinned interval union.
        Charge even the gates needed to produce both versions side by side.
        """
        tables = [self.dictionary(rows, d) for rows in books]
        weight = self.thresholds(self.bits)
        union = [0] * (self.m + 1)
        for table, _ in tables:
            union = [self.join(u, v) for u, v in zip(union, table, strict=True)]
        for a in range(self.m + 1):
            end = min(self.m, a + d)
            high = weight[end + 1] if end < self.m else 0
            single = self.join(high, union[a])
            many = 0
            for p in range(a, end + 1):
                many = self.join(many, union[p])
            pinned = self.meet(weight[a], self.join(high, many))
            for j, f in enumerate(self.functions):
                for x in range(1 << self.m):
                    w = x.bit_count()
                    expected = int(w > a+d or (a <= w and (f >> x) & 1))
                    pos = (j << self.m) + x
                    assert (self.val[single] >> pos) & 1 == expected
                    assert (self.val[pinned] >> pos) & 1 == expected
        return len(self.val) - self.ninputs, max(sh for _, sh in tables)


def replay():
    checks = builds = largest = reuse = 0
    for m in range(1, 5):
        funcs = increasing(m)
        assert len(funcs) == (3, 6, 20, 168)[m - 1]
        exact = size(m, m)
        shapes = [(m, d) for d in sorted({0, 1, 2, m, m + 1, 10**9})]
        # Small full-size books. The remaining tests exercise shorter books.
        if m <= 3:
            shapes.extend([(exact, 0), (exact, 1)])
        if m == 1:
            shapes.append((exact, exact + 1))
        for J, d in shapes:
            books = choose_books(m, J)
            assert all(any(separated(m, S, rows) for rows in books) for S in range(1 << m))
            assert m == 1 or not any(all(separated(m, S, rows) for S in range(1 << m))
                                     for rows in books)
            keys = sum(comb(J, i) for i in range(min(d, J) + 1))
            s = m + 3 * ((1 << m) - 1)
            for style in range(3):
                count, shared = Gates(m, funcs, style).all_outputs(books, d)
                assert count <= 12 * (m + 1)**4 * (J + 1) * (s + 1) * keys
                checks += len(funcs) * (1 << m) * (m + 1)
                builds += 1
                largest = max(largest, count)
                reuse = max(reuse, shared)
    assert reuse > 1
    return builds, checks, largest, reuse


def negative_controls():
    # Each test reads a single root wire before assembling the clipped outputs.
    def accepted(m, f, style, rows, x, p, fault):
        g = Gates(m, [f], style)
        table, _ = g.dictionary(rows, 1, fault)
        return (g.val[table[p]] >> x) & 1

    # With the self bit counted, even constant false can be accepted.
    sound = (2, 0, 1, (0b01,), 0b11, 1)
    assert not accepted(*sound, None)
    assert accepted(*sound, "count self")
    # A mask through absent bit 2 erases an additional one, but avoids bit 0.
    complete = (3, 0b10101010, 0, (0b110,), 0b011, 2)
    assert accepted(*complete, None)
    assert not accepted(*complete, "ignore others")


def cover(m, k):
    # Choose one mask at a time maximizing the number of currently unserved
    # pairs that it separates. Only used on tiny finite universes.
    unserved = {S for S in range(1 << m) if S.bit_count() <= k}
    count = 0
    while unserved:
        pairs = {(S, i) for S in unserved for i in range(m) if not S >> i & 1}
        rows = []
        while pairs and len(rows) < size(m, k):
            def hits(U):
                return {(S, i) for S, i in pairs if U >> i & 1 and not U & S}

            best = max(range(1 << m), key=lambda U: len(hits(U)))
            selected = hits(best)
            assert len(selected) * (k + 1)**(k + 1) >= len(pairs) * k**k
            rows.append(best)
            pairs -= selected
        left = {S for S in unserved if not separated(m, S, rows)}
        assert left == {S for S, _ in pairs}
        assert 2 * len(left) <= len(unserved)
        count += 1
        unserved = left
    assert count <= m + 1
    return count


def first_prime(n):
    while any(n % j == 0 for j in range(2, isqrt(n) + 1)):
        n += 1
    return n


def scales():
    # Exact prime and square rounding at log2 log2 n = h. A representative
    # k = floor(sqrt(m)) tests the scale, not a particular seed convention.
    samples = []
    for h in range(5, 11):
        L = 1 << h
        n = 1 << L
        m = first_prime(L**2 * h**3)
        J = size(m, isqrt(m))
        Q = comb(isqrt(n // 8), 2)
        j = (Q // m).bit_length() - 1
        assert j >= 1 and m * 2**j <= Q < m * 2**(j + 1)
        assert 2 * (2**j - 1) * m <= n
        with localcontext() as ctx:
            ctx.prec = 50
            lam = Decimal(m).ln() / Decimal(2).ln()
            tau = lam.ln() / Decimal(2).ln()
            for alpha in (Decimal(1) / 5, Decimal(1), Decimal(2)):
                y = alpha * L / tau
                assert abs(y - round(y)) > Decimal("1e-35")
                d = int(y)
                assert 1 <= d < J // 2
                term = total = 1
                for i in range(1, d + 1):
                    term = term * (J - i + 1) // i
                    total += term
                assert term == comb(J, d)
                assert J**d <= term * d**d <= total * d**d <= (3 * J)**d
                assert total * (J - 2*d + 1) <= term * (J - d + 1)
                samples.append((h, m, J, str(alpha), d))
    return samples


if __name__ == "__main__":
    negative_controls()
    print("Both deliberate errors detected")
    print("DAGs, output comparisons per rule, largest gate count, largest child fan-out", replay())
    tests = [cover(m, k) for m in range(1, 8) for k in range(1, m + 1)]
    print("Greedy tests, most dictionaries", len(tests), max(tests))
    samples = scales()
    print("Length samples, endpoints", len(samples), samples[0], samples[-1])
