"""Small structural tests for exchange.md, printed.md and the tuple rules.
All tables here are synthetic. No search or promise recognition is required
by the reductions. Run with python3 -B checks.py.
"""

from collections import Counter
from itertools import combinations, permutations, product

from layout import inverse


def cycle(n, start, h):
    return tuple(1+(start+t) % (n-1) for t in range(h))


def delete(f, block):
    return tuple(0 if j in block else j for j in f)


def swap(f, j):
    return tuple(j if a == 0 else 0 if a == j else a for a in f)


def read(f, p, row):
    t, i = row
    return f[i] if t == "F" else p[i]


def graph(f):
    """A joint proposal pair for each vertex in the auxiliary graph."""
    n, p = len(f), inverse(f)
    half = 1 << (2*n-1).bit_length()
    a, b, c = (lambda i: 1+i), (lambda j: n+j), (lambda i: half+i)
    pred = list(range(2*half))
    succ = pred.copy()
    succ[0] = a(0)
    for i, j in enumerate(f):
        pred[a(i)] = b(i) if i else 0
        if j == n:
            succ[a(i)] = c(i)
            pred[c(i)] = a(i)
        elif j:
            succ[a(i)] = b(j)
    for j in range(1, n):
        succ[b(j)] = a(j)
        if p[j] < n:
            pred[b(j)] = a(p[j])
    assert not pred[0] and succ[0] and not pred[succ[0]]
    ans = {i for i in range(1, 2*half) if (succ[pred[i]] == i) != (pred[succ[i]] == i)}
    assert {int(i >= half) for i in ans} == {int(n in f)}
    assert len(ans) == (1 if n in f else 2*f.count(0)-1)


def exchange(n, h):
    """Charge a different probe pattern per control. Check both forward and
    inverse record changes even if the names of all surviving rows are free.
    """
    trials = set()
    missed = Counter()
    for f in permutations(range(n)):
        graph(f)
        red = tuple(n if x == 0 else x for x in f)
        assert inverse(f) == inverse(red)
        graph(red)
        for start in range(n-1):
            block = cycle(n, start, h)
            erased = delete(f, block)
            graph(erased)
            pe = inverse(erased)
            roots = {f.index(j) for j in (0, *block)}
            signatures = set()
            for offset, j in enumerate((0, *block)):
                g = swap(f, j)
                trial = (g, offset, start)
                assert trial not in trials
                trials.add(trial)
                assert swap(g, j) == f and delete(g, block) == erased
                pg = inverse(g)
                root = g.index(0)
                assert root == f.index(j)
                changed = {("F", pg[l]) for l in block} | {("P", l) for l in block}
                assert all((read(g, pg, rec) != read(erased, pe, rec)) == (rec in changed)
                           for rec in ([("F", i) for i in range(n)]+[("P", i) for i in range(1, n)]))
                test = {("F", root), ("P", 1+root % (n-1)), ("F", g[0])}
                if changed & test:
                    missed[g, offset] += 1
                    continue
                assert all(read(g, pg, t) == read(erased, pe, t) for t in test)
                marked = frozenset(i for k, i in test if k == "F" and i in roots)
                assert marked == {root} and marked not in signatures
                signatures.add(marked)
    for (g, _), count in missed.items():
        assert count <= h*len({1+g.index(0) % (n-1), g[g[0]]}-{0})
    return len(trials), len(trials)-sum(missed.values())


def subsets():
    """Enumerate candidate tuples including unsorted lists and repetitions."""
    perimeter = range(8)
    total = 0
    for size in range(1, 4):
        for occupied in combinations(perimeter, size):
            for length in (size, 2 if size % 2 == 0 else 1):
                names = [xs for xs in product(perimeter, repeat=length)
                         if all(x in occupied for x in xs)
                         and all(a < b for a, b in zip(xs, xs[1:]))]
                assert len(names) == (1 if size == length else 3)
            copies = [frozenset(xs) for j in (1, 2, 3) for xs in combinations(occupied, j)]
            assert sum(1 if len(t) % 2 else -1 for t in copies) == 1
            for p, tag in product(occupied, copies):
                if tag == {p}:
                    continue
                mate = tag ^ {p}
                assert mate in copies and (mate ^ {p}) == tag and mate != {p}
                assert (len(mate)+len(tag)) % 2
            total += 1
    return total


