"""Incidence and local output checks on the two-flag image, no search."""
from collections import Counter
from itertools import combinations, product
from math import ceil

EDGES = list(combinations(range(4), 2))


def triples(B):
    """Return variable triples without signs. The endpoint pair shares support."""
    for e in EDGES:
        for j in range(B):
            s = ("s", e, j)
            ps = [("p", e, i) for i in (j, j+1) if 0 < i < B]
            if len(ps) == 1:
                for _ in range(2):
                    yield [s, *ps, ("d", e, j)]
            else:
                yield [s, *ps]
            yield [s, ("z", e, j, 0), ("z", e, j, 1)]
    for v in range(4):
        star = [e for e in EDGES if v in e]
        assert len(star) == 3
        for groups in product(range(B), repeat=3):
            for bits in product(range(2), repeat=3):
                if sum(bits) % 2 != int(v == 0):
                    yield [("z", e, j, b) for e, j, b in zip(star, groups, bits)]


def incidence(clauses):
    assert all(len(c) == len(set(c)) == 3 for c in clauses)
    return Counter(i for c in clauses for i in c)


def duplicate(clauses, cap, exact=False):
    """Every literal has its own copy when exact is true."""
    batch = 1 if exact else cap-2
    deg = incidence(clauses)
    out, copies, seen, private = [], [], Counter(), []
    for clause in clauses:
        row = []
        for i in clause:
            row.append((i, seen[i] // batch))
            seen[i] += 1
        out.append(row)
    for i, count in deg.items():
        groups = ceil(count / batch)
        if groups == 1:
            continue
        for j in range(groups):
            u, v = (i, j), (i, (j+1) % groups)
            t, a, b, c, d = [(i, j, x) for x in "tabcd"]
            out.extend([[u,v,t], [t,a,b], [a,b,c], [b,c,d],
                        [b,c,d], [t,a,d], [t,a,d]])
            copies.append(u)
            private.append(c)
    if exact:
        assert len(copies) == len(private) == 3*len(clauses)
        for j in range(0, len(copies), 3):
            x, y, z = copies[j:j+3]
            a, b, c = private[j:j+3]
            out.extend([[x,y,a], [z,b,c]])
    counts = incidence(out)
    assert max(counts.values()) <= cap
    assert len(counts) <= len(deg) + 36*len(clauses)/(cap-2)
    if exact:
        assert set(counts.values()) == {4}
        assert (len(counts), len(out)) == (18*len(clauses), 24*len(clauses))
    return len(counts), len(out)


def local_labels(M, m):
    B = ceil(M/(m-1))
    cells = {}
    for addr in range(M):
        group, k = divmod(addr, m-1)
        p = [int(j > group) for j in range(B+1)]
        active = [int(j == group) for j in range(B)]
        for j in range(B):
            assert p[j] or not p[j+1] or active[j]
        for value in (0, 1):
            false = []
            for j in range(B):
                use = k+1 if active[j] else 0
                for b in (0, 1):
                    # A nonzero location identifies the actual source cell.
                    if use:
                        assert j*(m-1)+use-1 == addr
                    if use and b == value:
                        false.append((j,b))
            assert false == [(group, value)]
            cells[addr, value] = false
    total = 0
    for star in product(cells, repeat=3):
        for charge in (0, 1):
            bad = [t for t in product(*(cells[a] for a in star))
                   if sum(b for _, b in t) % 2 != charge]
            expected = [tuple((a//(m-1), b) for a, b in star)]
            assert bad == (expected if sum(b for _, b in star) % 2 != charge else [])
            total += 1
    return total


if __name__ == "__main__":
    for B in (2, 3, 4):
        raw = list(triples(B))
        counts = incidence(raw)
        assert len(counts) == 6*(4*B+1)
        assert len(raw) == 6*(2*B+2)+16*B**3
        assert min(counts.values()) >= 2
        for cap in (4, 5, 6, 9, 33, 100):
            duplicate(raw, cap)
        print("groups", B, "raw", (len(counts), len(raw)),
              "exact four", duplicate(raw, 4, exact=True))
    for M, m in ((4,2), (5,3), (7,5)):
        print("ranges", M, m, "local labels", local_labels(M, m))
