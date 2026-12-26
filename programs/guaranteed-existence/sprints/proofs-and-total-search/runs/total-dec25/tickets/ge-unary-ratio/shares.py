"""Exact checks of the parity-share construction. No external packages."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations

from rounding import clean, expand, EMPTY

BITS = (0, 1)
PAIRS = tuple(product(BITS, repeat=2))
PADS = ("u", "v")


def cube(names, values):
    return frozenset(zip(names, values, strict=True))


def lit(name, value):
    return frozenset({(name, value)})


def block(node, m):
    return [(node, h) for h in range(m)]


def flag(r, h, a):
    return (r, h, a)


def words(n, z):
    for start in product(BITS, repeat=n-1):
        yield start + ((sum(start)+z) % 2,)


def scaled(terms, c):
    return [(u, c*w) for u, w in terms if c and w]


def multiply(first, second):
    for u, c in first:
        for v, w in second:
            union = u | v
            if len(union) == len(dict(union)):
                yield union, c*w


def pad(u):
    for word in PAIRS:
        yield u | cube(PADS, word)


def value(node, m, z=1, padded=False):
    for word in words(m, z):
        u = cube(block(node, m), word)
        for v in pad(u) if padded else [u]:
            yield v, 1


def gate(p, q, r, m):
    """Build the guarded sources and the signed expansions of P+Q-R and PQ."""
    inputs = (p, q, r)
    phi = (lambda a: a[0], lambda a: a[1], lambda a: a[0] ^ a[1])
    error, both = [], []
    allowed = set()

    def fault(h, label):
        # Signed difference between the actual and intended output of a local check.
        name = (r, h) if label is None else flag(r, h, label)
        for a in PAIRS:
            wanted = phi[2](a) if label is None else int(a == label)
            mismatch = cube(((p, h), (q, h), name), (*a, 1-wanted))
            yield mismatch, 1-2*wanted

    for h in range(m):
        bad = {a: list(fault(h, a)) for a in (*PAIRS, None)}
        for prefix in product(PAIRS, repeat=h):
            head = frozenset((flag(r, i, a), 1) for i, a in enumerate(prefix))
            for idx, node in enumerate(inputs):
                for suffix in product(BITS, repeat=m-h-1):
                    guard = head | cube(block(node, m)[h+1:], suffix)
                    allowed.update(guard | v for terms in bad.values() for v, _ in terms)
                    # Given the other positions, z is the unique bit making odd parity.
                    z = (1 + sum(map(phi[idx], prefix)) + sum(suffix)) % 2
                    local = [item for a in PAIRS if phi[idx](a) == z
                             for item in scaled(bad[a], -1)]
                    if idx == 2:
                        local.extend(scaled(bad[None], 2*z-1))
                    error.extend((guard | u, w if idx < 2 else -w) for u, w in local)
            for suffix in product(PAIRS, repeat=m-h-1):
                guard = head
                for i, a in enumerate(suffix, h+1):
                    guard |= cube(((p, i), (q, i)), a)
                z = tuple((1+sum(map(f, prefix+suffix))) % 2 for f in phi[:2])
                both.extend((guard | u, -w) for u, w in bad[z])

    for x, y in product(words(m, 1), repeat=2):
        u = frozenset((flag(r, i, a), 1) for i, a in enumerate(zip(x, y)))
        for v in pad(u):
            allowed.add(v)
            error.append((v, 2))
            both.append((v, 1))

    assert len(allowed) == 21*4**m - 30*2**m
    assert sum(abs(c) for _, c in error) == 16*4**m - 14*2**m
    assert sum(abs(c) for _, c in both) == (m+1)*4**m
    assert all(len(u) == m+2 for u in allowed)
    assert all(u in allowed for u, _ in error)
    assert all(any(u-set(delset) in allowed for delset in combinations(u, len(u)-m-2))
               for u, _ in both)
    return allowed, error, both


def local_test(m):
    allowed, error, both = gate(0, 1, 2, m)
    p, q, r = [list(value(i, m)) for i in range(3)]
    assert expand(error) == expand(p + q + scaled(r, -1))
    assert expand(both) == expand(multiply(p, q))
    print("m", m, "distinct sources per gate", len(allowed),
          "unmerged term counts", len(error), len(both))


def build(t, m):
    rows = [row for k in range(t) for row in (
        (f"a{k}", f"c{k}"), (f"b{k}", f"c{k}"), (f"a{k}", f"b{k}", f"a{k+1}"))]
    inc = {j: [i for i, row in enumerate(rows) if j in row]
           for j in sorted(set().union(*rows))}
    nodes = {i: {i} for i in range(3*t)}
    gates, allowed = [], set()

    def tree(ids):
        p, total, pair = ids[0], [], []
        for q in ids[1:]:
            r = len(nodes)
            nodes[r] = nodes[p] | nodes[q]
            gates.append((p, q, r))
            sources, error, pair = gate(p, q, r, m)
            allowed.update(sources)
            total += error
            p = r
        return p, total, pair

    root, common, _ = tree(range(3*t))
    test = list(value(root, m, 0, True))
    allowed.update(u for u, _ in test)
    common = test + scaled(common, -1)
    exposed, groups, pairs, out = {}, {}, {}, {}
    for j, ids in inc.items():
        z, err, pairs[j] = tree(ids)
        out[j] = z
        vis = list(value(z, m, 1, True))
        exposed.update((u, j) for u, _ in vis)
        allowed.update(u for u, _ in vis)
        groups[j] = vis + err
    assert len(gates) == 7*t-2
    assert len(allowed) == (7*t-2)*(21*4**m-30*2**m) + (3*t+2)*2**(m+1)
    assert len(set(v for u in allowed for v, _ in u)) == (38*t-10)*m + 2
    assert all(len(u) == m+2 for u in allowed)

    def proof(seed):
        w = {"a0": seed}
        for k in range(t):
            a = w[f"a{k}"]
            w.update({f"b{k}": a, f"c{k}": 1-a, f"a{k+1}": 1-2*a})
        return clean(common + [term for j in inc for term in scaled(groups[j], w[j])])

    escape = list(common)
    for i, row in enumerate(rows):
        j = next(j for j in row if len(inc[j]) == 2)
        escape.extend(multiply(value(i, m), groups[j]))
        escape.extend(scaled(pairs[j], -1))
    escape = clean(escape)
    assert max(map(len, escape)) == 2*m+2
    assert all(any(frozenset(v) in allowed for v in combinations(u, m+2)) for u in escape)
    costs = []
    for witness in (proof(2), proof(Fraction(1, 3)), escape):
        assert expand(witness.items()) == {EMPTY: 1}
        costs.append(sum(map(abs, witness.values())))
    print("t", t, "m", m, "clauses", len(allowed), "masses", *costs)
    return rows, gates, allowed, exposed, out


def projections(t, m):
    rows, gates, allowed, exposed, out = build(t, m)
    other = allowed - exposed.keys()
    seen = {}
    samples = 2**((m-1)*len(rows))
    D = 2**(3*m-3)
    checked = 0
    # One fixed pad value suffices. None of the remaining variables are pads.
    for i, row in enumerate(rows):
        hist = {j: Counter() for j in row}
        for leaves in product(*(words(m, int(u == i)) for u in range(len(rows)))):
            a = dict.fromkeys(PADS, 0)
            for v, word in enumerate(leaves):
                a.update(zip(block(v, m), word))
            for p, q, r in gates:
                for h in range(m):
                    pair = a[p, h], a[q, h]
                    a[r, h] = pair[0] ^ pair[1]
                    for x in PAIRS:
                        a[flag(r, h, x)] = int(x == pair)
            assert all(not (u <= a.items()) for u in other)
            active = [(u, j) for u, j in exposed.items() if u <= a.items()]
            assert sorted(j for u, j in active) == sorted(row)
            for u, j in active:
                for k in range(m):
                    hist[j].update(u | frozenset(extra)
                                   for extra in combinations(a.items()-u, k))
        for j in row:
            # Zero entries are implicit. Compare the full sparse histograms.
            assert all((hits*D) % samples == 0 for hits in hist[j].values())
            assert seen.setdefault(j, hist[j]) == hist[j]
            checked += len(hist[j])
    print("nonzero row/refinement counts checked", checked)


def pair_test(m):
    # The two inputs have opposite parities. Fix the active output and observe
    # ALL input and flag bits at every position other than the omitted one.
    for output in words(m, 1):
        for omit in range(m):
            hist = []
            for bias in BITS:
                counts = Counter()
                for x in words(m, bias):
                    y = tuple(a ^ b for a, b in zip(x, output))
                    assert sum(y) % 2 == 1-bias
                    seen = tuple((a, b, tuple(int((a, b) == z) for z in PAIRS))
                                 for h, (a, b) in enumerate(zip(x, y)) if h != omit)
                    counts[seen] += 1
                hist.append(counts)
            assert hist[0] == hist[1]
        # Observing all first-input shares identifies its parity.
        assert set(words(m, 0)).isdisjoint(words(m, 1))


def budgets(t, m):
    # Formula bounds only. No enumeration of the full CNF here.
    A, E = 16*4**m - 14*2**m, 2**(m+1)
    clauses = (7*t-2)*(21*4**m-30*2**m) + (3*t+2)*E
    common = (3*t-1)*A + E
    rational = common + Fraction(2, 3)*((4*t-1)*A+(3*t+1)*E)
    upper = common + 3*t*(2**(m-1)*(A+E)+(m+1)*4**m)
    lower = Fraction(4*(2**t - 2**(3*m-3)), 3*4**(m-1))
    print("bounds only: t m variables clauses rational_upper integer_lower_ceil escape_upper")
    print(t, m, (38*t-10)*m+2, clauses, rational, -(-lower//1), upper)
    assert lower > upper > rational


if __name__ == "__main__":
    for m in range(1, 6):
        local_test(m)
    for t, m in ((1, 1), (2, 2), (1, 3)):
        projections(t, m)
    build(3, 3)
    for m in range(1, 8):
        pair_test(m)
    print("All two-child marginal tests through m=7 passed.")
    for m in (5, 6):
        budgets(64, m)
