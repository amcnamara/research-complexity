"""Toy tests for reused lookups, crossing records and surviving flags."""

from itertools import combinations, product


def table_tests():
    # Use four addresses of three bits each and two parity bits as outputs.
    sites = list(combinations(range(4), 3))
    words = list(product((0,1), repeat=4))

    def read(v, j):
        a, b, c = (v[t] for t in sites[j])
        return 2*(a ^ b) + (b ^ c)

    # Fixing at most one site in one address retains every output.
    tries = checks = 0
    for partial in product((-1, 0, 1), repeat=4):
        matches = [v for v in words if all(p == -1 or p == r for p,r in zip(partial, v))]
        for j,s in enumerate(sites):
            choices = {read(v,j) for v in matches}
            assert (len(choices) == 4) == (sum(partial[t] >= 0 for t in s) <= 1)
            checks += 1
    for i,x,y in product(range(4), words, words):
        j = read(x, i)
        value = j if read(y, j) == i else None
        for q in range(4):
            rev = read(y,q)
            check = (rev == i and read(x, rev) == q)
            assert check == (q == value)
            tries += 1
    return checks, tries


def toy():
    # Four vertices, all seven nonconstant cuts, five bins, two bins per scan.
    vertices = tuple(range(4))
    edges = tuple(combinations(vertices, 2))
    bins = range(5)
    scans = list(combinations(bins, 2))[:7]
    crosses = [{e for e in edges if (z >> e[0] ^ z >> e[1]) & 1} for z in range(1,8)]
    records = []
    for e in edges:
        for p in range(1 << 5):
            need = {j for j in bins if (p >> j & 1)}
            if 2*len(need) > len(bins) and all(need.intersection(a)
                                                for a,c in zip(scans,crosses) if e in c):
                records.append((e,need))

    def holds(vals, r):
        return all(vals[j] == r for j in records[r][1])

    def all_edges(vals):
        win = [r for r in range(len(records)) if holds(vals, r)]
        assert len(win) <= 1
        return {records[r][0] for r in win}

    def verify(vals):
        full = all_edges(vals)
        for read,cut in zip(scans,crosses):
            candidates = {vals[j] for j in read if vals[j] is not None}
            assert {records[c][0] for c in candidates if holds(vals, c)} & cut == full & cut

    tests = live = 0
    for r,(_,p) in enumerate(records):
        for bad in [None, *p]:
            vals = [r if j in p and j != bad else None for j in bins]
            verify(vals)
            tests += 1
        for t,(_,q) in enumerate(records):
            verify([r if j in p else (t if j in q else None) for j in bins])
            tests += 1

    for mask in range(1 << 5):
        marked = {j for j in bins if mask >> j & 1}
        if 2*len(marked) >= len(bins):
            continue
        covered = set().union(*(c for c,a in zip(crosses,scans) if set(a) <= marked))
        for r in range(len(records)):
            base = [r if j in marked else None for j in bins]
            assert not all_edges(base)
            for e in set(edges)-covered:
                rr = records.index((e,set(bins)-marked))
                assert all_edges([t if j in marked else rr for j,t in enumerate(base)]) == {e}
                live += 1
    return len(records), tests*7, live


if __name__ == "__main__":
    print("table rows and reverse tests", table_tests())
    print("records, cut checks, possible flips", toy())
