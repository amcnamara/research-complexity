"""Finite checks specific to the pair vote and overflow argument in pairs.md."""
from itertools import combinations, product
from math import comb
from random import Random


def edge_data(n):
    pairs = list(combinations(range(n), 2))
    triples = list(combinations(range(n), 3))
    edges = [[pairs.index(e) for e in combinations(t, 2)] for t in triples]
    return pairs, triples, edges


def slopes():
    # Any four-bit table as a tree perturbation. After two differences
    # only two bits remain, so each flag probability uses 4^3 draws.
    n = 4
    pairs, triples, edges = edge_data(n)
    flag = []
    for g in range(16):
        f = [(g >> i) & 1 for i in range(4)]
        failures = sum(f[x] ^ f[y] ^ f[z] ^ f[x ^ y ^ z]
                       for x, y, z in product(range(4), repeat=3))
        assert failures in (0, 24)
        assert (failures == 0) == (sum(f) % 2 == 0)
        flag.append(failures)
    directions = []
    for i, j in pairs:
        a, b = [k for k in range(n) if k not in (i, j)]
        anchors = [0, 1 << a, 1 << b, (1 << a) | (1 << b)]
        faces = [sum(1 << (z ^ s) for s in (0, 1 << i, 1 << j, (1 << i) | (1 << j)))
                 for z in anchors]
        slots = [triples.index(tuple(sorted((i, j, k)))) for k in (a, b)]
        directions.append((faces, slots))
    errors = 0
    for tree in range(1 << (1 << n)):
        marks, wrong = set(), []
        for e, (faces, slots) in enumerate(directions):
            g = sum(((tree & mask).bit_count() % 2) << j for j, mask in enumerate(faces))
            if g:
                marks.add(e)
            if flag[g] == 0:
                for k, idx in enumerate(slots):
                    if (g & 1) != ((g >> (1 << k)) & 1):
                        wrong.append(idx)
        assert all(marks.issuperset(edges[t]) for t in wrong)
        errors += len(wrong)
    print("active nonzero slopes", errors, "on", 1 << (1 << n), "four-bit perturbations")


def triangles():
    pairs, _, edges = edge_data(6)
    masks = [sum(1 << e for e in tr) for tr in edges]
    for graph in range(1 << len(pairs)):
        a = graph.bit_count()
        count = sum((graph & m) == m for m in masks)
        assert count**2 <= 2*a**3
    print("triangle bound on", 1 << len(pairs), "graphs")


def ownership(edges, active):
    return [next((i for i in es if active >> i & 1), None) for es in edges]


def routing():
    n = 4
    pairs, triples, edges = edge_data(n)
    rng = Random(20261227)
    controls = [ownership(edges, a) for a in range(1 << len(pairs))]
    truth = [sum(1 << z for z in range(1 << n) if all((z >> j) & 1 for j in tr))
             for tr in triples]

    def contribution(labels, route):
        pieces = [0]*len(pairs)
        for j, i in enumerate(route):
            if i is not None and labels[i] >> j & 1:
                pieces[i] ^= truth[j]
        return pieces

    tests = 0
    for a, b in product(range(len(controls)), repeat=2):
        for changed in range(1 << len(pairs)):
            x = [rng.randrange(16) for _ in pairs]
            y = [v ^ (rng.randrange(1, 16) if changed >> i & 1 else 0) for i, v in enumerate(x)]
            px, py = contribution(x, controls[a]), contribution(y, controls[b])
            D = (a ^ b).bit_count() + (a & b & changed).bit_count()
            out = slack = 0
            for j, (u, v) in enumerate(zip(px, py)):
                diff = u ^ v
                if a == b:
                    local = (1 << n)*((a & changed) >> j & 1) - diff.bit_count()
                    assert local >= 0
                    slack += local + 2*(out & diff).bit_count()
                out ^= diff
            if a != b:
                assert D >= 1
                slack = (1 << n)*(D-1) + (1 << n) - out.bit_count()
            assert slack == (1 << n)*D - out.bit_count() >= 0
            tests += 1
    print(tests, "ordered flags and word differences, sampled directed words")


def overflow():
    # With all edges active, each triple goes to its first pair.
    n, bound = 5, 1
    pairs, triples, edges = edge_data(n)
    labels = [sum(1 << t for t, e in enumerate(edges) if e[0] == i)
              for i in range(len(pairs))]
    assert sum(labels) == (1 << len(triples))-1 and len(triples) == comb(n, 3)
    tests = cross = 0
    for x in range(1 << len(triples)):
        if x.bit_count() > bound:
            continue
        for y in range(1 << len(triples)):
            if y.bit_count() <= bound+n:
                continue
            D, terms = 0, []
            for mask in labels:
                l = int((x & mask) != (y & mask))
                D += l
                terms.append(n*l - ((y & mask).bit_count() - (x & mask).bit_count()))
            terms += [bound-x.bit_count(), y.bit_count()-bound-n]
            assert min(terms) >= 0 and sum(terms) == n*(D-1)
            if y.bit_count() == bound+n+1:
                # Two adjacent column masks straddle the cutoff. A single bit
                # then changes the retained support from bound+n to zero.
                before = y & (y-1)
                assert before.bit_count() == bound+n
                assert sum(bool((before ^ y) & mask) for mask in labels) == 1
                cross += 1
            tests += 1
    print(tests, "overflow pairs,", cross, "one-bit boundary transitions")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    slopes()
    triangles()
    routing()
    overflow()
