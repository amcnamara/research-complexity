"""Finite controls for prescribed random denominators. No dependencies.

A wire stores its truth vector as a Python integer. A call adding a wire
represents exactly one gate. Inputs, constants and wire reuse are free.
Operations on reference truth tables outside the DAG are uncharged tests.
"""
from itertools import product


def mask(pred, n):
    return sum(1 << x for x in range(n) if pred(x))


class DAG:
    def __init__(self, columns, inputs):
        self.columns = columns
        self.one = (1 << columns) - 1
        self.value = [0, self.one, *inputs]
        self.start = len(self.value)
        self.nots = 0
        self.x = list(range(2, self.start))

    @property
    def gates(self):
        return len(self.value) - self.start

    def add(self, bits):
        self.value.append(bits)
        return len(self.value) - 1

    def both(self, a, b):
        return self.add(self.value[a] & self.value[b])

    def either(self, a, b):
        return self.add(self.value[a] | self.value[b])

    def neg(self, a):
        self.nots += 1
        return self.add(self.one ^ self.value[a])

    def some(self, wires):
        a = 0
        for b in wires:
            a = self.either(a, b)
        return a

    def all(self, wires):
        a = 1
        for b in wires:
            a = self.both(a, b)
        return a

    def count(self, wires):
        # Insertion network. Index 0 is the constant true threshold.
        out = [1]
        for x in wires:
            for i in range(1, len(out)):
                out[i], x = self.either(out[i], x), self.both(out[i], x)
            out.append(x)
        return out

    def read(self, cuts, q):
        # cuts[j] is the wire for score >= j. Pad unused high scores by 0.
        assert cuts[0] == 1 and len(cuts) <= 2 << q
        cuts = cuts + [0] * ((2 << q) - len(cuts))
        current = {0: 1}
        for level in reversed(range(q)):
            step = 1 << level
            signal = self.some(self.both(v, cuts[2*(r+step)])
                               for r, v in current.items())
            left = self.neg(signal)
            nxt = {}
            for r, v in current.items():
                nxt[r] = self.both(v, left)
                nxt[r+step] = self.both(v, signal)
            current = nxt
        return self.some(self.both(v, cuts[2*r+1]) for r, v in current.items())

    def row(self, cuts, labels, q):
        # Convert a table on a score into the cuts of twice its falls + label.
        assert len(cuts) == len(labels)
        score = []
        drops = 0
        for i, label in enumerate(labels):
            drops += int(i > 0 and labels[i-1] > label)
            score.append(2*drops + label)
        assert drops < 1 << q and score == sorted(score)
        selected = [cuts[next(i for i, a in enumerate(score) if a >= j)]
                    for j in range(score[-1]+1)]
        return self.read(selected, q)


def data(n):
    return DAG(1 << n, [mask(lambda z: z >> i & 1, 1 << n) for i in range(n)])


def table(H, e, width):
    w = H - 2*e
    rows = [[] for _ in range(H)]
    for j in range(width+1):
        for size in [e, e+w]:
            ones = {(j*w+i) % H for i in range(size)}
            for r, row in enumerate(rows):
                row.append(int(r in ones))
                # Independent quotient implementation from Schedule.lean
                off = H-1-r
                assert row[-1] == (j*w+size+off)//H - (j*w+off)//H
    return rows


