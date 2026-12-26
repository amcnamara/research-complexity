"""Positive core predicates and two orders of weight blocks. Python 3, stdlib."""
from itertools import combinations, product
from math import comb


def clique(n):
    mask = (1 << n) - 1
    return [mask ^ (1 << i) for i in range(n)]


def disjoint(*parts):
    rows = []
    for p in parts:
        shift = len(rows)
        rows.extend(x << shift for x in p)
    return rows


def join(f, rows):
    front = clique(f+len(rows))[:f]
    return front + [((1 << f)-1) | (x << f) for x in rows]


def prefix(n, m):
    assert 0 <= m <= comb(n, 2)
    rows = [0]*n
    for i in range(n):
        d = min(m, n-i-1)
        rows[i] |= ((1 << d)-1) << (i+1)
        for j in range(i+1, i+1+d):
            rows[j] |= 1 << i
        m -= d
        if not m:
            break
    return rows


def stats(rows, Q, J):
    deg = [x.bit_count() for x in rows]
    high = sum(1 << i for i, d in enumerate(deg) if d >= Q-1)
    inside = sum((x & high).bit_count() for x, d in zip(rows, deg) if d >= Q-1)
    deg.sort(reverse=True)
    X, Y = sum(deg[:Q+1]), sum(deg[Q+1:])
    return ((X+Y)//2-J, X, Y, inside >= Q*(Q-1),
            high.bit_count() >= Q, deg.count(len(rows)-1) >= Q-2)


def small():
    # All small labelled graphs. Directly check the high-vertex certificate
    # under its sum ceiling, and the comparator implication without a ceiling.
    checks = tags = 0
    b, f = 6, 2
    h = (b+1)//2
    Q, a = f+h, b+f
    J = comb(f, 2)+f*b
    edges = list(combinations(range(b), 2))
    witnesses = [sum(1 << edges.index(e) for e in combinations(S, 2))
                 for S in combinations(range(b), h)]
    for mask in range(1 << len(edges)):
        Z = [0]*b
        for j, (u, v) in enumerate(edges):
            if (mask >> j) & 1:
                Z[u] |= 1 << v
                Z[v] |= 1 << u
        z, X, Y, high_edges, C, T = stats(join(f, Z), Q, J)
        yes = any(mask & wit == wit for wit in witnesses)
        assert z == mask.bit_count() and X+Y == 2*(J+z)
        assert not yes or (C and high_edges)
        if X < f*(a-1)+(h+1)*(Q-1):
            assert high_edges == yes
        if T and not yes:
            assert not C and z == comb(b, 2)-comb(b-h+2, 2)
            tags += 1
        checks += 1
    assert tags == comb(b, h-2)
    return checks, tags


def large():
    # Test the joined core only, with a small artificial join. The decoder
    # probability and the sign-matrix size are separate asymptotic arguments.
    b, f, L, G, n = 4096, 13, 2, 4, 3
    h, c, e = (b+1)//2, b//6, b//8
    a, Q, J = b+f, h+f, comb(f, 2)+f*b
    base = comb(h, 2)+2*comb(c, 2)+comb(e, 2)//2
    centers = [base + 12*g*L for g in range(G)]
    offsets = [32*L*i for i in range(n)]
    cap = f*(a-1)+(h+1)*(Q-1)
    Xs = [cap-h+c+r for r in offsets]
    Ys = [[2*(J+z)-x for x in Xs] for z in centers]
    assert max(Xs)+20*L < cap
    assert min(c-r for r in offsets) > e

    def graph(g, i, shift, yes):
        part = clique(h)
        if not yes:
            part[0] ^= 2
            part[1] ^= 1
        r = offsets[i]
        rem = comb(e, 2)//2 + 12*g*L - r*r + shift + (not yes)
        return disjoint(part, clique(c+r), clique(c-r), prefix(e, rem),
                        [0]*(b-h-2*c-e))

    def samples():
        for g, i in product(range(G), range(n)):
            for delta, label in product(range(-6*L, 6*L+1), (False, True)):
                exact = (g, i) if delta == 0 and label else None
                yield graph(g, i, delta, label), label, exact
        yield [0]*b, False, None
        yield disjoint(clique(h), [0]*(b-h)), True, None
        yield join(h-2, [0]*(b-h+2)), False, None
        yield clique(b), True, None
        yield [((1 << h)-1) << h]*h + [(1 << h)-1]*h, False, None

    count = cells = partial = 0
    for Z, yes, exact in samples():
        z, X, Y, A, C, T = stats(join(f, Z), Q, J)
        count += 1
        if T and not yes:
            assert not C and z > centers[-1]+5*L
        if yes:
            assert C
        for g, p in enumerate(centers):
            hits = {i for i in range(n)
                    if Xs[i] <= X+10*L and Ys[g][i] <= Y+10*L and A}
            missed = {i for i in range(n) if X <= Xs[i] and Y <= Ys[g][i]}
            if p-4*L <= z < p+5*L:
                assert len(missed) <= 1
                assert not hits or yes
                if yes:
                    assert missed <= hits
            assigned = missed if yes and p-3*L <= z < p+2*L else set()
            if exact and exact[0] == g:
                assert z == p and not T and assigned == hits == {exact[1]}
            for t, mask in product(range(L), range(1 << n)):
                S = {i for i in range(n) if (mask >> i) & 1}
                neutral = z < p-4*L+t
                F = neutral or (z < p+4*L+t and bool(S & hits))
                R = C and not neutral and (
                    z <= p-2*L-t or z >= p+2*L or not (S & missed))
                bit = bool(S & assigned) if assigned else neutral
                if yes:
                    assert F >= bit and R >= (not bit)
                elif T:
                    assert not F and not R
                else:
                    assert F <= neutral and R <= (not neutral)
                if exact:
                    assert F == bit and R == (not bit)
                cells += 1
                partial += p-4*L <= z < p-3*L or p+4*L <= z < p+5*L
    return count, cells, partial


def wires():
    # Compute from enabled terms in every block, including stale ones.
    # hit and safe represent the (possibly extended) positive subcircuits.
    total = 0
    for L in range(1, 7):
        G, J, u, v = 4, 35, 1000, 1500
        centers = [100 + 12*L*g for g in range(G)]
        for z, g, t, cut in product(range(400), range(G), range(L), range(L+1)):
            w, r = u+g*L+t, v+(G-g)*L-1-t
            o, other = w-J-z, r-J-z
            F = R = False
            for j, p in enumerate(centers):
                lo = u+j*L
                end = v+(G-j)*L-1
                F |= w >= lo and (o >= lo-J-p+4*L+1 or
                                  (o >= lo-J-p-4*L+1 and w >= lo+cut))
                R |= (r >= end-L+1 and z+r >= p-4*L+end and
                      (other >= end-J-p+2*L or z >= p+2*L or r > end-cut))
            p = centers[g]
            assert F == (z < p-4*L+t or (z < p+4*L+t and t >= cut))
            assert R == (z >= p-4*L+t and
                         (z <= p-2*L-t or z >= p+2*L or t < cut))
            total += 1
    return total


if __name__ == "__main__":
    print("small labelled graphs and comparator no graphs", *small())
    print("large sources, local comparisons, boundary comparisons", *large())
    print("paired weights with all block gates", wires())
