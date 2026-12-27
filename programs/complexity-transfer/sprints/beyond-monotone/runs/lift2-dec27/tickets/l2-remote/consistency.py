"""Check the moving exception on finite carriers and a complete width-four family."""

from collections import Counter
from itertools import combinations, product
from math import comb
from face import components


def domains(m, w):
    return [sum(1 << i for i in s) for k in range(w + 1) for s in combinations(range(m), k)]


def proper_children(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask -= bit


def giant(n, edges, missing):
    blocks = components(range(n), edges, ~missing)
    out = max(blocks, key=len)
    assert 2 * len(out) > n, (missing, blocks)
    return out


def incidence(n, edges):
    return [sum(1 << i for i, e in enumerate(edges) if v in e) for v in range(n)]


def syndrome(n, stars, word):
    return sum(((stars[i] & word).bit_count() % 2) << i for i in range(n))


def robust(n, edges, expected, width=4):
    m = len(edges)
    stars = incidence(n, edges)
    assert max(s.bit_count() for s in stars) <= width
    cells = domains(m, width)
    large = {s: giant(n, edges, s) for s in cells}
    kept = {z for z in range(n) if all(z == v or z in large[d] for v, d in enumerate(stars))}
    assert kept == expected
    clusters = {v: set(range(n)) - large[stars[v]] for v in kept}
    assert set.union(*clusters.values()) == set(range(n))
    assert sum(map(len, clusters.values())) == n
    owners = {u: v for v, group in clusters.items() for u in group}
    assert all(owners[i] == owners[j] or {i, j} <= kept for i, j in edges)
    # Odd charge just at zero. Catalogue addresses by the single missed star.
    exceptions = [[] for _ in stars]
    for word in range(1 << m):
        bad = syndrome(n, stars, word) ^ 1
        if bad.bit_count() == 1:
            exceptions[bad.bit_length() - 1].append(word)
    assert all(exceptions)
    allowed = {s: {x & s for z in large[s] for x in exceptions[z]} for s in cells}
    checks = 0
    for s in cells:
        # A uniform choice among full addresses with any one available
        # exception gives the same uniform marginal on this domain.
        for z in large[s]:
            multiplicity = Counter(x & s for x in exceptions[z])
            assert multiplicity.keys() == allowed[s]
            assert len(set(multiplicity.values())) == 1
        for bit in proper_children(s):
            smaller = s ^ bit
            assert large[s] <= large[smaller]
            assert {val & smaller for val in allowed[s]} == allowed[smaller]
            checks += 1
        for u, star in enumerate(stars):
            if not star & ~s:
                assert all((x & star).bit_count() % 2 == (u == 0) for x in allowed[s])
    # For every robust site, the exceptional word at that site survives
    # simultaneously at all other vertices, even for adjacent toggles.
    near = 0
    for z in kept:
        for x in exceptions[z]:
            for u, star in enumerate(stars):
                if u != z:
                    assert x & star in allowed[star]
            near += 1
    compulsory = 0
    for j, (u, v) in enumerate(edges):
        if {u, v} <= kept:
            assert {x ^ (1 << j) for x in exceptions[u]} == set(exceptions[v])
            compulsory |= 1 << j
    # Every witness on these projected stars is tested, including the
    # possibility of omitting a pendant edge. Larger lists only remove witnesses.
    masks = []
    for star in stars:
        masks.append({s: {(s & x).bit_count() % 2 for x in allowed[star]}
                      for s in range(1 << star.bit_length()) if s & star == s})
    witnesses = 0
    for slope in range(1 << m):
        values = [table[slope & star] for table, star in zip(masks, stars)]
        if any(len(vals) != 1 for vals in values):
            continue
        rhs = [next(iter(vals)) for vals in values]
        if sum(rhs) % 2:
            witnesses += 1
            assert slope & compulsory == compulsory
            odd = [S for S in components(range(n), edges, slope) if sum(rhs[u] for u in S) % 2]
            assert len(odd) == 1 and kept <= odd[0]
    assert witnesses > 0
    print("carrier", n, "edges", m, "domains", len(cells), "projection equalities", checks,
          "robust sites", len(kept), "robust near rows", near, "witnesses", witnesses)
    return allowed


def maximal_family(m, width, tests, extra=()):
    """Delete assignments until every one-edge restriction has both directions of support."""
    table = {}
    cells = sorted(set(domains(m, width)).union(extra))
    for mask in cells:
        candidates = {0}
        for bit in proper_children(mask):
            candidates |= {x | bit for x in candidates}
        for scope, val in tests:
            if scope & ~mask == 0:
                candidates = {x for x in candidates if (x & scope).bit_count() % 2 == val}
        table[mask] = candidates
    changed = True
    while changed:
        changed = False
        for mask in reversed(cells):
            for bit in proper_children(mask):
                child = mask ^ bit
                a, b = table[mask], table[child]
                if not {x & child for x in a} <= b:
                    table[mask] = a = {x for x in a if (x & child) in b}
                    changed = True
                if not b <= {x & child for x in a}:
                    table[child] &= {x & child for x in a}
                    changed = True
    return table


def exercise():
    edges = list(product(range(3), range(3, 6)))
    allowed = robust(6, edges, set(range(6)))
    # Add the joining flag at vertex zero. The far side requires flag zero.
    # Both the flag and every edge of the carrier are counted in the domains.
    stars = incidence(6, edges)
    flag = 1 << len(edges)
    tests = [(stars[0] | flag, 1)] + [(s, 0) for s in stars[1:]] + [(flag, 0)]
    top = maximal_family(len(edges) + 1, 4, tests)
    for domain, entries in top.items():
        assert allowed[domain & ~flag] <= entries
        assert entries and all(x & flag == 0 for x in entries)
    # Directly pinning the flag to one lets the same local test find the contradiction.
    naive = maximal_family(2, 2, [(1, 1), (3, 0), (2, 0)])
    assert all(not entries for entries in naive.values())
    print("with outgoing flag", len(top), "domains", sum(map(len, top.values())),
          "entries. Direct pin surviving entries", sum(map(len, naive.values())))
    # Two parity regions joined by a single flag. The left forces one
    # globally, while the right forces zero. Expose the full right region.
    both = tests[:-1] + [((stars[0] << 10) | flag, 0)] + [(s << 10, 0) for s in stars[1:]]
    small = maximal_family(19, 4, both)
    wide = maximal_family(19, 4, both, (s << 9 for s in range(1024)))
    assert small[flag] == {0, flag} and wide[flag] == {0}
    assert all(wide[s] and wide[s] <= small[s] for s in small)
    assert all(wide[s] == entries for s, entries in top.items())
    print("two regions", len(small), "and", len(wide), "domains, surviving flag values",
          len(small[flag]), "then", len(wide[flag]))
    # Petersen graph with one subdivided edge and an extra leaf at the subdivision.
    other = [(i, (i + 1) % 5) for i in range(5)]
    other += [(i, i + 5) for i in range(5)] + [(i + 5, 5 + (i + 2) % 5) for i in range(5)]
    other.remove((0, 1))
    other += [(0, 10), (10, 1), (10, 11)]
    assert len(set(tuple(sorted(e)) for e in other)) == 17
    robust(12, other, set(range(11)))
    print("width four domain pairs",
          sum(k * comb(m, k) for k in range(1, 5) for m in (9, 17)))


if __name__ == "__main__":
    exercise()