def test_schedules():
    tables = rows = 0
    for H in range(1, 13):
        for e in range((H+1)//2):
            for q in range(4):
                capacity = H*((1 << q)-1)//(H-2*e)
                for a in range(capacity+1):
                    size = 2*a+2
                    thresholds = [((1 << size) - (1 << j)) for j in range(1, size)]
                    votes = [0]*size
                    for word in table(H, e, a):
                        c = DAG(size, thresholds)
                        v = c.row([1, *c.x], word, q)
                        assert c.nots == q
                        assert c.value[v] == mask(word.__getitem__, size)
                        votes = [x+y for x, y in zip(votes, word)]
                        rows += 1
                    assert votes == [e, H-e]*(a+1)
                    tables += 1
    print("capacities, tables, rows with gate checks", 4*sum((h+1)//2 for h in range(1,13)),
          tables, rows)


def partitions(n, smallest=1, limit=6):
    if n == 0:
        yield ()
    elif limit:
        for i in range(smallest, n+1):
            for tail in partitions(n-i, i, limit-1):
                yield (i,) + tail


def possible(weights, width, errors):
    """Independent exhaustive test. Track every legal sequence of columns.

    The endpoints are fixed to 0 and 1 since they can only help the task.
    A row may fall at most once. There is no cyclic-table assumption.
    """
    H = len(weights)
    full = (1 << H) - 1
    small = [m for m in range(1 << H)
             if sum(w for j, w in enumerate(weights) if m >> j & 1) <= errors]
    choices = [small, [full ^ m for m in small]]
    states = {(0, 0)}
    for j in range(1, 2*width+1):
        nxt = set()
        for old, used in states:
            for cur in choices[j % 2]:
                fallen = old & ~cur
                if not fallen & used:
                    nxt.add((cur, fallen | used))
        states = nxt
    return bool(states)


def split(weights):
    for group in product(range(3), repeat=len(weights)):
        totals = [0, 0, 0]
        for i, w in zip(group, weights):
            totals[i] += w
        if totals[0] == totals[1] == totals[2]:
            return True
    return False


def test_laws():
    profiles = good = uniform = 0
    for d in range(1, 14):
        for p in partitions(d):
            ok = possible(p, 3, d//3)
            assert ok == split(p), p
            profiles += 1
            good += ok
    for H in range(1, 7):
        for e in range((H+1)//2):
            for a in range(8):
                assert possible((1,)*H, a, e) == (a*(H-2*e) <= H)
                uniform += 1
    assert not split((4,3,3,2)) and split((2,2,1,1))
    print("weight profiles, split into thirds, equal-row feasibility cases", profiles, good, uniform)


def test_weighted():
    # Two odd-cut indicators per draw. Test on all bit patterns,
    # including combinations that valid nested cuts would never present.
    tested = 0
    for weights in [(4,3,3,2), (2,2,1,1), (1,1,1), (1,5), (7,2,1,16)]:
        coeff = 2*weights
        sums = [sum(w for i, w in enumerate(coeff) if z >> i & 1)
                for z in range(1 << len(coeff))]
        for threshold in range(1, sum(coeff)+2):
            c = data(len(coeff))
            bits = max(max(coeff), threshold).bit_length()
            offset = (1 << bits) - threshold
            carry = []
            for k in range(bits):
                col = [v for v, w in zip(c.x, coeff) if w >> k & 1]
                carry = c.count([*col, (offset >> k)&1, *carry])[2::2]
            out = carry[0] if carry else 0
            assert c.value[out] == mask(lambda x: sums[x] >= threshold, c.columns)
            assert c.nots == 0
            tested += c.columns
    print("weighted carry truth values", tested)


def or_source():
    # g = x[0] OR (x[1] AND x[2] AND x[3]); split at weight two.
    c = data(12)
    even_bits = []
    odd_bits = []
    for j in range(3):
        x = c.x[4*j:4*j+4]
        rank = c.count(x)[2]
        low = c.either(x[0], rank)
        high = c.either(c.both(x[0], rank), c.all(x[1:]))
        even_bits.append(rank)
        odd_bits.append([low, high])
    even = c.count(even_bits)
    columns = [c.count(odd_bits[j] + even_bits[:j] + even_bits[j+1:]) for j in range(3)]
    cuts = []
    for rank in range(4):
        cuts += [even[rank], c.some(col[rank+1] for col in columns)]
    assert not c.nots
    return c, cuts


def min_correct(outputs, truth, n):
    return min(sum(not ((val ^ truth) >> x & 1) for val in outputs) for x in range(n))


def test_repair():
    c, cuts = or_source()
    truth = mask(lambda x: any((z & 1) or (z & 14) == 14
                               for z in (x, x>>4, x>>8)), c.columns)
    out = c.read(cuts, 2)
    assert c.value[out] == truth and c.nots == 2
    source_size = c.gates
    baseline, repaired, sizes = [], [], []
    # The six minterms cover the three-block OR. Use six of 21 triples.
    for i in range(21):
        for labels in table(3, 1, 3):
            r, cuts = or_source()
            y = r.row(cuts, labels, 1)
            baseline.append(r.value[y])
            if i < 6:
                x = r.x[4*(i//2):4*(i//2)+4]
                term = x[0] if i%2 == 0 else r.all(x[1:])
                y = r.either(y, term)
            assert r.nots == 1
            repaired.append(r.value[y])
            sizes.append(r.gates)
    assert min_correct(baseline[:3], truth, c.columns) == 2
    old = min_correct([*baseline, 0], truth, c.columns)
    new = min_correct([*repaired, 0], truth, c.columns)
    assert (old, new) == (42, 43)
    print("OR words, source gates, largest draw, correct before/after out of 64",
          c.columns, source_size, max(sizes), old, new)


def test_prefixes():
    # Direct finite counts for truncations of repeated two-bit rejection.
    counts = []
    for j in range(15):
        H = 1 << j
        waiting = sum(all((r >> (2*i) & 3) == 3 for i in range(j//2))
                      for r in range(H))
        assert waiting == H % 3
        assert H - waiting == 3*(H//3)
        counts.append(waiting)
    print("unfinished counts at depths 0 through 14", counts)


def clipped(c, threshold, j, truth):
    # Positive DNF for the finite restrictions; counts give clipping above.
    if j < 0:
        return 1
    if j > len(c.x):
        return 0
    terms = [c.all(v for t, v in enumerate(c.x) if x >> t & 1)
             for x in range(c.columns) if x.bit_count() == j and truth >> x & 1]
    return c.some([threshold[j+1], *terms])


def layer_row(n, truth, k, H, e, row):
    m, delta = divmod(n+1, 2)
    pair, default = divmod(row, 2)
    kept = H//2 - e
    retained = [pair in {r % (H//2) for r in range(i*kept, (i+1)*kept)}
                for i in range(m)]
    assert sum(retained) < 1 << k
    c = data(n)
    threshold = [*c.count(c.x), 0]
    v = (1-delta)*default
    cuts = [1]*(v+1)
    for j in range(n+1):
        offset = j - delta*default
        if 0 <= offset < 2*m and not retained[offset//2]:
            assert v % 2 == default
            continue
        # The advancing layer uses v or v+1 according to the desired bit.
        local = truth ^ (c.one if v % 2 else 0)
        cuts.append(clipped(c, threshold, j, local))
        v += 1
    y = c.read(cuts, k)
    assert c.nots == k
    return c.value[y]


def test_layers():
    cases = words = 0
    for n, k, H, e in [(3,1,4,1), (4,1,4,1), (5,1,8,3), (6,1,8,3),
                    (11,2,4,1), (12,2,4,1)]:
        assert ((n+1)//2)*(H-2*e) <= H*((1<<k)-1)
        size = 1 << n
        parity = mask(lambda x: x.bit_count()%2 == 0, size)
        mixed = mask(lambda x: ((x*17 + (x>>2)) % 7) in (0,1,4,5), size)
        for truth in range(256) if n == 3 else (parity, mixed, 0, (1 << size) - 1):
            outputs = [layer_row(n, truth, k, H, e, r) for r in range(H)]
            correct = min_correct(outputs, truth, size)
            assert correct >= H-e
            if truth == parity and (n+1)//2 * (H-2*e) == H*((1<<k)-1):
                assert correct == H-e
            cases += 1
            words += size
    print("universal layer cases, input words", cases, words)


def test_exponents():
    comparisons = 0
    for k in range(16):
        b = (1 << k) - 1
        for h in range(18):
            H = 1 << h
            w = H - 2*(H//3)
            target = H*b//w
            source = H*(2*b+1)//w
            assert (target >= 2*b+1) == (h >= 4 and k >= 2)
            assert 1 + source//(target+1) == (2 if h < 2 else 3)
            assert 1 + 3*(2*b+1)//(3*b+1) == (4 if k == 0 else 3)
            comparisons += 1
    print("adjacent budget and fair-bit pairs", comparisons)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O so all assertions run.")
    test_schedules()
    test_laws()
    test_weighted()
    test_repair()
    test_prefixes()
    test_layers()
    test_exponents()
