"""Finite structural controls for interface.md and hall.md. Python standard library."""

from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "neg-chain-bottom"))
from controls import Packed, close  # noqa: E402


def vertices(edges):
    assert len(set(edges)) == len(edges)
    return [([i for i, e in enumerate(edges) if e[shore] == v], False, 1)
            for shore in range(2) for v in sorted({e[shore] for e in edges})]


def probe(c, edges, perm, checks, j):
    row = edges[j][0]
    dom = [(c.one, x if i == j or edges[i][0] != row else c.zero)
           for i, x in enumerate(perm)]
    return close(c, dom, checks)[1]


def cyclic(c, n, e):
    a = [[c.zero] * (2*n) for _ in range(2*n)]
    for t, x in enumerate(c.inputs):
        i, j = divmod(t, n)
        if t != e:
            a[i][n+j] = a[n+j][i] = x
    for k in range(2*n):
        a = [[c.either(a[i][j], c.both(a[i][k], a[k][j]))
              for j in range(2*n)] for i in range(2*n)]
    i, j = divmod(e, n)
    return c.both(c.inputs[e], a[i][n+j])


def nullity(n, edges):
    labels = list(range(2*n))
    d = 0
    for i, j in edges:
        a, b = labels[i], labels[n+j]
        if a == b:
            d += 1
        else:
            labels = [a if x == b else x for x in labels]
    return d


