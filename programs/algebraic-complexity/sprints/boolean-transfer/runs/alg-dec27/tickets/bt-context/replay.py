"""Small-cube checks. Tables are integers with one bit per Boolean point."""
from functools import cache
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def subsets(mask):
    part = mask
    while True:
        yield part
        if not part:
            return
        part = (part - 1) & mask


class Example:
    def __init__(self, n):
        self.ones = (1 << (1 << n)) - 1
        self.var = {i: self.ones // ((1 << i) + 1) << i for i in bits((1 << n)-1)}
        self.gates = []
        self.zero = self.add("c", 0, 0)
        self.one = self.add("c", 0, self.ones)
        self.x = [self.add("x", i, t) for i, t in self.var.items()]

    def add(self, op, scope, table, a=None, b=None, overlap=0):
        self.gates.append((op, scope, table, a, b, overlap))
        return len(self.gates)-1

    def gate(self, op, a, b):
        _, left, p, *_ = self.gates[a]
        _, right, q, *_ = self.gates[b]
        prod = op == "*"
        return self.add(op, left | right, p & q if prod else p ^ q,
                        a, b, left & right if prod else 0)

    def contexts(self):
        incoming = [set() for _ in self.gates]
        incoming[-1].add(0)
        for v in reversed(range(len(self.gates))):
            _, _, _, a, b, overlap = self.gates[v]
            if a is None:
                continue
            for u in (a, b):
                incoming[u].update((s | overlap) & self.gates[u][1]
                                   for s in incoming[v])
        return incoming

    def row(self, v, s, value):
        table = self.gates[v][2]
        for i in bits(s):
            low = (table >> (i & value)) & ~self.var[i]
            table = low | (low << i)
        return table

    def min_peak_rows(self, root):
        """Small-case minimum peak number of distinct non-input rows.

        Try every single-bit split and every allowed join. This only counts
        rows at a state, without adding charges for combining subcircuits.
        """
        free = {0, self.ones, *self.var.values()}

        @cache
        def peak(v, s):
            _, scope, _, a, b, overlap = self.gates[v]
            if a is None:
                return 0
            choices = [peak(v, s | i) for i in bits(scope & ~s)]
            if not overlap & ~s:
                choices.append(max(peak(a, s & self.gates[a][1]),
                                   peak(b, s & self.gates[b][1])))
            # Deduplicate at each bit. A later restriction preserves equality.
            rows = {self.gates[v][2]}
            for i in bits(s):
                mask = ~self.var[i]
                halves = {(row >> shift) & mask for row in rows for shift in (0, i)}
                rows = {low | (low << i) for low in halves}
            own = len(rows - free)
            return max(own, min(choices))

        return peak(root, 0), peak.cache_info().currsize

    def compile(self, extra):
        # Build actual independent rows, retaining coordinates in that basis.
        @cache
        def basis(v, s):
            pivots, rows = {}, []
            for value in subsets(s):
                data = self.row(v, s, value)
                residual, used = data, 0
                while residual:
                    p = residual.bit_length()
                    if p not in pivots:
                        pivots[p] = residual, used ^ (1 << len(rows))
                        rows.append((value, data))
                        break
                    r, coord = pivots[p]
                    residual ^= r
                    used ^= coord
            return pivots, rows

        # A compiled wire is its syntactic scope and truth table. Every
        # operation, even with a constant, is charged at the point of use.
        count = bound = width = 0

        def binary(op, left, right):
            nonlocal count
            a, p = left
            b, q = right
            assert op == "+" or not (a & b)
            count += 1
            return a | b, p ^ q if op == "+" else p & q

        def use(v, s, value):
            wires = build(v, s)
            pivots = basis(v, s)[0]
            row, used = self.row(v, s, value), 0
            while row:
                r, coord = pivots[row.bit_length()]
                row ^= r
                used ^= coord
            terms = [wires[i.bit_length()-1] for i in bits(used)]
            if not terms:
                return 0, 0
            answer = terms[0]
            for term in terms[1:]:
                answer = binary("+", answer, term)
            return answer

        @cache
        def build(v, s):
            nonlocal bound, width
            op, scope, _, a, b, overlap = self.gates[v]
            assert not (s & ~scope)
            rows = basis(v, s)[1]
            width = max(width, len(rows))
            if a is None:
                return [(scope & ~s, row) for _, row in rows]
            todo = (overlap | extra.get(v, 0)) & ~s
            if todo:
                i = todo & -todo
                child = build(v, s | i)
                bound += len(rows) * (2*max(0, len(child)-1) + 3)
            else:
                sa, sb = s & self.gates[a][1], s & self.gates[b][1]
                cost = sum(max(0, len(build(u, mask))-1)
                           for u, mask in [(a, sa), (b, sb)])
                bound += len(rows) * (cost + 1)
            outputs = []
            for value, row in rows:
                if todo:
                    lo = use(v, s | i, value)
                    hi = use(v, s | i, value | i)
                    diff = binary("+", lo, hi)
                    wire = binary("+", lo, binary("*", (i, self.var[i]), diff))
                else:
                    wire = binary(op, use(a, sa, value & sa), use(b, sb, value & sb))
                assert not (wire[0] & ~(scope & ~s)) and wire[1] == row
                outputs.append(wire)
            return outputs

        answer = use(len(self.gates)-1, 0, 0)
        assert answer[1] == self.gates[-1][2] and count <= bound
        return build.cache_info().currsize, width, count, bound


def family(n):
    assert n >= 3 and n % 2
    g = Example(3*n+2)
    x, y, z, t = g.x[:n], g.x[n:2*n], g.x[2*n:-1], g.x[-1]
    h = None
    for i in range(n):
        p = None
        for j in range(n//2+1):
            a, b = z[(i+j) % n], z[(i-j) % n] if j else z[-1]
            term = g.gate("+", g.one, g.gate("*", a, b))
            p = term if p is None else g.gate("*", p, term)
        w = g.gate("*", p, g.gate("+", x[i], y[i]))
        h = w if h is None else g.gate("+", h, w)

    def chain(bank):
        u, v = h, g.gate("*", t, h)
        for i, b in enumerate(bank):
            u = g.gate("+", u, g.gate("*", b, v))
            if i < n-1:
                v = g.gate("+", v, g.gate("*", b, u))
        return u

    left = chain(x)
    mask = (1 << n)-1
    assert g.contexts()[h] == set(subsets(mask))
    right = chain(y)
    g.gate("+", left, right)
    incoming = g.contexts()[h]
    assert incoming == set(subsets(mask)) | set(subsets(mask << n))
    rows = {g.row(h, s, a) for s in incoming for a in subsets(s)}
    assert len(rows) == sum(1 << s.bit_count() for s in incoming) == 2*3**n-1
    assert not rows.intersection({0, g.ones, *g.var.values()})
    q, width, gates, bound = g.compile({left: mask, right: mask << n})
    assert width <= 3*(n+1)
    print(f"n={n}: contexts={len(incoming)} rows={len(rows)} union={4**n}",
          f"states={q} peak_rank={width} gates={gates} bound={bound}")
    if n == 3:
        # Every possible cut with two of four vertex bits, irrespective of
        # where selectors and t fall. Each row vector is replicated over s.
        root = len(g.gates)-1
        peak, states = g.min_peak_rows(root)
        lower = 2**(((n+1)**2 + 4*n - 1)//(4*n))-1
        print("minimum peak distinct non-input rows", peak, "states", states)
        assert peak == 7 and peak >= lower
        for v in [root, g.gate("*", h, h)]:
            ranks = []
            for pair in combinations(range(2*n, 3*n+1), 2):
                for mask in subsets((1 << (2*n))-1 | (1 << (3*n+1))):
                    s = mask | sum(1 << i for i in pair)
                    pivots = {}
                    for value in subsets(s):
                        r = g.row(v, s, value)
                        while r and r.bit_length() in pivots:
                            r ^= pivots[r.bit_length()]
                        if r:
                            pivots[r.bit_length()] = r
                    ranks.append(len(pivots))
            assert min(ranks) >= 4
            print("root" if v == root else "square", len(ranks),
                  "cuts, minimum rank", min(ranks))


if __name__ == "__main__":
    rng = Random(1759)
    trials = 512
    for _ in range(trials):
        g = Example(4)
        extra = {}
        for j in range(6, 24):
            g.gate(rng.choice("+*"), rng.randrange(j), rng.randrange(j))
            extra[j] = rng.randrange(16) & g.gates[j][1]
        g.compile(extra)
    print(trials, "random DAGs,", 16*trials, "points")
    family(3)
    family(5)
