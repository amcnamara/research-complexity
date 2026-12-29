"""Tests for bounds.md: supports, diagonal mixtures and the endpoint-only variant."""
from itertools import combinations, product
from random import Random
from control import fixture, gate


def mixed():
    n = 0
    for addr,side,column in product(product(range(2),repeat=2), range(2), range(2)):
        (S,P),body,checks = fixture(addr,[(0,1)],side,column)
        S[2] = gate(1,2,(1,1,0,1))
        P[2] = gate(1,2,(0,0,0,1))

        def at(rows,x):
            return sum(tab[2*(x>>i & 1)+(x>>j & 1)] << z
                       for z,(i,j,tab) in enumerate(rows))

        assert at(P,0) == 0 and at(S,0) == 4 and at(P,4) == 0
        got = {(x,at(S,x)) for x in range(256) if at(P,at(S,x)) == x}
        want = {(0,4)}
        for vals in product((0,1),repeat=2):
            y = tuple(vals[i] for i in addr)
            if y[0] != y[1]:
                low = 2+(vals[0]<<4)+(vals[1]<<5)+(1<<checks[0])
                low += sum(v<<j for v,j in zip(y,body))
                want.update(((low,low+1),(low+5,low+4)))
        assert got == want
        assert sum((y&1)-(x&1) for x,y in got) == 0
        n += 1
    print("mixed endpoint-only diagrams",n)


def supports(r,b,number,rng):
    k = r.bit_length()-1
    # Each cell maps to a list of (record, complement) occurrences.
    # Missing cells are outside this particular one-sided family.
    layout = {}
    for i,j in product(range(r),range(k)):
        if rng.randrange(5):
            indices = rng.sample(range(number),rng.randint(1,b))
            layout[i,j] = [(v,rng.randrange(2)) for v in indices]
            if b > 1 and not rng.randrange(4):
                layout[i,j].append((indices[-1],rng.randrange(2)))
    support = {a:{v for v,_ in loc} for a,loc in layout.items()}
    load = [sum(v in s for s in support.values()) for v in range(number)]
    digit = [sum(a[1] == j for a in layout) for j in range(k)]
    C = max(load)
    S = len(layout)
    edges = [(a,c) for a,c in combinations(layout,2) if a[1] == c[1]
             and not support[a] & support[c]]
    assert S*S <= k*sum(z*z for z in digit)
    assert sum(z*z for z in digit) <= sum(z*z for z in load) + 2*len(edges)
    assert sum(z*z for z in load) <= b*C*S

    # Xor shifts run through each possible unordered address pair once.
    best,total = [],0
    for delta in range(1,r):
        paired = [(a,c) for a,c in edges if a[0]^c[0] == delta]
        if b == 1 and len(paired) > len(best):
            best = paired
        for colors in product(range(2),repeat=number):
            good = [(a,c) for a,c in paired
                    if all(colors[v] != colors[w] for v,w in
                           product(support[a],support[c]))]
            total += len(good)
            if len(good) > len(best):
                best = good
    exact = sum(1 << (number+1-len(support[a])-len(support[c])) for a,c in edges)
    assert total == exact
    g = len(best)
    assert S*S <= k*(b*C*S + 4**b*(r-1)*g)
    if b == 1:
        assert S*S <= k*(C*S + 2*(r-1)*g)

    # For each nonzero diagonal difference, switch all records holding
    # one side of its first differing pair.  XOR with the all-zero case
    # suffices because complements cancel when taking differences.
    for diff in range(1,1<<g):
        i = (diff & -diff).bit_length()-1
        a,c = best[i]
        use = support[a] if b == 1 else None
        if use is None:
            # Choose a cut separating all paired supports simultaneously.
            use = chosen_cut(best,support,number,a)
        for j,(u,v) in enumerate(best):
            for field in (u,v):
                read = {(flip ^ ((diff>>j & 1) if rec in use else 0)) ^ flip
                        for rec,flip in layout[field]}
                assert len(read) == 1
                if field == a:
                    assert read == {1}
                if field == c:
                    assert read == {0}
    return g


def chosen_cut(best,support,n,a):
    for vector in product(range(2),repeat=n):
        left = {i for i in range(n) if vector[i]}
        if support[a] <= left and all(
              (support[u] <= left and support[v].isdisjoint(left)) or
              (support[v] <= left and support[u].isdisjoint(left)) for u,v in best):
            return left
    raise AssertionError("unseparated")


def p_only():
    # Exhaustive lists of four nonempty supports on three records.
    options = [{i for i in range(3) if n>>i & 1} for n in range(1,8)]
    checked = 0
    for layout in product(options,repeat=4):
        if all(x & y for x,y in combinations(layout,2)):
            checked += 1
            loads = [sum(i in s for s in layout) for i in range(3)]
            assert 16 <= sum(a*a for a in loads) <= 3*max(loads)**2
    print("intersecting predecessor layouts", checked)


if __name__ == "__main__":
    mixed()
    p_only()
    rng = Random(427)
    for b in (1,2,3):
        g = [supports(r,b,n,rng) for r,n,_ in product((2,4,8),(4,6),range(10))]
        print("maximum support",b,"layouts",len(g),"largest diagonal bits",max(g),
              "tested differences",sum((1<<k)-1 for k in g))
