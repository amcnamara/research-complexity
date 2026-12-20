"""Exact finite controls for simultaneous readout length. Standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random


def fwht(values):
    """Unnormalized Walsh transform."""
    vals = list(values)
    step = 1
    while step < len(vals):
        for start in range(0, len(vals), 2*step):
            for i in range(start, start+step):
                a, b = vals[i], vals[i+step]
                vals[i], vals[i+step] = a+b, a-b
        step *= 2
    return vals


def block():
    base = {0:62, 60:125, 51:8, 15:125}
    result = []
    for b in (0,1):
        row = [0]*64
        for x, w in base.items():
            x ^= 63*b
            assert x.bit_count() % 4 == 2*b
            for e in range(16):
                row[x^e] += w * prod(u[e >> j & 1] for j,u in
                                     enumerate([(5,4),(5,4),(2,1),(2,1)]))
        assert sum(row) == 233280
        result.append(row)
    return result


def signed(r):
    # Explicitly sum the conditional laws over label strings.
    q = block()
    K = 1 << (6*r)
    den = 2**(r-1)*233280**r
    diff = [0]*K
    for labels in product((0,1),repeat=r):
        for x in range(K):
            diff[x] += (-1)**sum(labels)*prod(q[b][(x >> (6*i)) & 63]
                                              for i,b in enumerate(labels))
    assert sum(diff) == 0 and sum(map(abs,diff)) <= 2*den
    co = [fwht([v if x.bit_count()%4 == s else 0 for x,v in enumerate(diff)])
          for s in range(4)]
    assert any(any(row) for row in co)
    for j, a in enumerate(zip(*co)):
        assert sum(map(abs,a)) <= 2*den
        if any(a):
            assert all((j >> (6*i)) & 63 for i in range(r))
    return diff, co


def report(x, n, b):
    # Nonlinear bits with position and count dependence.
    t = x.bit_count()
    z = (x*13 + (x ^ (x >> 3))**2 + (x >> (t % n))) % 257
    return t, z % (1 << b)


def reduction(n, r, b, seed, data):
    diff, co = data
    K = len(diff)
    N = n-6*r
    sizes = [sum(comb(N,j) for j in range(s,N+1,4)) for s in range(4)]
    h = sizes.index(max(sizes))
    assert 4*sizes[h] >= 2**N
    order = list(range(n))
    Random(seed).shuffle(order)
    layout = [0]
    for i in order:
        layout += [v+(1<<i) for v in layout]
    # Cell tables on the cube and directly conditioned signed masses.
    cells = defaultdict(lambda: [0]*K)
    direct = defaultdict(int)
    for y, x in enumerate(layout):
        c = report(x,n,b)
        z = y & (K-1)
        cells[c][z] += 1
        if (y//K).bit_count()%4 == h:
            direct[c] += diff[z]
    wrong = 0
    full = fwht(diff)
    for c, counts in cells.items():
        coeffs = fwht(counts)
        s = (c[0]-h)%4
        assert sum(u*v for u,v in zip(co[s],coeffs)) == K*direct[c]
        # Adverse check: suppressing the output-dependent restriction.
        wrong += sum(u*v for u,v in zip(full,coeffs)) != K*direct[c]
    assert sum(direct.values()) == 0
    if not b:
        assert not any(direct.values())
    return len(cells), wrong, int(any(direct.values()))


def weighted(n,b):
    # A direct test of the stated weighted cell inequality for all masks.
    keys = [report(x,n,b) for x in range(1<<n)]
    u = [0]*(1<<n)
    for k in set(keys):
        row = fwht([int(x==k) for x in keys])
        u = [s+abs(v) for s,v in zip(u,row)]
    B = b + n.bit_length()
    assert u[0] == 1<<n
    for a in (1,2,3,4,8):
        total = sum(v*v*a**(n-j.bit_count()) for j,v in enumerate(u))
        # delta = 1/a. Raise both sides to a to avoid rounding.
        assert total**a <= (a**n * 4**n)**a * 4**B
    return len(keys)*5


def levels():
    checks = 0
    for r in range(1,25):
        for B in (1,7,10,64,100,2048):
            W = B+r
            for n in (12*W, 12*W+1, 1000003):
                for j in range(r,6*r+1):
                    assert comb(n,j) * r**j * W**r >= n**r * W**j
                    checks += 1
    return checks


def cover():
    n,b,k = 14,6,3
    rng = Random(813)
    allk = set(combinations(range(n),k))
    count = len(allk)
    p = F(comb(b,k),count)
    assert p >= F(b,3*n)**k
    L = 0
    while count*(1-p)**L >= 1:
        L += 1
    for _ in range(L):
        block = sorted(rng.sample(range(n),b))
        allk.difference_update(combinations(block,k))
    # An existence bound does not promise that this draw succeeds.
    missed = len(allk)
    allk = set(combinations(range(n),k))
    blocks = [set(combinations(row,k)) for row in combinations(range(n),b)]
    used = 0
    while allk:
        best = max(blocks,key=lambda row: len(row & allk))
        assert len(best & allk) >= p*len(allk)
        allk -= best
        used += 1
    assert used <= L
    return count, L, missed, used


if __name__ == "__main__":
    data = {r:signed(r) for r in (1,2)}
    cases = [reduction(n,r,b,seed,data[r]) for n,r in ((7,1),(10,1),(14,1),(16,2))
             for b in (0,1,3) for seed in (492,516)]
    totals = tuple(map(sum,zip(*cases)))
    assert totals[1] and totals[2]
    print("cases, cells, failed unrestricted replacements, nonzero TV",len(cases),*totals)
    print("weighted masks",sum(weighted(n,b) for n in (6,9,12) for b in (0,1,2,4)))
    print("level checks",levels())
    print("triples, bound, random misses, greedy settings",cover())
