"""Test exchanged rows, shared failure events, and the cap counterexample."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod


def table(n, edges):
    # 0 distinguished, 1..n red, n+1..2*n-1 blue, after public relabelling.
    s, p = list(range(2*n)), list(range(2*n))
    for x, y in edges:
        assert x != y and s[x] == x and p[y] == y
        s[x], p[y] = y, x
    assert p[0] == 0 and s[0] != 0 and p[s[0]] == 0
    start = {i for i in range(2*n) if p[s[i]] == i and s[p[i]] != i}
    stop = {i for i in range(2*n) if p[s[i]] != i and s[p[i]] == i}
    return tuple(zip(s, p)), start, stop


def diff(a, b):
    return {i for i, (x, y) in enumerate(zip(a, b, strict=True)) if x != y}


def exchange(n):
    controls = choices = 0
    for f in permutations(range(n+1)):
        if any(i == v for i, v in enumerate(f)):
            continue
        controls += 1
        t = f.index(0)
        edges = [(i, u) for i, u in enumerate(f) if u]
        first, sources, sinks = table(n, edges)
        assert (sources, sinks) == ({0}, {t})
        marks, spares = Counter(), Counter()
        for j, r in enumerate(i for i in range(1, n+1) if i != t):
            u = f[r]
            if u == t:
                continue
            choices += 1
            g = list(f)
            g[t], g[r] = g[r], g[t]
            assert all(i != v for i, v in enumerate(g))
            assert g.index(0) == r and g[t] == u and g[t] != r
            second, sources, sinks = table(n, [(i,v) for i,v in enumerate(g) if v])
            assert (sources, sinks) == ({0}, {r})
            red, sources, sinks = table(n, [(i,v) for i,v in edges if i != r])
            assert (sources, sinks) == ({0,u}, {r,t})
            assert diff(first, red) == {r,u} and diff(second, red) == {t,u}
            a, b, c = triple = [n+1+(j+i) % (n-1) for i in range(3)]
            blue, sources, sinks = table(n, edges+[(t,a), (b,c)])
            assert (sources, sinks) == ({0,b}, {a,c})
            assert diff(first, blue) == {t,a,b,c}
            marks.update((r,u))
            spares.update(triple)
        assert (sum(marks.values())//2) in [n-2,n-1]
        assert all(2*marks[v]+spares[v] <= 4 for v in range(2*n))
    assert choices >= (n-2)*controls
    print(f"n={n} derangements={controls} directed choices={choices}")


def cap_tails(d, x):
    # Word order: c, v, y, g, b, t. Generate P(S) in parallel on every label.
    # Each column is a bit vector indexed by the vertex number, low bit first.
    size = 4*d+2
    mask = (1 << (1 << size))-1
    columns = [mask // ((1 << (1 << i))+1) << (1 << i) for i in range(size)]
    _, *middle, _ = columns
    v, y, g, b = (middle[i:i+d] for i in range(0,4*d,d))
    previous = [0]+y[:-1]
    image = [y[-1]]
    image += [z if x >> i & 1 else 0 for i,z in enumerate(v)]
    image += [q | z for q,z in zip(previous,v)]
    image += [q & z for q,z in zip(previous,v)]
    image += [g0 & ~b0 for g0,b0 in zip(g,b)]
    image += [0]
    valid = mask
    for a,c in zip(columns,image,strict=True):
        valid &= ~(a ^ c)
    tails = set()
    while valid:
        bit = valid & -valid
        tails.add(bit.bit_length()-1)
        valid ^= bit
    return tails


def check_caps():
    labels = 0
    for d in range(1,5):
        for x in range(1 << d):
            expected = {0} | {1 | (1 << (i+1)) | (((1 << d)-(1 << i)) << (d+1))
                              for i in range(d) if x >> i & 1}
            assert cap_tails(d,x) == expected
            answers = (expected-{0}) | {u | 1 << (4*d+1) for u in expected}
            assert len(answers) == 1+2*x.bit_count()
            assert sum(a & 1 for a in answers) == 2*x.bit_count()
            labels += 1 << (4*d+2)
    for d in range(1,33):
        coeff = sum(Fraction((-1)**j * comb(d,j), 2*j+1) for j in range(d+1))
        assert coeff == Fraction((2**d)*factorial(d), prod(range(1,2*d+2,2))) > 0
    print(f"cap labels={labels} nonzero alternating sums through d=32")


def stress():
    for d in (2,4,8,16,32):
        # The first seed is a constant guess. The others inspect disjoint halves.
        halves = [(1 << (d//2))-1, ((1 << (d//2))-1) << (d//2)]
        for x in [0]+[1 << i for i in range(d)]:
            reports = [True]+[bool(x & mask) for mask in halves]
            assert sum(report == bool(x) for report in reports) == 2
    # One failure shared across all deletion cases. Count nonzero endpoints
    # on a bad seed with the last-bit reset graph, then average over seeds.
    for m in range(2,10):
        for v in range(1 << m):
            assert ((v | 1) & ~1 == v) != ((v & ~1) | 1 == v)
        count = (1 << m)-1
        assert 3 + count == (1 << m)+2
    print("three-seed half budgets and reset graph passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for n in range(4,8):
        exchange(n)
    check_caps()
    stress()
