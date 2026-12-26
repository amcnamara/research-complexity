"""Finite checks for the selector packing on scattered, partially correct layers."""
from itertools import combinations, product
from math import comb


def support():
    # Place a pivotal edge inside a k-clique and a compensating edge crossing
    # to one of the spare vertices. The two edges can share an endpoint.
    tests = 0
    for v in (12, 13, 17):
        k = (v + 1) // 2
        edges = list(combinations(range(v), 2))
        n = len(edges)
        b = n // 64
        for e, f in product(edges, repeat=2):
            if e == f:
                continue
            outside = next(x for x in f if x not in e)
            inside = next(x for x in f if x != outside)
            core = set(e) | {inside}
            core.update(sorted(set(range(v)) - core - {outside})[:k-len(core)])
            missing = set(sorted(core - {inside})[:2])
            assert len(core) == k and len(missing) == 2 and outside not in core
            spare = [(i, j) for i, j in edges if (i in core) != (j in core)
                     and i not in missing and j not in missing]
            assert f in spare and e not in spare and set(e) <= core
            # These small cases use all weights where both margins fit.
            base = comb(k, 2) - 1
            for w in range(base + b + 1, base + len(spare) - b + 1):
                assert 0 <= w - base - b - 1 <= len(spare) - 1 - 2*b
                tests += 1
    return tests


def masks(v, fault):
    # Tiny instance with two selectors, two panels, two rows, two partners.
    # Enumerate k-subsets independently of the claimed occupancy argument.
    k = (v + 1) // 2
    leaves = list(product(range(2), repeat=3))
    fillers = list(range(10, 10+k-3))
    assert len(fillers) >= 2
    def edge(x, y):
        if y > fillers[-1]:
            if x > fillers[-1] or (fault != 'spare' and x in fillers[:2]):
                return -1
            return 0  # every permitted spare edge high
        if y >= 10:
            return 0
        if y < 2:
            return 0 if fault == 'selectors' else -1
        if x < 2:
            return 1 << (8*x + y-2)
        g, i, j = leaves[x-2]
        h, l, m = leaves[y-2]
        return 0 if (g == h or fault == 'panels') and i != l and j != m else -1
    adj = {(x, y): edge(x, y) for x, y in combinations(range(v), 2)}
    found = set()
    for clique in combinations(range(v), k):
        term = 0
        for e in combinations(clique, 2):
            term |= adj[e]
            if term < 0:
                break
        else:
            found.add(term)
    return found


def mixed():
    # Diagonal or anti-diagonal within one four-bit copy.
    expected = {term << shift for shift in (0, 4, 8, 12) for term in (9, 6)}
    tests = 0
    for v in (16, 17):
        terms = masks(v, None)
        assert terms == expected
        for x in range(2**16):
            blocks = [(x >> j) & 15 for j in (0, 4, 8, 12)]
            yes = any((b & 9) == 9 or (b & 6) == 6 for b in blocks)
            assert yes == any(t & x == t for t in terms)
            tests += 1
        for fault in ('selectors', 'panels', 'spare'):
            ts = masks(v, fault)
            assert any(all(t & z != z for z in expected) for t in ts)
    return tests


def counts():
    checks = usable = 0
    for v in list(range(384, 4097)) + [2**i+j for i in range(13, 48)
                                      for j in (-1, 0, 1)]:
        k, m = (v+1)//2, comb(v, 2)
        cap = v // 64
        for n in (m, 8*v*v, 8*(v+1)**2 - 1):
            b = n // 64
            if m == n:
                assert 3*(comb(k+cap, 2)+b) <= n
                assert 3*(comb(k-cap, 2)+(v-k-cap)*(k-2)-b) >= 2*n
            else:
                assert 3*(2*m+b) <= n and 3*(n-3*m-b) >= 2*n
            dmax = 2*n//3 - (n+2)//3 + 1
            for d in (1, v, dmax):
                for q in range(n.bit_length()+1):
                    for copies in (1 << q, 6*((1 << q)-1)+1):
                        h = min(v//384, (d-1)//(3*copies), v*v//(196608*copies))
                        checks += 1
                        if not h:
                            continue
                        a, t = v//128, v//(384*h)
                        assert a*t >= copies and 3*h*copies+1 <= d
                        assert h+1 <= a+3*h*t <= cap
                        assert a+3*h*t+k-h-1 <= v
                        usable += 1
    return checks, usable


if __name__ == '__main__':
    print('edge exchanges', support())
    print('flag assignments', mixed(), 'faults', 6)
    print('capacity cases and positive orders', counts())
