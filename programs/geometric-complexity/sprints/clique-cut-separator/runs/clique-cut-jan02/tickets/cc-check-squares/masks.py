"""Two-bit, three-label masks on nine labels, with three labels kept isolated.

Group all 4**15 arrays by support. Test physical Boolean gates through their
real intervals, then intersect all restrictions on the two real weights.
The comparison table is generated directly from masks, without a selector.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

K, R, W = 9, 3, 2
H = (1 << W) - 1
labels = tuple(range(K))
edges = list(combinations(labels, 2))
inside = list(combinations(range(6), 2))


def truth():
    table = {tuple(0 for _ in inside): 0}
    masks = [tuple(int(i in a and j in a) for i, j in inside)
             for a in combinations(range(6), R)]
    # Equal masks include arbitrary positive splits of a single integer.
    for a in masks:
        for m in range(1, H+1):
            half = Fraction(m, 2)
            y = tuple((half + half)*bit for bit in a)
            table[y] = m
    for a, b in combinations(masks, 2):
        for p, q in product(range(1, H+1), repeat=2):
            y = tuple(p*x + q*z for x, z in zip(a, b))
            if max(y) <= H:
                assert y not in table
                table[y] = p + q
    return table


def gate(x, y):
    # Lower and upper endpoints of every continuous AND output.
    lo, hi = max(0, x+y-1), min(x, y)
    assert lo == hi and lo in (0, 1)
    return lo


def anybit(seq):
    it = iter(seq)
    v = next(it)
    for u in it:
        v = 1 - gate(1-v, 1-u)
    return v


def selector(on):
    """Execute all the paid support operations at this support pattern."""
    count = 0

    def pair(x, y):
        nonlocal count
        count += 1
        return gate(x, y)

    def union(bits):
        nonlocal count
        count += len(bits)-1
        return anybit(bits)

    g = [[0]*K for _ in labels]
    for i, j in edges:
        # Use the digit 1 as representative. All positive words give the same bit.
        v = int((i, j) in on)
        g[i][j] = g[j][i] = union([(v >> b) & 1 for b in range(W)])
    for i in labels:
        g[i][i] = union([g[i][j] for j in labels if j != i])
    candidates = [(i, j, pair(pair(g[i][i], g[j][j]), 1-g[i][j])) for i, j in edges]
    candidates.extend((i, None, g[i][i]) for i in labels)
    chosen = [[0]*K for _ in range(2)]
    prefix = 0
    for i, j, b in candidates:
        after = union([prefix, b])
        chosen[0][i] += after - prefix
        if j is not None:
            chosen[1][j] += after - prefix
        prefix = after
    f = tuple(map(sum, chosen))
    assert f in ((0, 0), (1, 0), (1, 1))
    vectors = [[sum(pair(s[i], g[i][j]) for i in labels) for j in labels]
               for s in chosen]
    code = {(i, j): sum((1 << t)*pair(v[i], v[j]) for t, v in enumerate(vectors))
            for i, j in edges}
    d = len(edges)
    assert count == d*W + 10*d + 2*K
    N = 2*d*W
    assert 6*N + 4*count + 8*d + 4 == 8*N + 48*d + 8*K + 4
    if any(sum(v) != R*b for v, b in zip(vectors, f)):
        return "size"
    if any(not code[e] for e in on):
        return "uncovered"
    assert not any(code[e] for e in edges if e not in inside)
    return f, tuple(code[e] for e in inside)


def weights(f, types, y):
    """Each edge gives one of 0, a, b, a+b. Return all feasible total masses."""
    lo = [0, 0, 0, 0]
    hi = [0, H*f[0], H*f[1], H*sum(f)]
    for t, v in zip(types, y):
        lo[t] = max(lo[t], v)
        hi[t] = min(hi[t], v)
        if lo[t] > hi[t]:
            return None
    lower = max(lo[3], lo[1]+lo[2])
    upper = min(hi[3], hi[1]+hi[2])
    return (lower, upper) if lower <= upper else None


def check():
    expected = truth()
    assert all(anybit((v >> b) & 1 for b in range(W)) == (v > 0)
               for v in range(H+1))
    rejected = Counter()
    explicit = supports = 0
    accepted = set()
    mass_counts = [0]*(H+1)
    for mask in range(1 << len(inside)):
        indices = [i for i in range(len(inside)) if mask >> i & 1]
        sel = selector({inside[i] for i in indices})
        if isinstance(sel, str):
            rejected[sel] += H**len(indices)
            continue
        supports += 1
        f, types = sel
        for values in product(range(1, H+1), repeat=len(indices)):
            explicit += 1
            word = [0]*len(inside)
            for i, v in zip(indices, values):
                word[i] = v
            y = tuple(word)
            interval = weights(f, types, y)
            m = expected.get(y)
            assert interval == (None if m is None else (m, m))
            if interval is not None:
                accepted.add(y)
            for M in range(1, H+1):
                valid = interval is not None and interval[0] <= M*f[0] <= interval[1]
                assert valid == (m in (0, M))
                mass_counts[M] += valid
    assert accepted == set(expected)
    assert sum(rejected.values()) + explicit == (H+1)**len(inside)
    print("supports, reaching weight test, arrays tested explicitly",
          2**len(inside), supports, explicit)
    print("grouped rejections", dict(rejected), "total arrays", (H+1)**len(inside))
    print("accepted: variable, fixed 1/2/3", len(accepted), mass_counts[1:])


if __name__ == "__main__":
    check()