def lanes(columns, nbits):
    # Transpose gate truth tables for the component calculation.
    rows = [0] * (1 << nbits)
    for i, x in enumerate(columns):
        for t, block in enumerate(x.to_bytes((len(rows)+7)//8, 'little')):
            while block:
                j = (block & -block).bit_length()-1
                rows[8*t+j] |= 1 << i
                block &= block - 1
    return rows


def whole_cube(n):
    edges = list(product(range(n), repeat=2))
    c = Packed(n*n)
    checks = vertices(edges)
    p = [probe(c, edges, c.inputs, checks, i) for i in range(n*n)]
    core = [cyclic(c, n, i) for i in range(n*n)]
    y = [c.either(u, v) for u, v in zip(p, core)]
    assert all((x & z) == z for x, z in zip(c.inputs, y))
    possible = [0] * (n*n)
    for perm in permutations(range(n)):
        ids = [i*n + j for i, j in enumerate(perm)]
        match = c.one
        for i in ids:
            match &= c.inputs[i]
        for i in ids:
            possible[i] |= match
            assert match & p[i] == match
    # Independent edge-deletion check of every cycle bit.
    d = [nullity(n, (e for i, e in enumerate(edges) if (x >> i) & 1))
         for x in range(1 << (n*n))]
    for x, cyc in enumerate(lanes(core, n*n)):
        assert cyc == sum(1 << i for i in range(n*n) if d[x] > d[x & ~(1 << i)])
    assert all(d[x] == d[z] for x, z in enumerate(lanes(y, n*n)))
    lost = sum(d[x] != d[z] for x, z in enumerate(lanes(p, n*n)))
    extra = sum((u ^ v).bit_count() for u, v in zip(possible, p))
    print(f'cube n={n} inputs={len(d)} gates={c.gates} P_lost={lost} extra_probes={extra}')


def path(a, b, start, length):
    edges = []
    for i in range(start, start+length):
        edges.extend([(a, i), (i, i)])
        a = i
    return edges + [(a, b)]


def at_least(c, bits):
    # Entry j is the threshold j, including the constant at j=0.
    counts = [c.one] + [c.zero] * len(bits)
    for bit in bits:
        counts = [c.one] + [c.either(counts[j+1], c.both(bit, counts[j]))
                            for j in range(len(bits))]
    return counts


def block(m, length):
    # Each lane chooses arbitrary active sets. Complementary lanes on
    # alternative edges are raw input data here, never NOT gates.
    c = Packed(2*m)
    n = 4*m
    edges, perm, paths = [], [], []
    for i, j in product(range(m), repeat=2):
        for a, b in [(i, m+j), (m+j, i)]:
            chain = path(a, b, n, length)
            n += length
            paths.append((i, j, list(range(len(edges), len(edges)+len(chain)))))
            edges.extend(chain)
            perm.extend([c.one] * len(chain))
    toggles = []
    for i, signal in enumerate(c.inputs):
        w = 2*m+i
        left = (i, w) if i < m else (w, i)
        toggles.append(len(edges))
        edges.extend([left, left[::-1], (w, w)])
        perm.extend([c.one, c.one ^ signal, signal])
    assert n == 4*m+2*length*m*m
    checks = vertices(edges)
    assert len(checks) == 2*n
    probes = [probe(c, edges, perm, checks, i) for i in range(len(edges))]
    counts = []
    for start in [0, m]:
        shore = toggles[start:start+m]
        active = at_least(c, [probes[j+2] for j in shore])
        inactive = at_least(c, [probes[j+1] for j in shore])
        counts.append([c.both(x, y) for x, y in zip(active, inactive[::-1])])
    out = c.zero
    for u, v in zip(*counts):
        out = c.either(out, c.both(u, v))
    # Delete each single position in its own run and check necessity on
    # the forced inputs. The undeleted edge set is fixed across the tests.
    removed = []
    for j in range(len(edges)):
        dom = [(c.one, x if i != j else c.zero) for i, x in enumerate(perm)]
        removed.append(close(c, dom, checks)[1])
    lost = 0
    for x, graph in enumerate(lanes(perm, 2*m)):
        rows, cols = x & ((1 << m)-1), x >> m
        assert graph.bit_count() == 4*m + 2*m*m*(2*length+1)
        assert nullity(n, (e for i, e in enumerate(edges) if (graph >> i) & 1)) == 2*(m-1)**2
        assert bool((out >> x) & 1) == (rows.bit_count() == cols.bit_count())
        if rows.bit_count() != 1 or cols.bit_count() != 1:
            continue
        forced = set()
        for i, j, chain in paths:
            take = (rows >> i) & (cols >> j) & 1
            forced.update(chain[1-take::2])
        for i, s in enumerate(toggles):
            forced.update([s+2] if (x >> i) & 1 else [s, s+1])
        assert len(forced) == n
        for shore in (0, 1):
            assert {edges[i][shore] for i in forced} == set(range(n))
        for i in range(len(edges)):
            assert bool((probes[i] >> x) & 1) == (i in forced)
            assert bool((removed[i] >> x) & 1) == (i not in forced)
        lost += len(forced)
    print(f'block m={m} length={2*length+1} side={n} states={1 << (2*m)} forced_deletions={lost}')


def small_adaptive():
    # Check one schedule whose second mask depends on the first response.
    # This uses a single unbalanced component. No perfect matching exists.
    for m, length in [(5, 0), (5, 1)]:
        edges = []
        for i, j in product(range(m), range(m+1)):
            edges.extend(path(i, j, m+1+(i*(m+1)+j)*length, length))
        c = Packed(0)
        dom = [(c.one, c.one)] * len(edges)
        checks = vertices(edges)
        w = 2*length+1
        for first, alternatives in [([0], ([w], [w*(m+2)])),
                                    ([0, w], ([0], [w, 2*w])),
                                    ([0, w-1] if length else [], ([w], [2*w]))]:
            union = [[0, 0] for _ in edges]
            for a, b in product(range(2), repeat=2):
                final, ok = close(c, dom, checks + [(first, True, a),
                                                    (alternatives[a], True, b)])
                for acc, (x, y) in zip(union, final):
                    acc[0] |= ok & x
                    acc[1] |= ok & y
            assert all(pair == [1, 1] for pair in union)
        print(f'core K5,6 length={w} adaptive_schedules=3 full_support')

    c = Packed(0)
    edges = list(product(range(2), range(3)))
    dom = [(1, 1)] * len(edges)
    checks = vertices(edges)
    assert close(c, dom, checks)[1] == 1
    for rhs in (0, 1):
        assert close(c, dom, checks + [([0], True, rhs)])[1] == 0
    # Add a reversed component and an isolated pair. The probe on the pair
    # stays positive even though neither unbalanced component can be matched.
    triples = edges + list(product(range(2, 5), range(3, 5))) + [(5, 5)]
    assert probe(c, triples, [1]*len(triples), vertices(triples), len(triples)-1)
    print('K2,3 one singleton mask rejects, both unmasked components plus pair pass')


def padded():
    m, n = 32, 1024
    r = (n-4*m)//2
    a = n*n//8
    g = a-2*(m-1)**2
    base = list(product(range(m), range(m, 2*m)))
    core = base + [(v, u) for u, v in base]
    start = 4*m
    # The zero row and column give the tree, then add chords.
    pad = [(0, i) for i in range(r)] + [(i, 0) for i in range(1, r)]
    pad += list(product(range(1, r), repeat=2))[:g]
    pad += [(i, r+i) for i in range(r)] + [(r+i, i) for i in range(r)]
    common = core + [(u+start, v+start) for u, v in pad]
    groups = [{0, m}, set(range(2*m-1))]
    tables = []
    for active in groups:
        edges = common.copy()
        for i in range(2*m):
            w = 2*m+i
            e = (i, w) if i < m else (w, i)
            edges.extend([e, (w, w) if i in active else e[::-1]])
        assert len(edges) == len(set(edges))
        assert nullity(n, edges) == a
        # Arbitrary restrictions including some of the switch edges.
        sample = [nullity(n, ((i, j) for i, j in edges if (3*i+5*j) % 7 < t))
                  for t in (1, 3, 6)]
        tables.append((len(edges), sample))
    assert tables[0] == tables[1]
    print(f'pad n={n} d={a} weight={tables[0][0]} restricted={tables[0][1]}')


if __name__ == '__main__':
    for side in range(1, 5):
        whole_cube(side)
    for size, pairs in [(3, 0), (3, 1), (2, 2)]:
        block(size, pairs)
    small_adaptive()
    padded()
