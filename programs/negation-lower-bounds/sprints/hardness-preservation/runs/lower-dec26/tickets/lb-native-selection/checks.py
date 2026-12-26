"""Finite checks of the counting, incidence and guard arguments. No asymptotic inference."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial


def masks():
    # Two sections, each with two matching choices on a four-cycle, one
    # enabling flag, five assigned buckets and two buckets with defaults.
    # A value of -1 means that no incident option meets this prescription.
    count = missing = alive = 0
    for defaults in product(range(-1, 6), repeat=4):
        images = [(*range(5), *defaults[2*j:2*j+2]) for j in range(2)]
        marks = {(j, v) for j in range(2) for v in range(5)}
        cols = {(j, v) for j in range(2) for v in range(6)}
        supported = set()
        extensions = {v: set() for v in cols}
        # Explicit witnesses with no optional bucket, one optional bucket
        # or one additional demand suffice for all one-vertex constraints.
        for s, matched in product(range(2), ((0, 1, 4), (2, 3, 4))):
            forced = {(s, i) for i in matched}
            optional = {(j, i) for j in range(2) for i, v in enumerate(images[j])
                        if v >= 0} - forced
            for more in [set()] + [{o} for o in optional]:
                chosen = forced | more
                need = {(j, images[j][i]) for j, i in chosen}
                for extra in ([set()] if more else [set()] + [{o} for o in cols - need]):
                    demand = need | extra
                    clique = {('section', s)}
                    clique.update(('real', e) for e in forced)
                    clique.update(('dummy', (1-s, i)) for i in range(3))
                    clique.update(('option' if (j,i) in chosen else 'unused', (j,i))
                                  for j in range(2) for i in range(7))
                    clique.update(('demand' if v in demand else 'idle', v) for v in cols)
                    supported.update(clique)
                    for v in cols - demand:
                        extensions[v].update(clique)
        assert {v for tag, v in supported if tag == 'real'} == marks
        assert all(('demand', v) in supported and ('idle', v) in supported for v in cols)
        assert sum(tag == 'option' for tag, _ in supported) == 10 + sum(d >= 0 for d in defaults)
        for v in cols:
            def compatible(item):
                tag, (j, i) = item
                return item != ('demand', v) and not (
                    tag == 'option' and (j, images[j][i]) == v)
            candidates = {u for u in supported if u[0] == 'section' or compatible(u)}
            lost = candidates - extensions[v]
            if v in marks:
                assert ('real', v) in lost
                missing += 1
            else:
                assert not lost
                alive += 1
        count += 1
    print("default settings, programmed and unused column tests", count, missing, alive)


def laws():
    # Uniform injections of seven distinct flags into nine places. First six
    # bits are a cycle with opposite perfect matchings 111000 and 000111.
    # Full permutations induce exactly the injection law and uniform extra ones.
    yes = (1, 1, 1, 0, 0, 0)
    tables = {}
    def table(word, enabled, extra):
        u = word + (enabled,) + (1,)*extra + (0,)*(2-extra)
        if u not in tables:
            dist = Counter(permutations(u))
            assert len(dist) == comb(9, sum(u))
            assert set(dist.values()) == {factorial(sum(u))*factorial(9-sum(u))}
            tables[u] = dist
        return tables[u]
    total = 0
    for d, no in enumerate(((1, 1, 0, 1, 0, 0), (1, 1, 0, 1, 1, 0))):
        assert sum(no) == 3+d and max(sum(no[:3]), sum(no[3:])) < 3
        seen = [0]*18
        previous = None
        for batch in range(18*(2-d)):
            row = batch % 18
            first = tuple(table(yes, int(j == 0), seen[row]*(d+j)) for j in range(2))
            end = tuple(table(no, 1, seen[row]*(d+j)) for j in range(2))
            # Compare the actual law of each section, keeping other rows.
            # A previously visited inactive row retains its endpoint law.
            rows = [tuple(table(yes, int(j == 0), visits*(d+j))
                          for j in range(2)) for visits in seen]
            assert rows[row] == first
            if previous is not None:
                assert tuple(rows) == previous
                total += 1
            assert sum(yes)*2 + 1 < 8 <= sum(no)*2 + 2
            rows[row] = end
            previous = tuple(rows)
            # Total weight at each reset, including the extra positions.
            assert sum(sum(next(iter(law))) for section in previous for law in section) == (
                18*7 + (batch+1)*(2*d+1))
            seen[row] += 1
    print("permutation tables, permutations counted, actual array resets",
          len(tables), len(tables)*factorial(9), total)


def codes():
    # Scaled example with two code, two weight and one sign cycle.
    k, ell = 96, 5
    n, side = k+ell, k-ell
    e = comb(n, 2) - 3*ell
    cross = side*48 + 3
    c = e + cross
    assert 90*k*k < 100*c < 115*k*k
    # 48 cyclic matchings, plus degrees 1,2 on the first code choices.
    # Three optional outside edges form a triangle.
    assert 48 + 2 + 2 < k-1 <= min(n-4, n-1-2*ell+48)
    rows = []
    for word in product((0,1), repeat=4):
        a, b, c1, d = word
        transversal = (a and b) or (c1 and d)
        cyclic = (a, c1, b, d)
        assert transversal == any(cyclic[i] and cyclic[(i+2) % 4] for i in range(4))
        rows.append((sum(word), int(transversal), int(n-4+a+b == n-2), a))
    witnesses, balanced = set(), 0
    for x, y, z, u, last in product(rows, repeat=ell):
        flags = x[0]+y[0]+z[0]+u[0]+last[0]
        v = comb(n, 2)-5*ell+flags
        w = v+cross
        if (v, w) == (e, c):
            assert flags == 2*ell
            sign = x[1] & y[1] & z[1] & u[1] & last[1]
            weight = w+z[3]+2*u[3]
            witnesses.add((x[2]+2*y[2], weight-c, sign))
            if x[0] == y[0] == z[0] == u[0] == last[0] == 2:
                balanced += 1
    assert balanced == 6**ell
    assert witnesses == set(product(range(4),range(4),range(2)))
    print("cycle assignments, individually balanced, code/weight/sign triples",
          16**ell, balanced, len(witnesses))


def paths():
    # Explicit extension certificates and coverage of internal edges.
    total = 0
    for t in range(2,7):
        f, h = 5*t*t-4*t, 2*t*t-t
        port = lambda u, i: (u, 2*i)
        paths = {frozenset(((u,i), (u,i+1))) for u in range(2*t) for i in range(2*t-2)}
        joins = {frozenset((port(u,v), port(v+t,u))) for u,v in product(range(t), repeat=2)}
        host = paths | joins
        deg = Counter(x for a in host for x in a)
        assert len(host) == f and len(deg) == 2*h and max(deg.values()) <= 3
        used = set()
        for perm in permutations(range(t)):
            ext = {frozenset((port(u,v), port(v+t,u))) for u,v in enumerate(perm)}
            for u, j in enumerate((*perm, *(perm.index(v) for v in range(t)))):
                order = [i for i in range(2*t-1) if i != 2*j]
                ext.update(frozenset(((u,a),(u,b))) for a,b in zip(order[::2],order[1::2]))
            assert ext <= host and len(ext) == h and len(set().union(*ext)) == 2*h
            used.update(ext)
            total += 1
        assert used == host
        if t == 2:
            # Native projection on a fixed small host. Check all degrees
            # with 41 fillers and a single selector, varying all twelve flags.
            k, n = 48, 51
            spare = k+h-f
            pins = comb(k-h-1, 2)+(k-h-1)*(f+1)+sum(not (a & b) for a,b in combinations(host,2))
            low, high = pins+spare, pins+comb(spare,2)
            a0, span = 7*k*k//10, 83
            assert low <= a0 and a0+span+f < high and spare < k
            leaves = [k-h-1+sum(not (a & b) for b in host) for a in host]
            for flags in product((0,1),repeat=f):
                marked = k-h-1 + sum(d+x >= k-1 for d,x in zip(leaves,flags))
                marked += (k-h-1+sum(flags) >= k-1)
                assert n < marked < k+2*f
    print("path certificates, small marked graph assignments", total, 2**12)


def guards():
    # Compressed true-weight ranges for cases 1, 2 and 3 of (8).
    # p implies D>D*. D>D* need not imply p.
    a, b, alpha, beta = 3, 22, 35, 51
    cases = total = 0
    for H in (8,9,12,13):
        for B0 in (H,H+1,2*H):
            h, mid = H//4, H//2
            for variant in (0,1):
                if variant:
                    lam = [min(j,mid)+max(0,j-mid-B0+H) for j in range(B0+1)]
                    nu = [i+(B0-H)*(i>=mid) for i in range(H)]
                else:
                    lam = [min(j,H-1) for j in range(B0)]+[H]
                    nu = [*range(H-1), B0-1]
                assert len(set(nu)) == H and lam[0] == 0 and lam[-1] == H
                types = [(0,0,-1), (0,0,0), (0,0,1), (1,0,1), (1,1,1)]
                for (p,q,cmp), z, bit, wt in product(types,range(2),range(2),range(62)):
                    for code in (range(B0) if cmp == 0 else [0]):
                        vector = []
                        for j in range(B0+1):
                            lo = beta+(min(j,h) if variant else int(j>0))
                            hi = alpha+(-h+1+max(0,j-B0+h) if variant else int(j==B0))
                            t = wt >= lo or (bit and wt >= hi)
                            last = cmp>0 or (cmp==0 and code>=j)
                            vector.append(bool((q and (z or t)) or
                                               (z and p and wt>=a+lam[j]) or
                                               (z and wt>=b and last)))
                        assert vector == sorted(vector, reverse=True)
                        total += 1
                        if vector[0] and not vector[-1]:
                            cases += 1
                            idx = sum(vector)-1
                            assert q+(z and p)+(z and wt>=b) == 1
                            if q:
                                assert not z
                                length = h if variant else 1
                                if bit:
                                    assert B0-length <= idx and wt == alpha+1+idx-B0
                                else:
                                    assert idx < length and wt == beta+idx
                            elif p:
                                assert a <= wt < a+H and idx == nu[wt-a]
                            else:
                                assert cmp == 0 and idx == code
    print("guard vectors, middle cases", total, cases)


if __name__ == "__main__":
    assert __debug__
    masks()
    laws()
    codes()
    paths()
    guards()
