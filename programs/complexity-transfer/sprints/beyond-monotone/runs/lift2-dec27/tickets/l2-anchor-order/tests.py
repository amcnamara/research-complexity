"""Finite structural checks for the anchoring obstruction. No randomness."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def bits(x, n):
    return {v for v in range(n) if x >> v & 1}


def incidence(edges):
    boundary = [0]
    for u, v in edges:
        boundary.extend([b ^ (1 << u) ^ (1 << v) for b in boundary])
    return boundary


def sparse():
    # Every simple graph on five vertices, with any induced matching
    # allowed as the set of toggled edges. Every odd visible support.
    n = 5
    possible = tuple(combinations(range(n), 2))
    checks = [0, 0]
    for graph in range(1 << len(possible)):
        edges = [possible[j] for j in bits(graph, len(possible))]
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        toggles = []
        for mask in range(1 << len(edges)):
            chosen = [edges[i] for i in bits(mask, len(edges))]
            T = {v for e in chosen for v in e}
            if len(T) == 2*len(chosen) and all(len(adj[v]&T) == 1 for v in T):
                toggles.append(T)
        for mask in range(1, 1 << n):
            A = bits(mask, n)
            if len(A) % 2 == 0:
                continue
            singles = [v for v in A if not (adj[v]&A)]
            if singles:
                for u in singles:
                    for T in toggles:
                        assert (A^T) & ({u} | adj[u])
                        checks[0] += 1
            else:
                triples = [{u, v, w} for v in A for u, w in combinations(adj[v]&A, 2)]
                assert triples
                for triple in triples:
                    for T in toggles:
                        assert (A^T) & triple
                        checks[1] += 1
    print("induced matching, single and triple", checks)


def base():
    edges = list(combinations(range(4), 2))
    vec = incidence(edges)
    allbits = (1 << len(edges))-1
    slopes = [allbits ^ omit for omit in range(1 << len(edges))
              if vec[omit].bit_count() == 2*omit.bit_count()]
    # All matchings on K4, including non-induced ones. The fixed charge
    # has three ones. All offsets and every actual anchor are tested.
    for s0, s in product(slopes, repeat=2):
        deg = Counter(v for j in bits(s0^s, len(edges)) for v in edges[j])
        assert max(deg.values(), default=0) <= 2
    checks = 0
    for s in slopes:
        for t, a in product(range(len(vec)), repeat=2):
            z = 7 ^ vec[t ^ (a&s)]
            for x in range(len(vec)):
                assert z ^ vec[(x^a)&s] == 7 ^ vec[t ^ (x&s)]
                checks += 1
        assert set(Counter(vec[x&s] for x in range(len(vec))).values()) == {8}
    print("K4 slope pairs", len(slopes)**2, "offset and address tests", checks)


def path_words():
    # All local mask families with no complementary pair.
    valid = tests = violations = 0
    parity = lambda word: (word ^ (word >> 1)) & 3
    for family in range(1, 256):
        options = bits(family, 8)
        ok = not any((7^s) in options for s in options)
        valid += ok
        ambiguous = False
        for u, p in product(range(8), range(4)):
            candidates = {u&s for s in options if parity(u&s) == p}
            if ok:
                assert len(candidates) <= 1
                tests += 1
            elif len(candidates) > 1:
                ambiguous = True
        assert ambiguous == (not ok)
        violations += ambiguous
    print("mask families", valid, "local tests", tests, "ambiguous controls", violations)


def subdivisions():
    # Triangle with each edge replaced by a path of length three.
    n = 9
    edges = [(i, (i+1) % n) for i in range(n)]
    vec = incidence(edges)
    shores = [U for U in range(1 << n) if U.bit_count() == (n-1)//2 and not U&1]
    cuts = [sum((1 << i) for i, (u, v) in enumerate(edges)
                if ((U >> u) ^ (U >> v)) & 1) for U in shores]
    heavy = (3, 5, 6, 7)
    ordinary = []
    for s in range(1 << n):
        q = max(1, n - s.bit_count())
        bad = sum((s >> j & 7) not in heavy for j in (0, 3, 6))
        assert bad <= q-1
        if not bad:
            ordinary.append(s)
        multiplicity = max(Counter(t&s for t in cuts).values())
        assert comb(n-1, (n-1)//2) <= multiplicity*(1 << (n-q))
    for s, t in product(ordinary, repeat=2):
        assert all(((s^t) >> j & 7) != 7 for j in (0, 3, 6))
    # Exhaust all address differences and all fixed singletons, including
    # charges at the inserted vertices. If a path fails internally, revealing
    # that path recovers a real answer. If there is no failure anywhere
    # incident to a predicted endpoint, that endpoint itself must be wrong.
    checks = 0
    for u, z in product(range(1 << n), range(n)):
        passing = []
        for j in (0, 3, 6):
            choices = {u & (m << j) for m in heavy}
            mask = 6 << j
            passing.append([p for p in choices if (vec[p] ^ (1 << z)) & mask == 0])
            assert len(passing[-1]) <= 1
        if all(passing):
            predicted = vec[sum(a[0] for a in passing)] ^ (1 << z)
            v = (predicted & -predicted).bit_length()-1
            assert v in (0, 3, 6)
            neighborhood = sum(1 << ((v + off) % n) for off in range(-2, 3))
        else:
            neighborhood = 6 << (3*passing.index([]))
        for s in ordinary:
            assert (vec[u & s] ^ (1 << z)) & neighborhood
            checks += 1
    print("physical masks", 1 << n, "ordinary pairs", len(ordinary)**2, "anchored checks", checks)


def suppression():
    # All Boolean factorizations and all possible internal demands.
    # The prefix labels h start at zero. Every later value is free.
    passed = cost = witness = 0
    for length in range(1, 7):
        end = 1 << (length-1)
        full = (end << 1)-1
        for prefix in range(0, full+1, 2):
            equal = full ^ prefix
            for u, s in product(range(full+1), repeat=2):
                predicted = (u & equal == equal) and (s & equal == equal)
                corrected = (u & s) ^ prefix
                if corrected in (0, full):
                    assert predicted == bool(corrected & 1)
                    passed += 1
                if predicted != bool(corrected & 1) or predicted != bool(corrected & end):
                    assert corrected not in (0, full)
                    if bool(corrected & 1) == bool(corrected & end):
                        assert corrected & 1 and ((~u & equal) or (~s & equal))
                        witness += 1
                    cost += 1
    print("suppression, passing, endpoint mismatches, extra witness", passed, cost, witness)


def colors():
    # Slot control on four extra paths and all possible orderings.
    indices = tuple(range(4))
    assignments = list(product(range(2), repeat=len(indices)))
    service = {}
    for word in assignments:
        service[word] = []
        for i in indices:
            active = []
            for slot in (0, 1):
                products = [int(i == j) * int(a != slot) for j, a in enumerate(word)]
                if not any(products):
                    active.append(slot)
            assert active == [word[i]]
            service[word].append(active[0])
    options = last = 0
    for size in (2, 3, 4):
        for I in permutations(indices, size):
            together = [w for w in assignments if len({service[w][i] for i in I}) == 1]
            for a, y in product(together, repeat=2):
                for pos, i in enumerate(I):
                    if all(a[j] == y[j] for j in I[pos+1:]):
                        if pos+1 < size:
                            assert a[i] == y[i]
                            options += 1
                        elif a[i] != y[i]:
                            last += 1
    assert last
    print("ordered nonfinal options", options, "final switches", last)


if __name__ == "__main__":
    sparse()
    base()
    path_words()
    subdivisions()
    suppression()
    colors()
