"""Exact checks for core.md. Run with Python and assertions enabled."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from random import Random


def actual(m=3):
    r = m+2
    k = 3*r
    n = comb(r, 2)
    endpoints = list(range(2*m))
    markers = (2*m, 2*m+1)
    fillers = list(range(2*m+2,k))
    priority = tuple(fillers[:2])
    edges = list(combinations(range(k),2))
    mates = [(2*i,2*i+1) for i in range(m)]
    patterns = [(a,) for a in markers] + [markers]
    patterns += list(product(markers,endpoints))
    for pair in mates:
        patterns.append(pair)
        patterns += [pair+(a,) for a in markers+tuple(endpoints) if a not in pair]
    center = {e: 0 for e in edges}
    for pattern in patterns:
        for tail in combinations(fillers, r-len(pattern)):
            for edge in combinations(sorted(pattern+tail),2):
                center[edge] += 1
    assert min(center.values()) > 0
    marker_atom = set(combinations(markers[:1]+tuple(fillers[:r-1]),2))
    single = [set(combinations((2*i,)+tuple(fillers[2:r+1]),2)) for i in range(m)]
    pair = {(i,j):set(combinations((2*i,2*j)+tuple(fillers[2:r]),2))
            for i,j in combinations(range(m),2)}
    assert all(len(a) == n and priority not in a for a in single+list(pair.values()))
    assert priority in marker_atom
    cuts = [set(markers) | {2*i+int(v) for i,v in enumerate(bits)}
            for bits in product((0,1), repeat=m)]

    def readings(Y):
        return [sum(z*(2-r*len(S.intersection(e))+2*n*(set(e) <= S))
                    for e,z in Y.items()) for S in cuts]

    def section(c, lin, quad):
        # c is the constant in units of 1/n. The reduced center is
        # sufficient for these finite readings, not the asymptotic proof.
        Y = {e:(center[e]<<48) + int(e in marker_atom) + (e==priority)*c
             + sum(lin[i] for i,A in enumerate(single) if e in A)
             + sum(quad.get(ij,0) for ij,A in pair.items() if e in A) for e in edges}
        assert min(Y.values()) > 0
        return Y

    assert not any(readings(center))
    checks = 0
    for S in cuts:
        lin = [4-8*(2*i+1 in S) for i in range(m)]
        c = 4*n*sum(2*i+1 in S for i in range(m))
        vals = [section(c+j,lin,{}) for j in (-1,0,1)]
        assert [v[priority] % 4 for v in vals] == [0,1,2]
        for a in vals[1:]:
            assert sum((a[e]^vals[0][e]).bit_count() for e in edges) == 1
        for j,Y in zip((-1,0,1),vals):
            truth = [8*n*len(S-T)+2*j for T in cuts]
            assert readings(Y) == truth
            checks += len(cuts)
    for i,j in pair:
        vals = readings(section(0,[0]*m,{(i,j):1}))
        assert vals == [2*n*int(2*i+1 in S and 2*j+1 in S) for S in cuts]
        checks += len(vals)
    print("Actual transversal readings, neighbor flips", checks, 2*len(cuts))


def falling(x, a):
    return prod((x-j)/F(j+1) for j in range(a))


def simplex(m=4, h=3):
    # Include slack in the final coordinate.
    B = 2**40
    C = comb(m+2,2)
    grid = [tuple(I.count(i) for i in range(m+2))
            for I in combinations_with_replacement(range(m+2),h)]
    def weights(z):
        zz = tuple(z)+(h-sum(z),)
        return [prod(falling(t,a) for t,a in zip(zz,J)) for J in grid]
    for J in grid:
        v = weights(J[:-1])
        assert v.count(0) == len(v)-1 and v[grid.index(J)] == 1
    checks = 0
    for rho in [F(0),F(-1,C),F(1,C)]:
        z = [F(4*m+rho,B)-1]+[F(-4,B)]*m
        w = weights(z)
        for beta in grid:
            def mon(v):
                return prod(x**a for x,a in zip(v,beta[:-1]))
            assert sum(c*mon(J) for c,J in zip(w,grid)) == mon(z)
            checks += 1
    print("Simplex nodes, exact extrapolated monomials", len(grid), checks)


def counted_prefix(m=7):
    rng = Random(7)
    rows = list(range(2**m))
    count = 0
    for _ in range(12):
        rng.shuffle(rows)
        f = {x:rng.randrange(2**m) for x in rows}
        order = sorted(rows,key=lambda x:-f[x])
        for cutoff in (1,2,5):
            width = 2**(m//2)
            for start in range(0,len(rows),width):
                block = order[start:start+width]
                tail = order[:start+width]
                good = [s for s in rows if sum((s&a).bit_count()==1 for a in tail)<cutoff]
                total = sum(not (s&a) for s,a in product(good,block))
                assert total <= 4*cutoff*2**m
                if cutoff==1:
                    assert total <= 2**m
            for s in rows:
                bad = [a for a in order if
                       sum((s&x).bit_count()==1 and f[x]>=f[a] for x in order)<cutoff]
                assert bad == order[:len(bad)]
                count += 1
    print("Threshold prefixes with arbitrary ties", count)


def g(j):
    return (j-1)*(j-2)//2


def common(m=5):
    count = 0
    for s,a in product(range(2**m), repeat=2):
        for i in range(m):
            if a>>i&1:
                continue
            for sign in (0,1):
                hit = (s&a).bit_count()
                extra = sign ^ (s>>i&1)
                if hit == 1:
                    assert not g(hit+extra)
                if hit == 0 and not extra:
                    assert g(hit+extra)==1
                count += 1
    # Constants used in the union bound, at and above the asymptotic scale.
    for m in (4096,8192,16384,131072):
        h = m//4096
        L = 2**(m//100+1)
        D = sum(comb(m,j) for j in range(2*h+1))
        patterns = comb(2*m+1+h,h)
        upper = 12*L**2 * (2**((3*m+1)//2)) * patterns * 2*D * 2**h * (m+1)
        assert upper*(2**(m//32)) < 3**m
    print("Shared-core values and union budgets", count, 4)


if __name__ == "__main__":
    actual()
    simplex()
    counted_prefix()
    common()
