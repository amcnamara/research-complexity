"""Exact checks for permutation.md. Run from the checkout root with python3 -B.

The variable order and layer annotations contain no input data. Between
layers the only writable value in the construction is one packed integer.
"""
from collections import Counter
from itertools import product
from random import Random

WAIT, ACTIVE, FILL, SAVED = range(4)


def syndrome(y, k):
    result = 0
    for j in range(1, k + 1):
        if y & (1 << (k - j)):
            result ^= j
    return result


def flip(k, j):
    return 0 if j == 0 else 1 << (k - j)


def compress(c, k):
    data = 0
    for j in range(1, k + 1):
        if j & (j - 1):
            data = 2 * data + ((c >> (k - j)) & 1)
    return data


def expand(data, k):
    c = 0
    for j in range(k, 0, -1):
        if j & (j - 1):
            c |= (data & 1) << (k - j)
            data >>= 1
    parity = syndrome(c, k)
    for j in range(1, k + 1):
        if j & parity and j & (j - 1) == 0:
            c |= flip(k, j)
    assert data == 0 and syndrome(c, k) == 0
    return c


def partition(r):
    k = (1 << r) - 1
    turns = Counter()
    for y in range(1 << k):
        j = syndrome(y, k)
        c = y ^ flip(k, j)
        assert syndrome(c, k) == 0
        assert expand(compress(c, k), k) == c
        turns[j] += 1
    assert len(turns) == 1 << r and set(turns.values()) == {1 << (k - r)}
    return sum(turns.values())


class Layout:
    """An event stores a source and bit number plus public layer information."""
    def __init__(self, n, ell, r):
        self.n, self.ell, self.r = n, ell, r
        k, b, m = (1 << r) - 1, 1 << ell, n - r - ell
        assert k <= m and b <= m and k + ell <= n
        self.k, self.b, self.m = k, b, m
        self.mid = n - k - ell
        layers = [('x', p, 0, 0, 0) for p in range(n)]
        for j in [*range(1, k + 1), 0]:
            if j:
                layers.append(('i', j - 1, j, 0, 0))
            elif k:
                assert self.mid > 0
                layers.append(('i', k, 0, 0, 0))
            for name in range(1 << m):
                c = expand(name >> self.mid, k)
                u = name & ((1 << self.mid) - 1)
                start = (((c ^ flip(k, j)) << self.mid) | u) * b
                for pos in range(b):
                    layers.append(('V', start + pos, j, name, pos))
        layers.extend(('i', p, 0, 0, 0) for p in range(k + int(k != 0), n))
        assert len(layers) == 2 * n + (1 << n)
        for kind in ('x', 'i', 'V'):
            bits = sorted(p for src, p, *_ in layers if src == kind)
            assert bits == list(range((1 << n) if kind == 'V' else n))
        assert sum(src == 'V' and layers[t-1][0] != 'V'
                   for t, (src, *_) in enumerate(layers)) == 1 << r
        self.layers = layers

    def step(self, state, event, bit, tape):
        src, p, j, name, pos = event
        m, k, n = self.m, self.k, self.n
        data = state & ((1 << m) - 1)
        mode, color = (state >> m) & 3, state >> (m + 2)
        if src != 'V' and bit:
            color ^= tape[p]
        if src == 'x':
            if p < n - self.ell:
                data = (data << 1) | bit
                if p + 1 == k:
                    data = compress(data ^ flip(k, syndrome(data, k)), k)
        elif src == 'i':
            if j and mode == WAIT:
                c = expand(data >> self.mid, k)
                if bit != ((c >> (k - j)) & 1):
                    mode = ACTIVE
            if p >= n - self.ell:
                assert mode == SAVED
                half = 1 << (n - p - 1)
                data = (data >> (bit * half)) & ((1 << half) - 1)
        else:
            if mode == WAIT and j == 0:
                mode = ACTIVE
            if mode == ACTIVE and pos == 0 and name == data:
                data, mode = 0, FILL
            if mode == FILL:
                data |= bit << pos
                if pos + 1 == self.b:
                    mode = SAVED
        assert 0 <= data < 1 << m
        packed = ((color * 4 + mode) << m) | data
        assert 0 <= packed < 1 << (m + 4)
        return packed

    def run(self, x, table, i, tape):
        state = 0
        for event in self.layers:
            src, p = event[:2]
            if src == 'V':
                bit = table[p]
            else:
                bit = ((x if src == 'x' else i) >> (self.n - p - 1)) & 1
            state = self.step(state, event, bit, tape)
        assert ((state >> self.m) & 3) == SAVED
        assert state & ((1 << self.m) - 1) in (0, 1)
        return (state & 1) if state >> (self.m + 2) == 0 else 0


def small():
    # Tiny admissible parameters exercise the branches before (5) is needed.
    total = 0
    for n, ell, r in ((2, 0, 1), (3, 1, 0), (3, 0, 1)):
        plan = Layout(n, ell, r)
        h = 1 << n
        worst = 0
        seeds = list(product(range(4), repeat=n))
        for table in product(range(2), repeat=h):
            for x, i in product(range(h), repeat=2):
                correct = int(x == i and table[i])
                errors = sum(plan.run(x, table, i, seed) != correct for seed in seeds)
                assert (errors == 0 if x == i else 4 * errors <= len(seeds))
                worst = max(worst, errors)
                total += len(seeds)
        assert 4 * worst == len(seeds)
    print(total, "full runs on all tiny inputs and seeds, worst error 1/4")


