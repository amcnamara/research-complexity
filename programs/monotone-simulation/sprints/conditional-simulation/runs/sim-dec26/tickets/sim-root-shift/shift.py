"""Finite local supplier, strict rebinding, witness debit and block mixing."""
from itertools import product


def child(x, u, s, cut):
    # The final block coordinate is enabled at high unary inputs.
    return x & ((1 << (s+1+(u >= cut)))-1)


def local():
    rows = edges = 0
    for m in range(4, 11):
        for r in range(2, m):
            s = r-1
            for cut in range(1, m+1):
                for x in range(1 << m):
                    h = x & 1
                    low = m-x.bit_count()
                    for u in {low, low+r}:
                        z = child(x, u, s, cut)
                        t = z.bit_count()+m-1
                        answer = (t > m+s or (t >= m and z & 1))
                        assert answer == h
                        assert z & ~x == 0
                        rows += 1
                    z0 = child(x, cut-1, s, cut)
                    z1 = child(x, cut, s, cut)
                    assert z0 & ~z1 == 0
                    edges += z0 != z1
    print("local endpoints and genuine unary changes", rows, edges)


def controls():
    pairs = nodes = 0
    for r in range(3, 12):
        s = r-1
        d = r+1
        m = 12*r*d
        block = (1 << (s+2))-1
        for p in range(4*r*d, m-r-2):
            high = m-p
            low = high-1
            fillers = ((1 << (p-1))-1) << (s+2)
            x = 1 | (1 << (s+1)) | fillers
            y = (block-1) | fillers | (1 << (s+2+p-1))
            assert x.bit_count() == p+1 and y.bit_count() == p+r and y < 1 << m
            old = [child(t, high, s, high) for t in (x, y)]
            new = [child(t, low, s, high) for t in (x, y)]
            aligned = [new[0], old[1]]
            assert [t.bit_count() for t in old] == [2, s+1]
            assert [t.bit_count() for t in new] == [1, s]
            assert m-1-high == p-1
            lost = x & ~new[0] & y & ~aligned[1]
            assert lost == fillers and lost.bit_count() == p-1
            for level in range(d+1):
                for before, after in zip(old, new):
                    assert after & ~before == 0
                    assert m+1 <= after.bit_count()+m <= before.bit_count()+m <= m+r
                    nodes += 1
                assert new[0] == 1 and not new[1] & 1
                assert new[1].bit_count()-1 <= s
                old = [child(z, m, s, high) for z in old]
                new = [child(z, m, s, high) for z in new]
            pairs += 1
    print("strict rebindings and replay comparisons", pairs, nodes)


def debit():
    # A fixed witness W survives in Z. Realize the low set inside x.
    checks = paid = 0
    for m in range(1, 10):
        for item in product(range(4), repeat=m):
            x, z, w = [set(i for i, j in enumerate(item) if j >= h) for h in (1, 2, 3)]
            if not w:
                continue
            for t in range(len(x)+1):
                parent = m-t
                extra = 0
                if t > len(w):
                    extra = min(t-len(w), len(x-z))
                    low = w | set(sorted(x-z)[:extra])
                    low.update(sorted(x-low)[:t-len(low)])
                    assert len(low) == t and len(low-z) == extra
                    threshold = parent+extra
                else:
                    threshold = m-len(w)
                # Minimal possible next address. Larger values only help.
                if threshold < m-len(w):
                    assert len(z)+threshold+1 >= len(x)+parent+1
                    paid += 1
                else:
                    assert threshold+1+len(w) >= m+1
                checks += 1
    print("witness steps and progress branch", checks, paid)


def mix():
    # Increments of three views in each block. Compare against every choice.
    tests = 0
    for rows in product(list(product(range(3), repeat=3)), repeat=3):
        best = sum(min(row) for row in rows)
        got = min(sum(row[i] for row, i in zip(rows, which))
                  for which in product(range(3), repeat=3))
        assert best == got
        tests += 1
    print("mixed block tables", tests)


if __name__ == "__main__":
    local()
    controls()
    debit()
    mix()