K, N = 4, 16


def field(x):
    return x.bit_count() % 2


def fibres():
    """One row of four ones. Changing a field can preserve any three bits."""
    tested = 0
    for size in range(K):
        for fixed in combinations(range(K), size):
            grouped = Counter((field(x), tuple(x >> i & 1 for i in fixed)) for x in range(N))
            assert len(grouped) == 2 << size
            assert set(grouped.values()) == {1 << (K-size-1)}
            tested += len(grouped)//2
    return tested


def addresses(f, seed):
    p = inverse(f)
    addr = {}
    for kind, values in (("F", f), ("P", p)):
        for row, v in enumerate(values):
            if not row and kind == "P":
                continue
            for j in range(K+1):
                low = (seed+3*row+j) % (N//2)
                addr[kind, row, j] = low + (N//2)*(field(low) ^ ((v >> j) & 1))
    return addr


def build(addr):
    """Instantiate aligned gates. Wire zero and one are constants, then K inputs."""
    gates, taps = [], {}
    inputs = K+2

    def gate(op, x, y=0):
        num = len(gates)+inputs
        assert 0 <= x < num and 0 <= y < num
        gates.append((op, x, y))
        return num

    def block(wire):
        while (inputs+len(gates)) % N:
            gate(0, 0)
        base = inputs+len(gates)
        for offset in range(N):
            gate(12, wire(field(offset)))
        return base

    def tap(base, key):
        assert base % N == 0
        taps[len(gates)] = key
        return gate(12, base+addr[key])

    def index(bits):
        nodes = [(bit, []) for bit in bits]
        while len(nodes) > 1:
            reduced = []
            for (left, lo), (right, hi) in zip(nodes[::2], nodes[1::2]):
                reduced.append((gate(14, left, right), [gate(14, x, y) for x, y in zip(lo, hi)]+[right]))
            nodes = reduced
        return nodes[0]

    chunks = [(gate(3, j+2), j+2) for j in range(K)]
    equal = [1]
    for pair in reversed(chunks):
        equal = [gate(8, prefix, part) for prefix in equal for part in pair]
    blocks = [block(pair.__getitem__) for pair in chunks]
    low, high = block(lambda v: 1-v), block(lambda v: v)

    def matches(table, index):
        result = tap(low, (table, index, K))
        for j in range(K):
            result = gate(8, result, tap(blocks[j], (table, index, j)))
        return result

    _, forward = index([0]+[matches("P", j) for j in range(1, N)])
    exit_bit = 0
    for i in range(N):
        exit_bit = gate(14, exit_bit, gate(8, equal[i], tap(high, ("F", i, K))))
    present, backward = index([matches("F", i) for i in range(N)])
    used = gate(8, present, gate(3, equal[0]))
    return gates, taps, (forward+[exit_bit], [gate(8, w, used) for w in backward]+[gate(3, used)])


def evaluate(gates, outputs, z):
    data = [0, 1]+[(z >> j) & 1 for j in range(K)]
    for op, x, y in gates:
        data.append(op >> (2*data[x]+data[y]) & 1)
    return tuple(sum(data[x] << j for j, x in enumerate(group)) for group in outputs)


def lookups():
    baseline = build(addresses(tuple(range(N)), 0))
    total = 0
    for rotation, kind, seed in product(range(N), range(3), range(N//2)):
        control = tuple((i+rotation) % N for i in range(N))
        f = (control, tuple(N if j == 0 else j for j in control),
             delete(control, (1, N-1)))[kind]
        p = inverse(f)
        addr = addresses(f, seed)
        gates, taps, outputs = build(addr)
        assert (taps, outputs) == baseline[1:] and len(gates) == len(baseline[0])
        for i, ((op, x, y), (op0, x0, y0)) in enumerate(zip(gates, baseline[0])):
            assert op == op0 and y == y0 and x//N == x0//N
            assert x % N == addr[taps[i]] if i in taps else x == x0
        for z in range(N):
            assert evaluate(gates, outputs, z) == (f[z], p[z])
            total += 1
    return total, len(gates), len(taps)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("perimeter subsets", subsets())
    print("trials and survivors", {(n, h): exchange(n, h)
          for n in range(3, 7) for h in range(1, min(n, 4))})
    print("partial field assignments", fibres())
    print("lookup tests, gates and taps", lookups())