def actual_parameters():
    rng = Random(15175)
    caps = plans = trials = 0
    for n in range(8, 257):
        ell = n.bit_length() - 2
        b = 1 << ell
        for limit in range(1, 2*n + 2):
            r = min(limit, b).bit_length() - 1
            m = n - r - ell
            assert (1 << r) <= limit and (1 << r) - 1 < b <= m
            # m <= n - log2(n) - log2(limit) + log2(36).
            assert n * limit * (1 << m) <= 36 * (1 << n)
            caps += 1
    for n in (8, 9, 16):
        ell = n.bit_length() - 2
        h = 1 << n
        for r in range(ell + 1):
            plan = Layout(n, ell, r)
            plans += 1
            tape = [rng.randrange(4) for _ in range(n)]
            if n <= 9:
                # A wrong address changes some bit plane of its label.
                inputs = range(h)
                tables = [[(v >> bit) & 1 for v in range(h)] for bit in range(n)]
            else:
                # Every head, including every center, with a nontrivial middle.
                inputs = [(head << (n-plan.k)) + rng.randrange(1 << (n-plan.k))
                          for head in range(1 << plan.k)]
                tables = [[rng.randrange(2) for _ in range(h)]]
            for table in tables:
                for x in inputs:
                    assert plan.run(x, table, x, tape) == table[x]
                    trials += 1
        # For a first discrepancy that arrives before the true turn, the
        # register may be overwritten early. Check every pair on all ones
        # at n=8, where the output directly exposes the final color test.
        if n == 8:
            tape = [rng.randrange(4) for _ in range(n)]
            table = [1] * h
            for x, i in product(range(h), repeat=2):
                color = 0
                for p in range(n):
                    if (x ^ i) & (1 << (n-1-p)):
                        color ^= tape[p]
                assert plan.run(x, table, i, tape) == (color == 0)
    print(caps, "interval budgets,", plans, "orders,", trials,
          "diagonal checks and 65536 ordered pairs at eight bits")


def moving_failure():
    # Each of four fixed orders starts with a different pair, then six
    # singletons separated by the six address bits. Store everything
    # except the initial pair. Test every input against the same four orders.
    orders = []
    for j in range(4):
        first = [2*j, 2*j+1]
        rest = [a for a in range(8) if a not in first]
        orders.append(first + [z for p, a in enumerate(rest) for z in (-1-p, a)])
    worst = trials = 0
    for table in product(range(2), repeat=8):
        for x, i in product(range(8), repeat=2):
            errors = 0
            for order in orders:
                assert sorted(order) == list(range(-6, 8))
                saved = {a: table[a] for a in order[2:] if a >= 0}
                out = saved.get(i, 0) if x == i else 0
                errors += out != int(x == i and table[i])
            worst = max(worst, errors)
            trials += 1
    assert worst == 1
    print(trials, "inputs, longest interval always ignored, worst success 3/4")


def reports():
    # Independent two-state machines. For each permutation of eight
    # wires, compare a full diagonal run with a decoder of interval maps.
    from itertools import permutations, groupby
    rng = Random(412)
    hist = Counter()
    values = [[(v >> t) & 1 for t in range(4)] for v in range(16)]
    addr = [[(i >> (t % 2)) & 1 for t in range(4, 8)] for i in range(4)]
    for order in permutations(range(8)):
        steps = [[rng.randrange(2) for _ in range(4)] for _ in order]
        groups = [(is_table, list(chunk)) for is_table, chunk in
                  groupby(enumerate(order), key=lambda pair: pair[1] < 4)]
        count = sum(is_table for is_table, _ in groups)
        hist[count] += 1
        records = set()
        bias = [0]*4
        for v in values:
            report = []
            for is_table, chunk in groups:
                if not is_table:
                    continue
                zero, one = 0, 1
                for t, u in chunk:
                    zero = steps[t][2*zero + v[u]]
                    one = steps[t][2*one + v[u]]
                report.append((zero, one))
            records.add(tuple(report))
            for i, bits in enumerate(addr):
                direct = state = loc = 0
                raw = v + bits
                for t, u in enumerate(order):
                    direct = steps[t][2*direct + raw[u]]
                for is_table, chunk in groups:
                    if is_table:
                        state = report[loc][state]
                        loc += 1
                    else:
                        for t, u in chunk:
                            state = steps[t][2*state + bits[u-4]]
                assert state == direct and loc == count
                bias[i] += 1 if state == v[i] else -1
        assert len(records) <= 2**(2*count)
        # ln(2) >= 2/3 gives a rational sufficient test for (3) here.
        assert 3 * sum(t*t for t in bias) <= 8 * count * 16**2
    assert sum(hist.values()) == 40320
    print("all 8! orders replayed, counts by table intervals", dict(sorted(hist.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to check the assertions.")
    print(sum(partition(r) for r in range(5)), "heads checked through dimension 15")
    moving_failure()
    small()
    actual_parameters()
    reports()
