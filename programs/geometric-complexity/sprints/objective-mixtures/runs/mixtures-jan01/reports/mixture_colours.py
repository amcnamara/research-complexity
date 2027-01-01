"""Integer fixtures for the bounded overlap argument at small fixed sizes."""
from collections import Counter
from itertools import product
from math import comb
from random import Random


def g(j):
    return (j-1)*(j-2)//2


def two(j):
    return j*(j-1)//2


def check_layer(m, p, q, rng, stats):
    rows = [a for a in range(1 << m) if a.bit_count() == p]
    cols = [b for b in range(1 << m) if b.bit_count() == q]
    cap = 2*m+2
    size = sum(comb(q,j)*comb(m-q,p-j) for j in range(min(2,p)+1))
    assert size <= (1+m**2+m**4)*comb(m-q,p)
    assert comb(m-q,p) <= comb(m-p,p)
    colours = [[rng.randrange(8*size) for _ in rows] for _ in range(2*cap)]
    for b in cols:
        hits = [(a & b).bit_count() for a in rows]
        near = [r for r,j in enumerate(hits) if j <= 2]
        assert len(near) == size
        counts = [Counter(c[r] for r in near) for c in colours]
        chosen = [set() for _ in colours]
        for r,j in enumerate(hits):
            bad = [t for t,c in enumerate(colours) if counts[t][c[r]] > int(j<=2)]
            stats['collisions'] += len(bad)
            assert len(bad) < cap
            if j == 0:
                allowed = [t for t in range(2*cap) if t not in bad]
                for t in allowed[:cap]:
                    chosen[t].add(colours[t][r])
        for r,j in enumerate(hits):
            # A row has one nonzero colour per round.
            u = sum(c[r] in chosen[t] for t,c in enumerate(colours))
            if j == 0:
                assert u == cap
            elif j <= 2:
                assert u == 0
            else:
                assert u < cap
                stats['nonzero spill'] += u > 0
            stats['layer entries'] += 1
            for s in range(8):
                a, b1, d = cap*g(j)-u, cap*(j-1)+u, cap-u
                assert min(a,b1,d) >= 0
                assert cap*g(j+s) == u*g(s)+a+b1*s+d*two(s)
                stats['suffix expansions'] += 1


def bounds():
    # Enumerate possible hit depths and bounded spill values independently.
    n = 0
    for j,s in product(range(17),repeat=2):
        for u in ([16] if j == 0 else [0] if j in (1,2) else range(17)):
            v = (16*g(j)-u,16*(j-1)+u,16-u)
            assert min(v) >= 0
            assert 16*g(j+s) == u*g(s)+v[0]+v[1]*s+v[2]*two(s)
            n += 1
    # Without the cap, even j=3,s=0 can already cost too much.
    assert g(3)-2 < 0
    # Near rows must include the two-hit layer. A group with a unique
    # disjoint row can leak onto the other row if it is unprotected.
    B = {0,1}
    C = [{2,3},{0,1}]
    assert [len(A & B) for A in C] == [0,2]
    assert sum(not A & B for A in C) == 1
    assert sum(len(A & B)<=2 for A in C) == 2
    f = [1,1]
    for m in range(2,257):
        f.append(f[-1]+f[-2])
        assert sum(comb(m-j,j) for j in range(m//2+1)) == f[m]
        assert 4**m * 2**(4*m+4) < 8**(2*m+2)
    print("coefficient expansions", n, "binomial and union checks", len(f)-2)


if __name__ == "__main__":
    rng = Random(3812)
    stats = Counter()
    for m in range(1,10):
        for p in range(m//2+1):
            for q in range(p,m-p+1):
                check_layer(m,p,q,rng,stats)
    assert stats['nonzero spill'] > 0
    print(dict(stats))
    bounds()
