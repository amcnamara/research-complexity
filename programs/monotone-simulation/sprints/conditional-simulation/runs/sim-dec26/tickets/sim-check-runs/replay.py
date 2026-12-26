"""Gate replay for sim-check-runs. All input assignments are packed into ints."""
from bisect import bisect_left
from itertools import combinations


class Gates:
    def __init__(self, width):
        self.rows = 1 << width
        self.one = (1 << self.rows) - 1
        self.x = []
        for j in range(width):
            half = 1 << j
            self.x.append((self.one // ((1 << half)+1)) << half)
        self.binary = 0
        self.not_inputs = []

    def AND(self, a, b):
        self.binary += 1
        return a & b

    def OR(self, a, b):
        self.binary += 1
        return a | b

    def NOT(self, a):
        self.not_inputs.append(a)
        return self.one ^ a

    def majority(self, a, b, c):
        return self.OR(self.AND(a, b), self.AND(self.OR(a, b), c))


def unpack(bits, i):
    value = 0
    for word in bits:
        value = 2*value + ((word >> i) & 1)
    return value


class Instance:
    """Synthesize a q-NOT source attaining exactly the specified codes on the cube."""
    def __init__(self, q, codes):
        self.q, self.codes = q, codes
        self.width = (len(codes)-1).bit_length()
        answers = [c & 1 for c in codes]
        self.t = [0]
        for a, b in zip(answers, answers[1:]):
            self.t.append(self.t[-1] + (a > b))
        self.M = 1 + self.t[-1]
        self.p = (self.M-1).bit_length()
        assert self.p <= q
        score = [2*t+f for t, f in zip(self.t, answers)]
        self.sentinel = 1 << (q+1)
        extended = codes + [self.sentinel]
        self.table = [extended[bisect_left(score, i)] for i in range(2 << self.p)]
        assert 0 <= codes[0] and codes[-1] < self.sentinel
        assert all(a < b for a, b in zip(codes, codes[1:]))

    def source(self, g, invert):
        # The integer encoded by the low data bits selects a row, saturating at
        # the last. Take a suffix indicator for every nonzero row index.
        suffix = [g.one]
        for threshold in range(1, len(self.codes)):
            ok = g.one
            for j in range(self.width):
                op = g.AND if threshold >> j & 1 else g.OR
                ok = op(ok, g.x[j])
            suffix.append(ok)
        complement = []
        for j in reversed(range(self.q+1)):
            output = 0
            for c, enabled in zip(self.codes, suffix):
                if c >> j & 1:
                    # Among enabled rows reject smaller high prefixes using
                    # complements of the earlier true NOT inputs.
                    for k, z in enumerate(complement):
                        if not (c >> (self.q-k) & 1):
                            enabled = g.AND(enabled, z)
                    output = g.OR(output, enabled)
            if j:
                complement.append(invert(output))
        return output

    def query(self, g, flags, targets):
        # Every row chooses a wire pattern. No oracle indexed by input data.
        assert len(flags) == len(targets)
        bits = [0]*(self.q+1)
        enabled = 0
        start = g.binary
        for flag, s in zip(flags, targets):
            target = self.table[s]
            if target < self.sentinel:
                enabled = g.OR(enabled, flag)
                for j in range(self.q+1):
                    if not (target >> j & 1):
                        bits[j] = g.OR(bits[j], flag)
        assert g.binary - start <= (self.q+2)*len(flags)
        seen = []

        def supply(p):
            z = bits[self.q-len(seen)]
            seen.append((p, z))
            return z

        work = g.binary
        f = self.source(g, supply)
        assert g.binary - work == self.base
        out = g.OR(f, bits[0])
        for a, b in reversed(seen):
            out = g.majority(a, b, out)
        return g.AND(enabled, out)

    def compressed(self, g, invert):
        flags = [g.one]
        for j in reversed(range(self.p)):
            targets = [(2*i+1) << (j+1) for i in range(len(flags))]
            bit = self.query(g, flags, targets)
            inv = invert(bit)
            flags = [g.AND(flag, direction) for flag in flags for direction in (inv, bit)]
        return self.query(g, flags, [2*i+1 for i in range(len(flags))])

    def check(self):
        original = Gates(self.width)
        native = self.source(original, original.NOT)
        self.base = original.binary
        assert len(original.not_inputs) == self.q
        g = Gates(self.width)
        # Probe every score address independently, including padded empty suffixes.
        for s, _ in enumerate(self.table):
            ans = self.query(g, [g.one], [s])
            for x in range(g.rows):
                r = min(x, len(self.codes)-1)
                expected = 2*self.t[r] + (self.codes[r] & 1) >= s
                assert ((ans >> x) & 1) == expected
        assert not g.not_inputs
        g.binary = 0
        out = self.compressed(g, g.NOT)
        assert len(g.not_inputs) == self.p and out == native
        for x in range(g.rows):
            i = min(x, len(self.codes)-1)
            assert unpack(original.not_inputs + [native], x) == self.codes[i]
            assert unpack(g.not_inputs, x) == self.t[i]
        p, q = self.p, self.q
        price = (p+1)*(self.base+4*q+2) + ((2 << p)-1)*(q+2) + 2*((1 << p)-1)
        assert g.binary <= price <= (p+1)*(self.base+4*q+2) + (q+3)*4*self.M
        self.binary = g.binary
        return g.rows, g.rows*len(self.table)


def all_lists():
    total = rows = cuts = 0
    for q in range(4):
        alphabet = range(2 << q)
        for length in range(1, len(alphabet)+1):
            for codes in combinations(alphabet, length):
                case = Instance(q, list(codes))
                r, c = case.check()
                total += 1
                rows += r
                cuts += c
    print("circuits, signed rows, score queries", total, rows, cuts)


def add_bit(g, row, bit):
    """All cuts of c+bit given all cuts 0..N of c."""
    return [g.one] + [g.OR(x, g.AND(bit, y)) for x, y in zip(row[1:] + [0], row)]


def overflow(g, U, W, H, offset=0):
    """[c+W+H+offset >= 2^d]. Words are little-endian. The offset is fixed."""
    d = len(W)
    assert len(H) == d and 0 <= offset < 1 << d
    start = g.binary
    row = U
    for j, (w, h) in enumerate(zip(W, H)):
        row = add_bit(g, add_bit(g, row, w), h)
        if offset >> j & 1:
            row = [g.one] + row
        row = row[::2]
    assert g.binary - start <= 8*(len(U)-1) + 18*d
    return row[1] if len(row) > 1 else 0


def pass_at(g, case, U, W):
    """Replace all compressed NOTs using fresh low-to-high carry rows."""
    d, p = len(W), case.p
    seen = []
    start = g.binary

    def trial(bit):
        j = p-1-len(seen)
        target = [0]*j + [g.one] + seen[::-1] + [0]*(d-p)
        z = overflow(g, U, W, target)
        seen.append(bit)
        return z

    f = case.compressed(g, trial)
    assert len(seen) == p
    assert g.binary - start <= case.binary + p*(8*(len(U)-1) + 18*d)
    return seen[::-1] + [0]*(d-p), f


def sort_with_log(g, source):
    """Descending odd-even merge sort with the original operands saved."""
    if not source:
        return [], []
    padded = source + [0]*((1 << (len(source)-1).bit_length())-len(source))
    log = []

    def pair(i, j):
        a, b = padded[i], padded[j]
        log.append((i, j, a, b))
        padded[i], padded[j] = g.OR(a, b), g.AND(a, b)

    def merge(indices):
        if len(indices) == 2:
            pair(*indices)
        else:
            merge(indices[::2])
            merge(indices[1::2])
            for i in range(1, len(indices)-1, 2):
                pair(indices[i], indices[i+1])

    def sort(indices):
        if len(indices) > 1:
            mid = len(indices)//2
            sort(indices[:mid])
            sort(indices[mid:])
            merge(indices)

    sort(list(range(len(padded))))
    return padded, log


def combined(case, j, u):
    case.check()
    B = 2*((1 << j)-1)
    R = B*u
    d = (case.M + R - 1).bit_length()
    assert d >= case.p
    g = Gates(case.width + R + B)
    seed = g.x[case.width+R:]
    even, odd = [], []
    for i in range(B):
        row = [g.one]
        for x in g.x[case.width+i*u:case.width+(i+1)*u]:
            row = add_bit(g, row, x)
        even.extend(row[1:])
        odd.append([g.OR(b, g.AND(a, seed[i])) for a, b in zip(row, row[1:]+[0])])
    before = g.binary
    padded, log = sort_with_log(g, even)
    U = [g.one] + padded[:R]
    assert padded[R:] == [0]*(len(padded)-R)
    word = []
    for k in reversed(range(d)):
        W = [g.one]*k + [0] + word
        H, _ = pass_at(g, case, U, W)
        bit = overflow(g, [g.one]+U, W, H)
        word.insert(0, g.NOT(bit))
    H, graph = pass_at(g, case, U, word)
    assert len(g.not_inputs) == d
    inverse = [overflow(g, [g.one], word, H, i) for i in range(1, R+1)]
    inverse.extend([g.one]*(len(padded)-R))
    assert inverse == [g.one ^ x for x in padded]
    for a, b, x, y in reversed(log):
        hi, lo = inverse[a], inverse[b]
        inverse[a], inverse[b] = g.OR(hi, g.AND(lo, y)), g.OR(hi, g.AND(lo, x))
    assert inverse[:R] == [g.one ^ x for x in even]
    restored = []
    for i, table in enumerate(odd):
        bit = 0
        for x, mask in zip(table, inverse[i*u:(i+1)*u] + [g.one]):
            bit = g.OR(bit, g.AND(x, mask))
        restored.append(bit)
    assert restored == seed

    def tree(values):
        if len(values) == 1:
            return values[0]
        half = len(values)//2
        return g.majority(tree(values[:half]), tree(values[half:-1]), values[-1])

    left, right = tree(restored[:B//2]), tree(restored[B//2:])
    full = g.majority(left, right, graph)
    for x in range(g.rows):
        row = min((x & ((1 << case.width)-1)), len(case.codes)-1)
        expected = case.t[row] + ((x >> case.width) & ((1 << R)-1)).bit_count()
        ballot = case.codes[row] & 1
        assert unpack(g.not_inputs, x) == expected
        assert unpack(reversed(H), x) == case.t[row]
        assert ((graph >> x) & 1) == ballot
        assert ((full >> x) & 1) == (ballot + ((left >> x) & 1) + ((right >> x) & 1) >= 2)
    per_pass = case.binary + case.p*(8*R+18*d)
    price = (d+1)*per_pass + d*(8*(R+1)+18*d) + 18*R*d
    price += 6*len(log) + 2*B*(u+1) + 2*B
    assert g.binary - before <= price
    return g.rows, d < ((1 << case.p) + R - 1).bit_length()


def tree_tests():
    rows = rounded = cases = 0
    for q, M in ((0, 1), (2, 1), (2, 3), (3, 4), (3, 5), (3, 6), (3, 8), (4, 9)):
        # 1,0,1,0,...,1 attains M runs with paired answers at intermediate words.
        codes = list(range(1, 2*M))
        for j, u in ((1, 0), (1, 1), (1, 2), (1, 4), (2, 1)):
            size, saves = combined(Instance(q, codes), j, u)
            cases += 1
            rows += size
            rounded += saves
    print("tree cases, rows, stricter ceiling cases", cases, rows, rounded)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    all_lists()
    tree_tests()
