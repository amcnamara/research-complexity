"""Exact perturbations of three-bit vectors and overlapping rank comparisons."""
from itertools import combinations_with_replacement
from math import isqrt
from pairs import maps, bits


def prediction():
    xs = range(8)
    tests = nonempty = 0
    for f in combinations_with_replacement(maps(3),6):
        if any(sum(h[x] for h in f) != 2*x.bit_count() for x in xs):
            continue
        support = [sum(b for b in bits(3) if any(h[x] != h[x^b] for x in xs))
                   for h in f]
        for b in bits(3):
            changed = [[j for j,h in enumerate(f) if h[x] != h[x^b]] for x in xs]
            assert all(len(pair) == 2 for pair in changed)
            for x in xs:
                for g in changed[x]:
                    for a in range(1,support[g].bit_count()):
                        # Freeze all fresh values outside the selected support.
                        sg = support[g]
                        for outside in xs:
                            if outside & sg:
                                continue
                            bad = [y for y in xs if y & ~sg == outside
                                   and all((support[h]&sg).bit_count() <= a for h in changed[y])]
                            assert all((x^y)&sg for y in bad)
                            for den in (4*a,8*a,64*a):
                                def mass(d):
                                    return sum((d-1)**(sg.bit_count()-((x^y)&sg).bit_count())
                                               for y in bad)*d**(3-sg.bit_count())
                                # p=1/den, t=2p, q=1/(4a). Check the comparison
                                # to q and the resulting bound on the bad mass.
                                assert mass(den)*(4*a)**3 <= 8*a*den**2*mass(4*a)
                                assert mass(den) <= 8*a*den**2
                                tests += 1
                                nonempty += bool(bad)
    return tests,nonempty


def matchings(b):
    assert b%2 and b >= 3
    m = (b+1)//2
    lower = m-isqrt(b)+1
    used = set()
    # Pair the extra vertex b with the center of each round.
    def pairs(j):
        return [(j,b)] + [((j-i)%b, (j+i)%b) for i in range(1,m)]
    w = []
    for t in range(1,b+1):
        pairs_t = pairs(t-1)
        assert len({x for e in pairs_t for x in e}) == b+1
        for u,v in pairs_t:
            e = frozenset([u,v])
            assert e not in used
            used.add(e)
            if lower <= t <= m:
                w.append((u,v,t))
    assert 2*len(used) == b*(b+1)
    def missing(c):
        return [e for e in w if max(c[e[0]],c[e[1]]) < e[2]]
    for u,v,t in w:
        c = [b]*(b+1)
        c[u] = c[v] = t-1
        assert missing(c) == [(u,v,t)]
    c = [m-1]*(b+1)
    for u,v in pairs(m-1):
        c[u] = m
    assert not missing(c)
    count = 0
    for j in range(b+1):
        assert sum(j in e[:2] for e in w) == isqrt(b)
        d = c.copy()
        d[j] -= 1
        if missing(d):
            count += c[j]
    assert count == m**2 and 4*count >= b*(b+1)
    return len(w),count


if __name__ == "__main__":
    print("noise checks and cases with possible failure", prediction())
    for b in (3,5,9,17,33,65,129):
        print("block size, requirements and pivots", b, *matchings(b))
