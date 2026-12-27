"""Shared binary circuits for unrestricted, one-layer and rank selection tests."""
from itertools import product
from random import Random


class Net:
    """Physical wire ids 0, 1, then n inputs, then allocated operations."""
    def __init__(self, n):
        self.n = n
        self.ops = []
        self.negs = []
        self.deps = [()] * (n + 2)

    def put(self, op, x, y=None):
        w = len(self.deps)
        assert 0 <= x < w
        if op == "~":
            assert y is None
            self.deps.append((len(self.negs),))
            self.negs.append(w)
        else:
            assert op in ("&", "|") and 0 <= y < w
            self.deps.append(tuple(sorted(set(self.deps[x]) | set(self.deps[y]))))
        self.ops.append((op, x, y))
        return w

    def fold(self, op, items):
        it = iter(items)
        w = next(it)
        for x in it:
            w = self.put(op, w, x)
        return w

    def ids(self):
        return enumerate(self.ops, self.n + 2)

    def inputs(self):
        return list(range(self.n + 2))

    def direct(self):
        return [self.deps[x] for op, x, _ in self.ops if op == "~"]

    def binary(self):
        return len(self.ops) - len(self.negs)

    def evaluate(self, words):
        mask = (1 << len(words)) - 1
        values = [0, mask]
        for j in range(self.n):
            values.append(sum(((w >> j) & 1) << i for i, w in enumerate(words)))
        for op, x, y in self.ops:
            if op == "~":
                values.append(mask ^ values[x])
            elif op == "&":
                values.append(values[x] & values[y])
            else:
                values.append(values[x] | values[y])
        return values


def parallelize(c):
    """Expand only marked positive gates. Return every old wire as an output."""
    d = Net(c.n)
    mark = set()
    for j, (op, x, y) in reversed(list(c.ids())):
        if op == "~":
            mark.add(x)
        elif j in mark:
            mark.update((x, y))
    image = c.inputs()
    tables = {j: {(): j} for j in image}
    cost = count = 0
    for j, (op, x, y) in c.ids():
        if op == "~":
            indices = c.deps[x]
            vals = {bits: d.put("~", w) for bits, w in tables[x].items()}
            count += len(vals)
            for i in reversed(range(len(indices))):
                # Complement of the previous output is its actual input.
                prev = c.negs[indices[i]]
                src = c.ops[prev - c.n - 2][1]
                prev_input = image[src]
                vals = {a: d.put("|", vals[a + (1,)],
                                d.put("&", prev_input, vals[a + (0,)]))
                        for a in product(range(2), repeat=i)}
            image.append(vals[()])
            tables[j] = {(0,): 0, (1,): 1}
            continue
        actual = d.put(op, image[x], image[y])
        image.append(actual)
        if not c.deps[j]:
            tables[j] = {(): actual}
        elif j in mark:
            tables[j] = {}
            for a in product(range(2), repeat=len(c.deps[j])):
                env = dict(zip(c.deps[j], a))
                def child(i):
                    return tables[i][tuple(env[h] for h in c.deps[i])]
                tables[j][a] = d.put(op, child(x), child(y))
                cost += 1
    k = len(c.negs)
    assert count == sum(1 << len(v) for v in c.direct()) <= (1 << k) - 1
    assert cost == sum(1 << len(c.deps[j]) for j, (op, _, _) in c.ids()
                       if op != "~" and c.deps[j] and j in mark)
    assert d.binary() == c.binary() + cost + 2 * (count - k)
    assert len(d.negs) == count and not any(d.direct())
    return d, image


def bisect_flags(c, cuts):
    """For a nonincreasing vector of 2^k-1 cuts return one-hot rank flags."""
    assert (len(cuts) + 1) & len(cuts) == 0
    live = [1]
    step = len(cuts) + 1
    while step > 1:
        h = step // 2
        right = [c.put("&", f, cuts[i * step + h - 1])
                 for i, f in enumerate(live)]
        left_bit = c.put("~", c.fold("|", right))
        live = [x for f, r in zip(live, right)
                for x in (c.put("&", f, left_bit), r)]
        step = h
    return live


def interval_flags(c, cuts):
    """The same flags using one layer, without padding."""
    if not cuts:
        return [1]
    neg = [c.put("~", x) for x in cuts]
    return [neg[0]] + [c.put("&", x, y) for x, y in zip(cuts, neg[1:])] + [cuts[-1]]


