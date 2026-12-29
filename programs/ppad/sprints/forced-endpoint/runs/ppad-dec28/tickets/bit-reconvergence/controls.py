"""Finite checks for the synthetic examples in diamonds.md. Standard library only."""
from itertools import combinations, product
from math import prod


def cube(n):
    return product((0, 1), repeat=n)


def vertex(t, p, tag=()):
    # Colour first. Remaining parity coordinates run in descending order.
    return tuple(reversed(p)) + tuple(t) + tag


def maps(x, v, tagged, flip):
    n = len(x)
    t = (1,) + v[n:2*n] + (0,)
    p = (0,) + tuple(reversed(v[:n]))
    tag = v[2*n:]
    ixs = range(1, n+1)
    if not tagged or tag == (0, 0):
        return (vertex([t[i-1] for i in ixs],
                       [t[i-1] & (p[i-1] ^ x[i-1]) for i in ixs], tag),
                vertex([t[i] & t[i+1] for i in ixs],
                       [p[i] & t[i+1] for i in ixs], tag))
    toggled = (v[0] ^ flip,) + v[1:2*n]
    if tag == (0, 1):
        a = [p[i-1] ^ x[i-1] for i in ixs]
        a[-1] ^= flip
        return vertex([1]*n, a, (1, 0)), v
    if tag == (1, 0):
        return v, toggled + (0, 1)
    mate = (1-v[0],) + v[1:]
    return mate, mate


def expected_edges(x, tagged, flip):
    n = len(x)
    path = []
    for j in range(n+1):
        t = [int(i < j) for i in range(n)]
        p = [t[i] & (sum(x[:i+1]) % 2) for i in range(n)]
        path.append(vertex(t, p, (0, 0) if tagged else ()))
    expected = set(zip(path, path[1:]))
    if tagged:
        tail = path[-1][:-2]
        head = (tail[0] ^ flip,) + tail[1:]
        expected.add((tail + (0, 1), head + (1, 0)))
        for v in cube(2*n):
            expected.add((v + (1, 1), (1-v[0],) + v[1:] + (1, 1)))
    return expected


def check_graphs(n, tagged, flip):
    m = 2*n + 2*tagged
    source = (0,)*m
    columns = {}
    for x in cube(n):
        pairs = {v: maps(x, v, tagged, flip) for v in cube(m)}
        edges = {(v, s) for v, (s, _) in pairs.items() if pairs[s][1] == v}
        assert edges == expected_edges(x, tagged, flip)
        assert pairs[source][1] == source and pairs[source][0] != source
        assert (source, pairs[source][0]) in edges
        ends = ({s for _, s in edges} ^ {v for v, _ in edges}) - {source}
        assert len(ends) == 1 + 2*tagged
        assert {v[0] for v in ends} == ({0, 1} if flip else {sum(x) % 2})

        # Group ALL probes by the proposed fixed wiring and compare truth tables.
        wiring = {}
        for v, (s, p) in pairs.items():
            for output, bit in enumerate(s+p):
                j = output % m
                tags = tuple(range(2*n, m))
                if j >= 2*n:
                    deps = tags
                else:
                    i = n-j if j < n else j-n+1
                    if output < m:
                        deps = () if i == 1 else (n+i-2, n-i+1)
                        if tagged:
                            deps += (j,)
                    else:
                        deps = (j,) + ((n+i,) if i < n else ())
                    deps += tags
                assert len(set(deps)) == len(deps) <= (5 if tagged else 2)
                key = output, deps, tuple(v[a] for a in deps)
                assert wiring.setdefault(key, bit) == bit
        for key, bit in wiring.items():
            columns.setdefault(key, []).append(bit)
    projections = {tuple(x[i] for x in cube(n)) for i in range(n)}
    actual = set(map(tuple, columns.values()))
    allowed = projections | {tuple(1-b for b in c) for c in projections}
    assert projections <= actual <= allowed | {(b,)*(2**n) for b in (0, 1)}
    return 2**(m+n)


def diamond_counts(n, cancel, balanced):
    # input triples are physical gates, unfolded gates, raw additive summands
    level = [(0, 0, 1)]*n
    while len(level) > 1:
        count = len(level)//2 if balanced else 1
        new = []
        for i in range(count):
            (a, b, c), (d, e, f) = level[2*i:2*i+2]
            if cancel:  # q a + (1 - q) a with a a fresh input
                assert not balanced and f == 1
                new.append((a+d+4, 2*b+2*e+4, 2*c+1))
            else:  # q (1 - a) + (1 - q) a
                new.append((a+d+5, 2*b+2*e+5, c+f+2*c*f))
        level = new + level[2*count:]
    return level[0]


def check_diamonds():
    for n in range(1, 17):
        u = 2**(n-1)-1
        assert diamond_counts(n, True, False) == (4*(n-1), 4*u, 2**n-1)
        mass = (3**n-1)//2
        assert diamond_counts(n, False, False) == (5*(n-1), 5*u, mass)
        if n & (n-1) == 0:
            assert diamond_counts(n, False, True) == (5*(n-1), 5*(n*n-1)//3, mass)
    for n in range(1, 8):
        for x in cube(n):
            q = r = x[0]
            for a in x[1:]:
                q = (q & a) | ((1-q) & a)
                r = (r & (1-a)) | ((1-r) & a)
            assert q == x[-1] and r == sum(x) % 2
            assert r == sum((-2)**(d-1)*prod(part)
                            for d in range(1, n+1) for part in combinations(x, d))


def check_atoms(n, steps, xor_first=False):
    # For this finite check only, quotient wire truth tables by complementation.
    universe = (1 << (1 << n))-1
    odds = sum(1 << j for j, x in enumerate(cube(n)) if sum(x) % 2)
    inputs = frozenset(sum(x[i] << j for j, x in enumerate(cube(n))) for i in range(n))
    pools = {inputs}
    maxima = []
    for r in range(steps+1):
        nxt, best = set(), 0
        for pool in pools:
            atoms = {universe}
            for f in pool:
                atoms |= {u & v for u in atoms for v in (f, universe ^ f)}
            for a in atoms:
                best = max(best, abs(2*(a & odds).bit_count() - a.bit_count()))
            if r == steps:
                continue
            for f, g in combinations(pool, 2):
                options = (f & g, f & ~g, g & ~f, universe ^ (f | g))
                for h in ((f ^ g,) if xor_first and r == 0 else options):
                    wire = h if not h & 1 else universe ^ h
                    if wire and wire not in pool:
                        nxt.add(pool | {wire})
        maxima.append(max(best, maxima[-1] if maxima else 0))
        b = int(xor_first and r > 0)
        pairs = (r-b)//2
        assert maxima[-1] <= 2**(b+pairs)
        if max(1, 2*pairs) <= n-b:
            assert maxima[-1] == 2**(b+pairs)
        pools = nxt
    return maxima


if __name__ == "__main__":
    check_diamonds()
    print("checked diamond counts through 16 inputs, values through 7")
    print("vertex cases", sum(check_graphs(n, tagged, flip)
                              for n in range(1, 5)
                              for tagged, flip in [(False, 0), (True, 0), (True, 1)]))
    print("one XOR first, then U2", check_atoms(3, 3, xor_first=True))
    for dim, steps in [(2, 3), (3, 4), (4, 4)]:
        print("U2 maximum absolute alternating sums", dim, check_atoms(dim, steps))
