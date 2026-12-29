"""Independent small checks of projection.md and groups.md."""

from functools import cache
from itertools import combinations, product


def submasks(i):
    j = i
    while True:
        yield j
        if not j:
            break
        j = (j-1) & i


def bit_positions(i):
    return (j for j in range(i.bit_length()) if i >> j & 1)


def components(size, edges):
    groups = [1 << j for j in range(size)]
    for u, v in edges:
        union = groups[u] | groups[v]
        for k in bit_positions(union):
            groups[k] = union
    return set(groups)


def incidence(rows, symbols):
    edges = list(product(range(rows), range(rows, rows+symbols)))
    rowmask = (1 << rows) - 1
    rel = {}
    reach = {}
    for word in range(1 << len(edges)):
        graph = components(rows+symbols, (edges[e] for e in bit_positions(word)))
        actual = set()
        for chosen in submasks(word):
            parity = 0
            for i in bit_positions(chosen):
                u, v = edges[i]
                parity ^= (1 << u) | (1 << v)
            if parity <= rowmask:
                actual.add(parity)
        target = {x for x in range(1 << rows)
                  if all((c & x).bit_count() % 2 == 0 for c in graph)}
        assert actual == target
        pairs = {((1 << i) | (1 << j)) for i, j in combinations(range(rows), 2)
                 if any(c >> i & 1 and c >> j & 1 for c in graph)}
        span = {0}
        for pair in pairs:
            span |= {x ^ pair for x in span}
        assert span == target
        reach[word] = {i: next(c for c in graph if c >> i & 1) for i in range(rows)}
        rel[word] = pairs
    return reach, rel


def hub_tests():
    rows, symbols = 3, 3
    reach, rel = incidence(rows, symbols)
    edges = [((1 << (symbols*i)) | (1 << (symbols*j))) << a
             for i, j in combinations(range(rows), 2) for a in range(symbols)]
    checks = misses = 0
    valid = []
    for hubs in range(1 << (rows + symbols)):
        good = []
        for mask in range(1 << (rows * symbols)):
            # Actual pair terms supported by any common selected hub.
            compressed = {(1 << i) | (1 << j) for i, j in combinations(range(rows), 2)
                          if reach[mask][i] & reach[mask][j] & hubs}
            good.append(compressed == rel[mask])
        valid.append(good)
    for upper in range(1 << (rows * symbols)):
        paths = [p for p in edges if p & upper == p]
        for lower in submasks(upper):
            interval = [lower | m for m in submasks(upper ^ lower)]
            for hubs, good in enumerate(valid):
                # Compare every allowed word with the two-incidence rule.
                claim = all(hubs & reach[lower | p][((p & -p).bit_length()-1)//symbols]
                            for p in paths)
                actual = all(good[m] for m in interval)
                assert claim == actual
                misses += not claim and good[upper] and good[lower]
                checks += 1
    assert misses
    _, pairs = incidence(4, 2)
    # Left rows swap, right rows preserve. Index 0 is the optional zero pair.
    base = (1 << 1) | (1 << 2) | (1 << 4) | (1 << 7)
    assert len(pairs[base]) == 2 and len(pairs[base+1]) == 6
    print("incidence masks, interval-hub tests, endpoint-only errors:",
          len(rel) + len(pairs), checks, misses)


# Four exterior sites with arbitrary bit choices and all two-site constraints.
N = 4
sites = (1 << N) - 1
edges = list(combinations(range(N), 2))
matchings = [(3, 12), (5, 10), (9, 6)]
tiny = (1, 2, 4, 8, 3, 5, 6, 9, 10, 12)


@cache
def tables(S, domains, rel):
    options = []
    for a in submasks(S):
        if any(not (domains[i] >> ((a >> i) & 1) & 1) for i in bit_positions(S)):
            continue
        for (i, j), allowed in zip(edges, rel):
            if S >> i & S >> j & 1:
                b = (a >> i & 1) + 2*(a >> j & 1)
                if not (allowed >> b & 1):
                    break
        else:
            options.append(a)
    return options


def xor_sets(p, q):
    return {a ^ b for a in p for b in q}


def grouping_tests():
    total = passed = impossible = missed = wrong = 0
    # Add a triangle to the overlapping catalogue. The final site can be a nonsite.
    catalogue = tiny + (7,)
    for relation in product((15, 9, 6), repeat=len(edges)):
        # 15 is free, 9 equality, 6 inequality.
        parts = components(N, (e for e, r in zip(edges, relation) if r != 15))
        for D in (7, 15):
            partitions = [tuple(T & D for T in split) for split in matchings]
            partitions += [tuple(1 << i for i in bit_positions(D))]
            candidates = {}
            for T in {t for p in partitions for t in p}:
                union = sum(c for c in parts if c & T)
                candidates[T] = [s for s in catalogue if union & ~s == 0 and
                                 union & (D ^ T) == 0]
            allowed = [p for p in partitions if all(candidates[T] for T in p)]
            fits = all(any(c & ~s == 0 for s in catalogue) for c in parts)
            for d in product((1, 2, 3), repeat=N):
                total += 1
                if not fits or not allowed:
                    missed += 1
                    continue
                passed += 1
                direct = {(a & D).bit_count() % 2 for a in tables(sites, d, relation)}
                verdict = set()
                if all(tables(s, d, relation) for s in catalogue):
                    for p in allowed:
                        value = {0}
                        for T in p:
                            local = {(a & T).bit_count() % 2 for s in candidates[T]
                                     for a in tables(s, d, relation)}
                            value = xor_sets(value, local)
                        verdict |= value
                assert verdict == direct
                impossible += not verdict
                if verdict:
                    separate = {0}
                    for i in bit_positions(D):
                        marginal = {(a >> i) & 1 for a in tables(sites, d, relation)}
                        separate = xor_sets(separate, marginal)
                    wrong += bool(separate - verdict)
    assert wrong and impossible and missed
    print("group settings, accepted guards, infeasible, uncovered, spurious separate sums:",
          total, passed, impossible, missed, wrong)


if __name__ == "__main__":
    hub_tests()
    grouping_tests()
