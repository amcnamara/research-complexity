"""Exhaust the rank readout, occupied rows and small native controls."""
from itertools import combinations, product
from math import comb


def read(m, r, label, fault=None):
    """Evaluate the gates, including all padded paths and both children."""
    p = (m-1).bit_length()
    flags = [True]
    transcript = 0
    for bit in reversed(range(p)):
        right = [f and r >= (2*i+1) << bit for i, f in enumerate(flags)]
        incoming = any(right)
        transcript = 2*transcript + incoming
        neg = not incoming
        if fault and fault[0] == bit:
            neg = incoming if fault[1] == 'wire' else bool(fault[1])
        flags = [v for f, g in zip(flags, right) for v in (f and neg, g)]
    odd = [2*r + label >= 2*i+1 for i in range(len(flags))]
    return transcript, any(f and h for f, h in zip(flags, odd))


def readout():
    rows = bad = 0
    for m in range(1, 131):
        tests = list(product(range(m), range(2)))
        assert [read(m, r, y) for r, y in tests] == tests
        rows += len(tests)
        for b in range((m-1).bit_length()):
            # Every occupied 01 pair occurs on every intended face.
            assert not read(m, 0, 1, (b, 0))[1]
            assert not read(m, 0, 1, (b, 'wire'))[1]
            assert read(m, 1 << b, 0, (b, 1))[1]
            bad += 3
    return rows, bad


def drops(values):
    return sum(a > b for a, b in zip(values, values[1:]))


def graph(v):
    n, b = comb(v, 2), (v+1)//2
    edges = {pair: 1 << j for j, pair in enumerate(combinations(range(v), 2))}
    witnesses = [sum(edges[e] for e in combinations(c, 2))
                 for c in combinations(range(v), b)]
    levels = [set() for _ in range(n+1)]
    for g in range(1 << n):
        levels[g.bit_count()].add(int(any(g & h == h for h in witnesses)))
    lo = min(i for i, bits in enumerate(levels) if 1 in bits)
    hi = max(i for i, bits in enumerate(levels) if 0 in bits)
    assert all(levels[i] == {0, 1} for i in range(lo, hi+1))
    full = joints = shorter = 0
    for d in range(1, hi-lo+2):
        for k in range(1, d+1):
            m = (d+k-1)//k
            P = n+7
            want = list(product(range(m), range(2)))
            joined = [0]
            for a in range(lo, hi-d+2):
                pins = P-a
                got = sorted({read(m, (t+pins-P)//k, y)
                              for t in range(a, a+d) for y in levels[t]})
                assert got == want
                full += 1
                if (a-lo) % d == 0:
                    joined.extend(y for _, y in got)
            joined.append(1)
            assert 1+drops(joined) == ((hi-lo+1)//d)*m
            joints += 1
            # All strictly increasing placements depending only on weight.
            for x in range(1, d+1):
                for positions in combinations(range(d), x):
                    keys = sorted({(t//k, y) for t in positions for y in (0, 1)})
                    assert (1+drops([y for _, y in keys]))*k >= x
                    shorter += x < d
    return 1 << n, full, joints, shorter


def chain():
    checked = 0
    for d in range(1, 13):
        for slack in range(6):
            for t in combinations(range(d+slack), d):
                assert all(j <= y <= j+slack for j, y in enumerate(t))
                checked += 1
    return checked


if __name__ == '__main__':
    print('rows, detected NOT faults', *readout())
    print('graphs, full blocks, tilings, shorter placements',
          *map(sum, zip(*(graph(v) for v in (5, 6, 7)))))
    print('chains', chain())
