"""Exact small controls of the optional coordinates and the interval cost."""
from itertools import combinations, product
from collections import Counter


def subsets(x):
    j = x
    while True:
        yield j
        if not j:
            return
        j = (j-1) & x


def products():
    # Three old bits with U=<111>, switches e0,e1. Each new bit
    # tags an arbitrary old shift. Compare all subgraphs and cosets.
    out = Counter()
    for slopes in product(range(8), repeat=3):
        def add(c):
            val = c << 3
            for i, slope in enumerate(slopes):
                if (c >> i) & 1:
                    val ^= slope
            return val
        for active in range(8):
            extended = {u ^ add(c) for c in subsets(active) for u in (0,7)}
            assert len(extended) == 2 << active.bit_count()
            dual = [w for w in range(1,64) if w >> 3 & ~active == 0
                    and all((w & u).bit_count() % 2 == 0 for u in extended)]
            assert all((w & 7).bit_count() >= 2 for w in dual)
            out["spaces"] += 1
            for s in range(4):
                for y in extended:
                    pos = y ^ s
                    assert [z for z in range(4) if pos ^ z in extended] == [s]
                    out["projections"] += 1
                for deleted in subsets(s):
                    if deleted == s:
                        continue
                    # No permitted value for a moved parameter after
                    # deleting a nonempty group of switches.
                    assert not any(s ^ z in extended for z in subsets(deleted))
                    out["erasures"] += 1
    return out


def shifts():
    out = Counter()
    for n in range(2,10):
        for p in product(range(3), repeat=n):
            if tuple(sorted(p)) != p:
                continue
            changes = sum(a < b for a,b in zip(p, p[1:]))
            for d in range(1,n):
                hits = sum(p[j] < p[j+d] for j in range(n-d))
                assert hits <= d*changes
                out["windows"] += 1
                for j in range(n-d):
                    for deleted in range(p[j+d]+1):
                        if deleted < p[j+d]:
                            assert deleted < p[j] or p[j] < p[j+d]
                            out["end changes"] += 1
    return out


def cube():
    # All monotone Boolean functions on a four-bit cube. The low bit
    # is the switch. Test consecutive blocks of optional coordinates.
    out = Counter()
    for code in range(1 << 16):
        f = [(code >> i) & 1 for i in range(16)]
        if not all(f[i] <= f[i | (1 << j)] for i in range(16) for j in range(4)):
            continue
        out["functions"] += 1
        for start, end in combinations(range(4), 2):
            a = (1 << start)-1
            b = (1 << end)-1
            strict = f[2*a+1] > f[2*b]
            if strict:
                # The two choices may be DIFFERENT and incomparable.
                for u, v in product(subsets(b-a), repeat=2):
                    assert f[2*(a+u)+1] > f[2*(a+v)]
                    out["cross pairs"] += 1
            out["cubes"] += 1
    return out


def menu():
    # For any interior fallback, combine a moving upper comparison
    # and a fixed lower comparison. Use triples to allow many ranks.
    out = Counter()
    triples = [p for p in product(range(4),repeat=3)
               if p[0] <= p[1] <= p[2]]
    pairs = [(p,z) for p,z in product(triples,repeat=2)
             if all(x >= y for x,y in zip(p,z))]
    for (p,z),(u,v) in product(pairs, repeat=2):
        for j in range(3):
            mt, ms = p[2] > z[2], p[j] > z[j]
            ft, fs = u[2] > v[2], u[j] > v[j]
            assert mt <= (p[0] < p[2]) + ms
            assert fs <= (v[0] < v[2]) + ft
            assert mt-ft <= ms-fs+(p[0] < p[2])+(v[0] < v[2])
            out["fallbacks"] += 1
    return out


if __name__ == "__main__":
    print(dict(products() + shifts() + cube() + menu()))
