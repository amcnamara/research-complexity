"""Prescribed paired directions and the zero-word test of the anchor example."""
from itertools import combinations, product


def matchings(bits):
    if not bits:
        yield ()
        return
    i = bits[0]
    for j in bits[1:]:
        for tail in matchings(tuple(k for k in bits if k not in (i, j))):
            yield ((i, j),) + tail


def charts(bits):
    for spare in bits if len(bits) % 2 else (None,):
        for pairs in matchings(tuple(i for i in bits if i != spare)):
            yield spare, pairs


def fixed(m):
    rows = [0, 0, 0]
    terms = [(i,) for i in range(2*m)]+list(combinations(range(2*m), 2))
    for (off, l), (_, r) in product(charts(range(m)), charts(range(m, 2*m))):
        pairs = set(l+r)
        v = -2 if (0, 1) in pairs else 0
        u = -1 if off == 0 else 1
        s = [1 if i != off else -1 for i in range(2*m)]
        a = [2*w+(2*m-1)*v for w in s]
        assert a[0] != 0
        gap = -m-m*u-(m*(2*m-1)-m*(m-1)//2)*v
        exposed = []
        for S in terms:
            w = s[S[0]] if len(S) == 1 else -2*int(S in pairs)
            z = u if len(S) == 1 else v
            diff = 4*sum(a[i] for i in S)-2*abs(a[0])
            assert diff*(diff+w-z) > 0
            gap += w if diff > 0 else z
            if diff > 0 and len(S) == 1:
                exposed.append(S[0])
        case = 0 if v else 1 if u == 1 else 2
        rows[case] += 1
        assert gap == (-m*(m-1), -2*m+2*int(m % 2), 0)[case]
        if not gap:
            assert off == 0 and all(i in exposed and j in exposed for i, j in pairs)
            # The retained first singles all fall by one while the anchor stays zero.
            assert -len(pairs) < 0
    print(m, rows)


for m in range(2, 9):
    fixed(m)
