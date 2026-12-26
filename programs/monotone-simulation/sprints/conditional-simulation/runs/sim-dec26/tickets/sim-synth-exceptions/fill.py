"""Exact finite checks for the common projection. Python 3.12+, stdlib."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, log2


def edges(vertices):
    return frozenset(combinations(sorted(vertices), 2))


def exposure(v, z, top, parts=0):
    k = (v+1)//2
    J = comb(v, 2)-comb(k+z, 2)
    assert 0 <= top <= J
    threshold = k-parts
    total = Fraction()
    for b in range(1, min(v-k-z, threshold)+1):
        m = b*(threshold-b)+comb(b, 2)
        assert 2*m >= b*(threshold-1)
        total += comb(v-k-z, b)*comb(k+z, threshold-b)*Fraction(comb(top, m), comb(J, m))
    return total


def seven():
    # Two alternatives in one part. 0 needs the first flag, 1 the next two.
    base = edges(range(5))
    spare = sorted(edges(range(7))-base)
    flags = [(0, 2), (1, 2), (1, 3)]
    forced = base.difference(flags, [(0, 1)])
    assert len(forced) == 6 and len(spare) == 11
    weights = (8, 10, 11, 12)
    counts = [w-len(forced)-i for i, w in enumerate(weights)]
    assert counts == [2, 3, 3, 3]
    # Every forbidden event records only the outsider edges of a 4-set.
    patterns = [edges(V)-base for V in combinations(range(7), 4) if max(V) >= 5]
    # Affine permutations on seven points, one multiplier from each sign pair.
    maps = []
    for a, b in product(range(1, 4), range(7)):
        maps.append({(u, v): tuple(sorted(((a*u+b) % 7, (a*v+b) % 7)))
                     for u, v in edges(range(7))})
    for e in edges(range(7)):
        assert {perm[e] for perm in maps} == edges(range(7))

    def label(graph, p):
        return frozenset(maps[p][e] for e in graph)

    def word(x, filler):
        return forced.union(filler, (e for e, value in zip(flags, x, strict=True) if value))

    # A fixed exception per weight, each manufactured to hit a real projection.
    bad = []
    for i, t in enumerate(counts):
        x = [int(j < i) for j in range(3)]
        bad.append(label(word(x, spare[i:i+t]), 4*i))
        assert len(bad[-1]) == weights[i]

    rows = [0]*4
    collisions = [[0]*len(maps) for _ in weights]
    paths = spoiled = unsafe = clean = 0
    for top in combinations(spare, 3):
        for bottom in combinations(top, 2):
            paths += 1
            danger = any(pattern.issubset(top) for pattern in patterns)
            unsafe += int(danger)
            hit = False
            for x in product(range(2), repeat=3):
                i = sum(x)
                filler = bottom if i == 0 else top
                graph = word(x, filler)
                assert len(graph) == weights[i]
                core = edges((0, 2, 3, 4)) <= graph or edges((1, 2, 3, 4)) <= graph
                assert core == bool(x[0] or x[1] and x[2])
                incident = {e: 0 for e in edges(range(7))}
                for p in range(len(maps)):
                    renamed = label(graph, p)
                    if renamed == bad[i]:
                        hit = True
                        collisions[i][p] += 1
                    for e in renamed:
                        incident[e] += 1
                    rows[i] += 1
                assert set(incident.values()) == {weights[i]}
            spoiled += int(hit)
            clean += int(not (danger or hit))
    risk = exposure(7, 1, 3)
    mass = sum(Fraction(len(maps), comb(len(spare), t)) for t in counts)
    for t, hist in zip(counts, collisions, strict=True):
        assert max(hist) == paths//comb(len(spare), t)
    assert 0 < spoiled <= paths*mass
    assert unsafe <= paths*risk and mass+risk < 1 and clean > 0
    print("paths, unsafe, hit, clean, labelled rows", paths, unsafe, spoiled, clean, sum(rows))
    print("union costs", risk, mass, risk+mass)


def placement():
    # Three singleton parts and two original parts, {0,1} and {2}.
    # Data edge 02 is the only available internal pair. Both answers occur.
    v, k, z, p = 9, 5, 1, 2
    core = frozenset(range(k+z))
    all_core = edges(core)
    base = all_core - edges(range(3))
    spare = sorted(edges(range(v))-all_core)
    tests = [(frozenset(V), edges(V)) for V in combinations(range(v), k-p)]
    crossing = [E-all_core for V, E in tests if not V <= core]
    # The prefix has length two. A crossing triangle would need at least two.
    safe = 0
    for pair in combinations(spare, 2):
        if any(C.issubset(pair) for C in crossing):
            continue
        safe += 1
        for bit in (0, 1):
            G = base.union(pair, [(0, 2)] if bit else [])
            seen = frozenset().union(*(V for V, E in tests if E <= G))
            assert seen == core
            assert (edges([0, 2, 3, 4, 5]) <= G) == bool(bit)
    assert 0 < safe < comb(len(spare), 2)
    assert Fraction(safe, comb(len(spare), 2)) >= 1-exposure(v, z, 2, p)
    # Distinct placements and prefixes have disjoint images at both weights.
    words = set()
    for loc in combinations(range(v), len(core)):
        labels = [*loc, *sorted(set(range(v))-set(loc))]
        for pair in combinations(spare, 2):
            if any(C.issubset(pair) for C in crossing):
                continue
            for bit in (0, 1):
                G = base.union(pair, [(0, 2)] if bit else [])
                y = frozenset(tuple(sorted((labels[a], labels[b]))) for a, b in G)
                assert y not in words
                words.add(y)
    assert len(words) == 2*comb(v, len(core))*safe
    print("safe pairs, disjoint words", safe, len(words))


def score():
    checked = 0
    for lo, hi, x, y in product(range(2), repeat=4):
        if lo > hi:
            continue
        guard = x & y
        out = lo if guard else hi
        bits = ((hi | guard), (lo & guard), (x | y))
        assert sum(bits) == out + x + y
        checked += 1
    print("guard cases", checked)


def groups():
    # Maximal optional graph on t groups. One extra missing singleton is decisive.
    tests = 0
    for v in range(16, 201):
        k = (v+1)//2
        for z in range(v//16+1):
            u = v-k-z
            for t in {1, isqrt(v), min(k-3, u)}:
                ns = [u//t+int(j < u % t) for j in range(t)]
                assert min(ns) >= 1 and sum(ns) == u
                J = u*(k+z-t-1) + sum(a*b for a, b in combinations(ns, 2))
                cost = u*(t+1) + sum(comb(a, 2) for a in ns)
                assert J+cost == comb(v, 2)-comb(k+z, 2)
                # Two original singleton parts. Losing their mutual edge
                # removes one available part. The rest are added singletons.
                assert (k-(t+1))+t < k == (k-t)+t
                assert (k-t-1)+t < k == (k-(t-1)-1)+t
                tests += 1
    print("group capacities", tests)


def entropy(p):
    return -p*log2(p)-(1-p)*log2(1-p)


def rates():
    # Rounding and entropy on both parities. Logs here are numerical checks.
    checks = 0
    for v in (64, 65, 128, 129, 256, 257, 512, 513):
        k, N = (v+1)//2, comb(v, 2)
        K = comb(k, 2)
        for w in {(N+2)//3, N//2, 5*N//8, 2*N//3}:
            p = w/N
            I = .75*entropy((4*p-1)/3)
            logOne = log2(comb(N-K, w-K))
            assert abs(logOne - N*I) < 3*v
            for z in (0, 1, v//64):
                J = N-comb(k+z, 2)
                for C in (K, N-J):
                    a = w-C
                    assert 0 <= a <= J
                    assert abs(log2(comb(J, a))-N*I) <= 4*(z+1)*v
                    checks += 1
            if w == N//2:
                print("v, one planted rate, limit", v, round(logOne/N, 6), round(I, 6))
    print("finite rate cases", checks)


if __name__ == "__main__":
    seven()
    placement()
    score()
    groups()
    rates()
