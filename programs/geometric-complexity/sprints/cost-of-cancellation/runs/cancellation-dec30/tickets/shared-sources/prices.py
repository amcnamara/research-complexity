"""Exact marker, relabelling, and mixed-entry tests. No optimization calls."""
from itertools import combinations
from math import factorial
from exchange import apply, colors, both_indices


def assignments(t,p,q,star):
    all_positions = set(range(t+p+q))
    for s in combinations(sorted(all_positions),t):
        payload = all_positions-set(s)
        for a in combinations(sorted(payload),p):
            b = sorted(payload-set(a))
            for special in b if star else (None,):
                yield ['S' if i in s else 'L' if i in a else 'H' if i == special else 'R'
                       for i in sorted(all_positions)]


def table(tags, pos, x):
    # Given the prescribed arrays, just form the price coordinates of (11).
    n = len(tags)
    left = [i for i,a in enumerate(tags) if a == 'L']
    right = [i for i,a in enumerate(tags) if a in ('H','R')]
    selectors = [i for i,a in enumerate(tags) if a == 'S']
    P = 8*len(left)*len(right)*256
    raw = [[0]*n for _ in range(n)]
    for h in selectors:
        raw[h][h] = P
    for i,j in combinations(selectors,2):
        raw[i][j] = raw[j][i] = -2*P
    for l,i in enumerate(left):
        for j,k in enumerate(right):
            raw[i][k] = raw[k][i] = x[l][j]
            for a,h in enumerate(selectors):
                target = k if pos[a][l] <= j else i
                raw[target][h] -= x[l][j]
                raw[h][target] -= x[l][j]
    return raw


def flags(w,t,p,q,star):
    # All scale units and thresholds are integer-scaled by eighths.
    n = len(w)
    s = sum(w[i][i] for i in range(n))//t

    def bit(v, high):
        a,b,l,h = (12,20,10,22) if high else (3,5,2,6)
        z = 8*v
        assert z < l*s or z > h*s
        assert min(max(0,z-l*s),max(0,h*s-z)) == 0
        out = min((b-a)*s,max(0,z-a*s))
        assert out in (0,(b-a)*s)
        return out != 0

    sel = [bit(w[i][i], False) for i in range(n)]
    mark = [[i!=j and bit(v*8*p*q,star) for j,v in enumerate(row)]
            for i,row in enumerate(w)]
    anchor = next(i for i in range(n) if not sel[i])
    result = []
    for i in range(n):
        d = sum(mark[i])
        if sel[i]:
            result.append('S')
        elif star:
            result.append('L' if d == 1 else 'H' if d == p else 'R')
        elif p == q:
            result.append('R' if mark[anchor][i] else 'L')
        else:
            result.append('L' if d == q else 'R')
    return s, result


def pullback(w, order):
    out = [[0]*len(w) for _ in w]
    for i,u in enumerate(order):
        for j,v in enumerate(order):
            out[u][v] = w[i][j]
    return out


def check(t,p,q,star):
    n = t+p+q
    target = ['S']*t+['L']*p+(['H'] if star else [])+['R']*(q-int(star))
    canonical = ['S']*t+['L']*p+['R']*q
    points = [[(i+2*l+1)%(q+1) for l in range(p)] for i in range(t)]
    x = [[256*(3 if star and j==0 else 1) for j in range(q)] for _ in range(p)]
    counts = [0,0]
    cases = mixed = 0
    for tags in assignments(t,p,q,star):
        rev = (not star and p == q and next(v for v in tags if v!='S') == 'R')
        counts[int(rev)] += 1
        source = [{'L':'R','R':'L'}.get(a,a) if rev else a for a in tags]
        plans = colors(source,target)
        order = list(range(n))
        for plan in plans:
            order = apply(plan,order,n)
        assert [source[i] for i in order] == target
        sides = [{'L':'R','R':'L'}.get(a,a) for a in canonical] if rev else canonical
        sel = [i for i,v in enumerate(sides) if v=='S']
        ll = [i for i,v in enumerate(sides) if v=='L']
        rr = [i for i,v in enumerate(sides) if v=='R']
        for k in [1,2]:
            pos = [row.copy() for row in points]
            pos[0][1] = k
            outputs = []
            for dx in (0,1):
                y = [row.copy() for row in x]
                y[1][1] += dx
                base = table(sides,pos,y)
                w = pullback(base,order)
                s,detected = flags(w,t,p,q,star)
                assert detected == source and max(abs(v) for r in w for v in r) == 2*s
                out = both_indices(plans,w,s)
                assert out == base
                outputs.append(out)
                cases += 1
            diff = [[b-a for a,b in zip(r0,r1)] for r0,r1 in zip(*outputs)]
            # Literal before-minus-through at right label two with
            # the second left label BEFORE it. Only the entry (2,2)
            # has changed. The result is zero at order 1, -1 at order 2.
            reading = -diff[sel[0]][rr[1]]-diff[ll[1]][rr[1]]
            assert reading == 1-k
            mixed += int(reading != 0)
    expected = factorial(n)//(factorial(t)*factorial(p)*factorial(q))
    assert sum(counts) == expected*(q if star else 1)
    print((t,p,q,star),"orientations, tables, mixed nonzero",counts,cases,mixed)


if __name__ == "__main__":
    check(3,2,3,False)
    check(2,2,2,False)
    check(2,2,2,True)