def compress(c):
    assert not any(c.direct())
    d = Net(c.n)
    image = c.inputs() + [None] * len(c.ops)
    sources = []
    for j, (op, x, y) in c.ids():
        if op == "~":
            sources.append(image[x])
        elif not c.deps[j]:
            image[j] = d.put(op, image[x], image[y])
    q = len(sources)
    k = q.bit_length()
    N = 1 << k
    w = sources + [0] * (N - q)
    steps = []
    # Batcher bitonic sorter. Comparator stores lo at i and hi at j.
    for level in range(1, k + 1):
        for t in reversed(range(level)):
            for u in range(N):
                v = u ^ (1 << t)
                if u < v:
                    i, j = (v, u) if (u >> level) & 1 else (u, v)
                    x, y = w[i], w[j]
                    steps.append((i, j, x, y))
                    w[i], w[j] = d.put("&", x, y), d.put("|", x, y)
    assert len(steps) == N * k * (k + 1) // 4
    flags = bisect_flags(d, list(reversed(w[1:])))
    prefix = [flags[0]]
    for f in flags[1:-1]:
        prefix.append(d.put("|", prefix[-1], f))
    inv = [1] + list(reversed(prefix[:N - 1]))
    for i, j, x, y in reversed(steps):
        lo, hi = inv[i], inv[j]
        inv[i] = d.put("|", hi, d.put("&", y, lo))
        inv[j] = d.put("|", hi, d.put("&", x, lo))
    for j, value in zip(c.negs, inv):
        image[j] = value
    for j, (op, x, y) in c.ids():
        if image[j] is None:
            image[j] = d.put(op, image[x], image[y])
    assert len(d.negs) == k
    price = 6 * len(steps) + 3 * (N - 1) + max(0, N - 2)
    assert len(d.ops) == c.binary() + price
    return d, image


def compare(c, d, image, words):
    old = c.evaluate(words)
    new = d.evaluate(words)
    assert len(old) == len(image)
    assert all(new[j] == old[i] for i, j in enumerate(image))


def replay():
    cases = 0
    bypass = 0
    rng = Random(1092)
    for k in range(9):
        for trial in range(30):
            c = Net(7)
            last = 2
            taps = []
            for i in range(k):
                # Branch from earlier NOTs and the raw computation.
                for t in range(5):
                    y = rng.randrange(len(c.deps))
                    if taps and t == 1:
                        y = rng.choice(taps)
                    last = c.put(rng.choice(["&", "|"]), last, y)
                taps.append(last)
                last = c.put("~", last)
                taps.append(last)
            if taps:
                c.fold("|", taps)
            if any(len(x) > 1 for x in c.direct()):
                bypass += 1
            d, im = parallelize(c)
            compare(c, d, im, range(128))
            cases += 128
            if k <= 5:
                r, im2 = compress(d)
                compare(d, r, im2, range(128))
    print("All-wire comparisons, DAG inputs and DAGs with bypasses:", cases, bypass)
    # Each exposed cut has a distinct raw address in the last formal producer.
    k = 10
    c = Net(2 * k + 1)
    z = [c.put("~", 2)]
    for i in range(1, k):
        p = c.fold("|", (c.put("&", t, 2 + k + j) for j, t in enumerate(z)))
        z.append(c.put("~", c.put("|", p, 2 + i)))
    d, im = parallelize(c)
    assert len(d.negs) == (1 << k) - 1
    compare(c, d, im, [rng.randrange(1 << c.n) for _ in range(1000)])
    print("Complete direct dependencies, binary and unary costs:",
          (c.binary(), len(c.negs)), (d.binary(), len(d.negs)))
    cases = 0
    for n in range(17):
        c = Net(n)
        for x in c.inputs()[2:]:
            c.put("~", x)
        d, im = compress(c)
        compare(c, d, im, range(1 << n))
        cases += 1 << n
    print("Joint inverter inputs through 16 positions:", cases)
    cases = 0
    for r in range(1, 129):
        c, d = Net(r - 1), Net(r - 1)
        q = 1 << (r - 1).bit_length()
        raw = c.inputs()[2:]
        a = bisect_flags(c, raw + [0] * (q - r))
        b = interval_flags(d, raw)
        assert len(d.ops) == (2 * r - 3 if r >= 2 else 0)
        assert len(c.ops) == 3 * (q - 1)
        words = [(1 << x) - 1 for x in range(r)]
        u, v = c.evaluate(words), d.evaluate(words)
        assert [u[i] for i in a] == [v[j] for j in b] + [0] * (q - r)
        assert [v[j] for j in b] == [1 << j for j in range(r)]
        cases += r
    print("Rank selections including all padded cases:", cases)


if __name__ == "__main__":
    replay()
