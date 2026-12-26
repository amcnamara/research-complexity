"""Exact finite checks for boundary.md. Python standard library."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def code_covariances():
    # Sparse Kraus tables at the actual dimension. The completion is
    # the difference between the reset channel and the ten scaled maps.
    h, d = 216, 72
    c = F(1, h*2**20)
    identity = {(i, i): F(1) for i in range(h)}

    def cycle(start, length):
        return {(i if not start <= i < start+length else
                 start+(i-start-1) % length, i): F(1) for i in range(h)}

    tables = [
        [{(i, i): F(1) if i < d else F(1, 2) for i in range(h)}],
        [cycle(d, 2*d)],
        [identity | {(d, 0): F(1, 4)}],
        [identity | {(d, 0): F(-1, 4)}],
        [{(0, 1): 1, (1, 0): 1}],
        [{(0, 2): 1, (2, 0): 1}],
        [cycle(0, d)],
        [{(i, i+j*d): 1 for i in range(d)} for j in (1, 2)],
        [{(0, i): 1} for i in range(h)],
        [{(0, 0): 1}],
    ]

    def gram(symbols, transpose):
        ans = defaultdict(F)
        for label in symbols:
            for matrix in tables[label]:
                cols = defaultdict(list)
                for (i, j), value in matrix.items():
                    a, b = (j, i) if transpose else (i, j)
                    cols[b].append((a, value))
                for col in cols.values():
                    for (i, x), (j, y) in product(col, repeat=2):
                        ans[i, j] += x*y
        return {idx: x for idx, x in ans.items() if x}

    def trace(table):
        return sum(x for (i, j), x in table.items() if i == j)

    p = [c*trace(gram([k], False)) for k in range(10)]
    p.append(1-sum(p))
    assert min(p) > 0
    bits = [[(i >> j) & 1 for i in range(11)] for j in (3, 2, 1, 0)]
    mean = [sum(q*a for q, a in zip(p, bit)) for bit in bits]
    cov = [sum(a*b*q for a, b, q in zip(bits[j], bits[j+1], p))
           - mean[j]*mean[j+1] for j in range(3)]
    # Last bit one, next first bit zero. Neither event includes completion.
    A = gram(range(1, 10, 2), False)
    B = gram(range(8), True)
    assert [(i, j) for i, j in B if i != j] == []
    ab = sum(x*B.get((j, i), 0) for (i, j), x in A.items())
    assert (trace(A), trace(B), ab) == (F(9265, 16), F(8961, 8), F(191301, 64))
    cov.append(c**2*(trace(A)*trace(B)-h*ab))
    assert [s/c**2 for s in cov] == [
        F(-164885663397, 2), -905771284, F(-793624376239, 16), F(381633, 128)]
    print("Code covariance coefficients:", *(s/c**2 for s in cov))


def six_bit_source():
    # cr-noise/lower.md. The active weights are the raw trace masses.
    h, d = 216, 72
    c = F(1, h*2**24)
    weights = {3: (d+F(2*d, 4), d), 5: (h, h),
               6: (h+F(1, 16), h+F(1, 16)), 9: (2*d, 0),
               10: (h, 1), 12: (h, h), 17: (1, 1)}
    p = {2*i+bit: w*c for i, pair in weights.items() for bit, w in enumerate(pair)}
    for b in (0, 1):
        p[36+b] = F(1, 4)-sum(w for j, w in p.items() if j % 2 == b)
    p[0] = F(1, 2)
    assert sum(p.values()) == 1 and min(p.values()) == 0

    def event(mask):
        return sum(q for j, q in p.items() if (j & mask) == mask)

    assert event(1) == F(1, 4)
    star = [event(32 | i)-event(32)*event(i) for i in [16, 8, 4, 2, 1]]
    assert min(map(abs, star)) > 300*c
    assert [x > 0 for x in star] == [False, False, True, False, True]
    # At second address bit 1 the five nonzero raw symbols have diagonal
    # output on identity and diagonal adjoint on identity.
    assert sorted(j for j, q in p.items() if q and j & 16) == [18, 20, 21, 24, 25]
    a = [2*(i < d)+(2*(i == 0)+(i == 1))*h+F(1, h) for i in range(h)]
    b = [3+(i >= d)+(i == 0) for i in range(h)]
    ab = sum(u*v for u, v in zip(a, b))
    assert sum(a) == sum(b) == event(16)/c == 793 and ab == F(607753, 216)
    assert h*ab-sum(a)*sum(b) == -21096
    assert 21096*c*c < 300*c
    print("Six-bit star signs:", ["+" if x > 0 else "-" for x in star],
          "bridge factor:", h*ab-sum(a)*sum(b))
    # Local accounting on the coloring of each two adjacent frames.
    frames = list(product(range(2), repeat=6))
    for x in frames:
        cut = any(z != x[0] for z in x)
        assert changes(x) <= 5*cut
        for y in frames:
            other = any(z != y[0] for z in y)
            assert (x[-1] != y[0]) <= cut+other+(x[1] != y[1])
    print("Frame coloring pairs:", len(frames)**2)


def pairs():
    # Independent replacement of bits multiplies covariance by t**2.
    counts = ((12, 6), (6, 4))
    cases = 0
    for t in [F(j, 32) for j in range(33)]:
        d = [[t*F(x, 26)+(1-t)/4 for x in row] for row in counts]
        marginal = sum(map(sum, d))/2
        both = sum(sum(row)**2 for row in d)/2
        assert both - marginal**2 == F(4, 169)*t**2
        cases += 1
    print("Noisy two-state marginals:", cases)


def changes(colors):
    return sum(i != j for i, j in zip(colors, colors[1:]))


def crossings(colors, phase):
    a = [v for i, v in enumerate(colors) if i % 5 != phase]
    b = colors[phase::5]
    return changes(a), changes(b)


def orders():
    # Check every two-coloring of the observed leaves, even if its
    # minimum-price vertex extension cuts leaf edges rather than the spine.
    cases = 0
    for n in range(2, 15):
        for bits in product(range(2), repeat=n):
            for phase in range(5):
                a, b = crossings(bits, phase)
                assert max(a, b) <= changes(bits)
                cases += 1
    print("Chronological cut/phase pairs:", cases)
    n = 100
    # Concatenate residue classes. In each one put even frame indices first.
    order = sorted(range(n), key=lambda j: (j % 5, (j//5) % 2, j))
    cross = [[crossings([int(i in order[:k]) for i in range(n)], p)[1]
              for p in range(5)] for k in range(n+1)]
    assert [max(col) for col in zip(*cross)] == [19]*5
    assert max(map(min, cross)) == 0
    print("Fifth-stream crossings by nominated prefix:",
          [cross[20*i+10] for i in range(5)])
    # Full independent relabeling of a fixed balanced split by exact counts.
    for n in range(10, 81):
        k = n//3+1
        for phase in range(5):
            l = len(range(phase, n, 5))
            count = sum(comb(l-1, i) for i in range((l-1)//10+1))*2
            assert count <= 2*(F(10, 9)**(l-1))*9**((l-1)//10)
            assert F(comb(n, k)*k**k*(n-k)**(n-k), n**n) >= F(1, n+1)


def remote_panels():
    # Exact covariance upper bound after conditioning on the two remote
    # words. Take arbitrary *correlated* clean panels of two bits each.
    strings = list(product(range(2), repeat=2))
    cases = 0
    for t in [F(j, 16) for j in range(9)]:
        def likelihood(y, x):
            return prod(1+t if a == b else 1-t for a, b in zip(y, x))
        for weights in [[int(i == j) for i in range(4) for j in range(4)],
                        [int((i+j) % 4 == 1) for i in range(4) for j in range(4)],
                        [3*i**2+j+1 for i in range(4) for j in range(4)]]:
            p = [F(w, sum(weights)) for w in weights]
            for y, z in product(strings, repeat=2):
                l = [(likelihood(y, a), likelihood(z, b))
                     for a, b in product(strings, repeat=2)]
                a = sum(w*s for w, (s, _) in zip(p, l))
                b = sum(w*s for w, (_, s) in zip(p, l))
                d = sum(w*s*u for w, (s, u) in zip(p, l))
                assert a*b >= F(1, 16) and abs(d-a*b) <= (6*t)**2
                cases += 1
    print("Scaled noisy panel comparisons:", cases)


def overlap():
    # Overlap coupling at a hidden phase and an external term.
    # Include zero proposal mass and an unused word.
    p = [[F(a, 8) for a in row] for row in [[2, 1, 0, 1, 0], [0, 1, 2, 1, 0]]]
    q = [[F(a, 12) for a in row] for row in
         [[0, 1, 3, 0, 0], [2, 0, 2, 0, 0], [3, 0, 1, 0, 0]]]
    total = lambda rows: list(map(sum, zip(*rows)))
    P, Q = total(p), total(q)
    assert sum(P) == sum(Q) == 1
    m = [[sum(min(x, y)*u*v/(x*y) for x, y, u, v in zip(P, Q, s, r) if x*y)
          for r in q] for s in p]
    assert sum(map(sum, m)) == 1-sum(abs(x-y) for x, y in zip(P, Q))/2
    assert all(a <= b for a, b in zip(map(sum, m), map(sum, p)))
    assert all(a <= b for a, b in zip(total(m), map(sum, q)))
    print("Matched mass:", sum(map(sum, m)))


def geometry():
    # Use integer capacities c = 4 * cost / gamma. Enumerate *all*
    # colorings of a subcubic tree, internal vertices included.
    from random import Random
    rng = Random(261226)
    cases = strict = 0
    for n in range(3, 8):
        for _ in range(24):
            edges = []
            paths = [set() for _ in range(n)]
            clusters = [([i], i) for i in range(n)]
            for parent in range(n, 2*n-1):
                merged = []
                for _ in range(2):
                    cluster, child = clusters.pop(rng.randrange(len(clusters)))
                    for leaf in cluster:
                        paths[leaf].add(len(edges))
                    edges.append((child, parent))
                    merged.extend(cluster)
                clusters.append((merged, parent))
            layers = [rng.randrange(2) for _ in range(n)]
            links = []
            for k in range(2):
                group = [i for i in range(n) if layers[i] == k]
                links += list(zip(group, group[1:]))
            routes = [paths[x] ^ paths[y] for x, y in links]
            c = [rng.randrange(11) for _ in edges]
            # Count the maximum gap in units of gamma/4.
            gap = isolated = 0
            for colors in product(range(2), repeat=2*n-2):
                b = colors+(0,)
                crossed = [j for j, (u, v) in enumerate(edges) if b[u] != b[v]]
                deficit = 4*sum(b[u] != b[v] for u, v in links)-sum(c[j] for j in crossed)
                gap = max(gap, deficit)
                if len(crossed) == 1:
                    isolated = max(isolated, deficit)
            strict += int(gap > isolated)
            live = set(range(len(routes)))
            paid = 0
            for j, limit in enumerate(c):
                hits = {i for i in live if j in routes[i]}
                if len(hits) > limit:
                    live -= hits
                    paid += limit
            gone = len(routes)-len(live)
            assert paid <= gone <= gap
            assert all(sum(j in routes[i] for i in live) <= cap
                       for j, cap in enumerate(c))
            exact = min(sum(drop) for drop in product((0, 1), repeat=len(routes))
                        if all(4*sum(not flag and j in path for flag, path in zip(drop, routes))
                               <= cap for j, cap in enumerate(c)))
            assert gap <= 4*exact
            cases += 1
    print("Tree-routing checks:", cases, "multi-edge improvements:", strict)
    assert strict > 0

    # Interleave two colors inside each block in physical time, but
    # put each color consecutively on a path. Single edge vs. joint test.
    blocks, length = 9, 12
    n = 5*blocks*length
    order = sorted(range(n), key=lambda i: (i//(5*length), (i//5) % 2, i))
    index = {x: j for j, x in enumerate(order)}
    mixed = [int((i//5) % 2) for i in range(n)]
    assert changes([mixed[i] for i in order]) == 2*blocks-1
    for phase in range(5):
        assert crossings(mixed, phase)[1] == blocks*length-1
    # Using the same phase bound for every prefix follows from changes
    # being nonincreasing under taking a subsequence.
    assert max(changes([index[i] < j for i in range(n)])
               for j in range(n+1)) <= length+2
    print("Blocks:", blocks, "frames per block:", length, "joint crossings:",
          blocks*length-1, "paid edges:", 2*blocks-1)


if __name__ == "__main__":
    code_covariances()
    six_bit_source()
    pairs()
    orders()
    remote_panels()
    overlap()
    geometry()
