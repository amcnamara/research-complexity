"""Finite checks for the invariant rank on the degree sweep. No clique search."""
from itertools import combinations


def example(h):
    m = 2*h
    f = 6*m-h-1
    V = 12*m
    flags = [(a, (a+b) % h) for a in range(h) for b in range(2)]
    yes = {2*a for a in range(h)}
    no = (yes - {0}) | {3, 5}
    assert len(yes) == h and len(no) == h+1
    assert all(flags[a][0] for a in no)
    assert len({flags[a][1] for a in yes}) == h
    fillers = range(f)
    cols = range(f, f+2*m)
    rows = range(f+2*m, f+3*m)
    pads = range(f+3*m, f+4*m)
    spare = f+4*m
    base = [0]*V

    def link(adj, a, b):
        assert a != b and not (adj[a] >> b) & 1
        adj[a] |= 1 << b
        adj[b] |= 1 << a

    for a, b in combinations(fillers, 2):
        link(base, a, b)
    for j, k in combinations(range(m), 2):
        if all(a != b for a, b in zip(flags[j], flags[k])):
            link(base, cols[j], cols[k])
    for v in cols:
        for a in fillers:
            link(base, v, a)
        for a in pads[:f+m-base[v].bit_count()]:
            link(base, v, a)
        assert base[v].bit_count() == f+m
    for a in rows:
        for b in fillers[1:]:
            link(base, a, b)

    def measure(adj):
        deg = [a.bit_count() for a in adj]
        scores = []
        for j in range(h-1):
            high = [a for a in range(V) if deg[a] >= f+m+j+1]
            mask = sum(1 << a for a in high)
            count = sum((adj[a] & mask).bit_count() >= f+j+1 for a in high)
            scores.append(int(count >= f+j+h+1))
        return sorted(deg), scores

    gain = 0
    ranges = set()
    for i, selector in enumerate(rows):
        fixed = base.copy()
        for a in rows:
            link(fixed, a, 0 if a == selector else spare)
        for a in rows[:i]:
            for b in cols:
                link(fixed, a, b)

        def probe(word, p):
            adj = fixed.copy()
            for k in word:
                link(adj, selector, cols[k])
            for b in cols[m:m+p]:
                link(adj, selector, b)
            return measure(adj)

        last = None
        for p in range(m+1):
            dy, sy = probe(yes, p)
            dn, sn = probe(no, p)
            for j, (a, b) in enumerate(zip(sy, sn)):
                assert a == (j < i or (j == i and h+p >= m+i+1))
                assert b == (j <= i)
            gain += 5*(sum(sn)-sum(sy))
            if p:
                assert dy == last[0]
                if i < h-1 and p <= h:
                    assert sum(last[1])-sum(sy) == 1
                    ranges.add(2*m*i+p+h)
            last = dn, sn
    sites = m*(m+1)
    assert gain == 5*sum(h+i+1 for i in range(h-1)) > sites
    assert len(ranges) == h*(h-1) and 5*len(ranges) > 3*sites/4
    return sites, gain, len(ranges)


if __name__ == "__main__":
    for size in (4, 5, 8, 12, 16):
        print(size, *example(size))
