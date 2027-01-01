"""Exact finite controls on common-zero triple laws, in this directory only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product

checks = Counter()


def direct_prices():
    def values(s, t, j):
        direct = t*(1-s)+(s-t)*j+j*(j-1)//2
        v = s-t+j
        return direct, v*(v-1)//2
    assert values(1, 0, 0) == (0, 0)
    for s, t, j in product(range(2), range(2), range(257)):
        direct, factored = values(s, t, j)
        assert direct == factored >= 0
        if (s, t) == (0, 1) and j <= 3:
            assert direct == int(j in (0, 3))
        checks["direct price identities"] += 1


def edges(n):
    return combinations(range(n), 2)


def pairs(law, n):
    W = [[0]*n for _ in range(n)]
    for t, mass in law.items():
        for i, j in combinations(t, 2):
            W[i][j] += mass
            W[j][i] += mass
    return W


def sgn(x):
    return int(x > 0)-int(x < 0)


def opposite(lab, t):
    return any(lab[i] == -lab[j] for i, j in combinations(t, 2))


def pattern(lab, t):
    tags = sorted((abs(lab[i]), sgn(lab[i])) for i in t)
    if len({i for i, _ in tags}) < 3 or tags[-1][0] == 4:
        return None
    return tuple((i, x*tags[0][1]) for i, x in tags)


def selected(W):
    n = len(W)
    L = max(map(max, W))
    mass = sum(map(sum, W))//6
    assert mass > 0
    p = []
    for i in range(n):
        vals = [((16*n*n-4*n)*L if i == j else (16*n*n-j-1)*W[i][j], j)
                for j in range(n)]
        vals.sort(reverse=True)
        assert (vals[0][0]-vals[1][0])*n*n >= 4*mass
        p.append(vals[0][1])
    return p


def packed_keys(p):
    n = len(p)
    r = [j+1+sum(k < j for k in p) for j in range(n)]
    q = [r[p[i]]+p[:i+1].count(p[i]) for i in range(n)]
    assert sorted(r+q) == list(range(1, 2*n+1))
    for i, j in product(range(n), repeat=2):
        assert abs(q[i]-r[j]-p[:i+1].count(j)) <= 2*n*int(p[i] != j)
    return r+q


def project(W, lab):
    # On the anchored components the rows are signed averages over
    # both represented signs, and singletons otherwise.
    n = len(W)
    rows = []
    for i, x in enumerate(lab):
        group = [a for a, v in enumerate(lab) if abs(v) == abs(x)] if -x in lab else [i]
        rows.append([(a, F(sgn(lab[a]*x), len(group))) for a in group])
    return [[sum(u*v*W[a][b] for a, u in rows[i] for b, v in rows[j])
             for j in range(n)] for i in range(n)]


def labeling_test(lab):
    # ±4 are the two constants. ±1, ±2 and ±3 are the six literals.
    n = len(lab)
    tight, moving = [], {}
    for t in combinations(range(n), 3):
        is_tight = opposite(lab, t)
        pv = pattern(lab, t)
        for bits in product((-1, 1), repeat=3):
            def val(z):
                return sgn(z)*(bits[abs(z)-1] if abs(z) < 4 else 1)
            mono = len({val(lab[i]) for i in t}) == 1
            assert not (mono and is_tight)
            if pv:
                assert mono == (len({bits[i-1]*s for i, s in pv}) == 1)
            checks["word identities"] += 1
        if is_tight:
            tight.append(t)
        elif pv:
            moving.setdefault(pv, []).append(t)
    if tight:
        W = pairs(dict.fromkeys(tight, 1), n)
        p = selected(W)
        assert p == [lab.index(-x) if -x in lab else i for i, x in enumerate(lab)]
        packed_keys(p)
        checks["anchored labelings"] += 1
    else:
        checks["empty labelings"] += 1
    # One witness per pattern can freely alter the tight part. Some
    # concentrate all the background mass on a single tight triple.
    for r, (key, triples) in enumerate(moving.items()):
        for den in (1, 10**90):
            raw = Counter({t: i+1 for i, t in enumerate(triples)})
            if tight:
                raw[tight[r % len(tight)]] += den
            Y = project(pairs(raw, n), lab)
            signs = {}
            for i, j in edges(n):
                a, b = abs(lab[i]), abs(lab[j])
                if 4 in (a, b) or a == b or Y[i][j] == 0:
                    continue
                term = sgn(Y[i][j]*lab[i]*lab[j])
                assert signs.setdefault(tuple(sorted((a, b))), term) == term
            assert signs == {(a, b): x*y for (a, x), (b, y) in combinations(key, 2)}
            checks["projected patterns"] += 1


def labelings():
    for n in (6, 7, 8):
        for lab in combinations_with_replacement((-4, -3, -2, -1, 1, 2, 3, 4), n):
            if {1, 2, 3} <= set(map(abs, lab)):
                labeling_test(lab)
    for lab in ((-1, 3, 1, -2, 2, 4, -1, -4, 1, 1, 1, 1),
                (1, -1, 2, -2, 3, -3)*2, (1, -1, 2, -2, 3, -3)):
        labeling_test(lab)


def change(t):
    a, b, c = t
    return Counter({tuple(sorted(s)): x for s, x in [
        ((a, b, c), 1), ((b, b ^ 1, a ^ 1), 1),
        ((a, a ^ 1, b), -1), ((b, b ^ 1, c), -1)]})


def signed_order(Y):
    return sorted(((abs(y), i, j, sgn(y)) for i, row in enumerate(Y)
                   for j, y in enumerate(row)), reverse=True)


def same_order(Y, order):
    vals = [Y[i][j]*s for _, i, j, s in order]
    assert all(x >= y >= 0 for x, y in zip(vals, vals[1:]))
    assert all(s or Y[i][j] == 0 for _, i, j, s in order)


def matched_response(W):
    n = len(W)
    return [[W[i][j]-W[i ^ 1][j]-W[i][j ^ 1]+W[i ^ 1][j ^ 1]
             for j in range(n)] for i in range(n)]


def adverse(m, repeated):
    # First case is order.md, with two matched pairs per bit.
    # Second case is groups.md, with just one extra pair of constants.
    n = 4*m if repeated else 2*m+2
    r = range(n if repeated else n-2)
    mates = [t for t in combinations(r, 3) if any(i ^ 1 in t for i in t)]
    base = 1 << (len(mates)+30)
    if repeated:
        extra = [t for t in combinations(r, 3) if t not in mates and any(
            i//4 == j//4 and i % 2 != j % 2 for i, j in combinations(t, 2))]
        base <<= len(extra)
        law = Counter({t: (1 << (k+10)) + base*(t in mates)
                       for k, t in enumerate(mates+extra)})
        response = matched_response
    else:
        law = Counter({t: base + (1 << (k+10)) for k, t in enumerate(mates)})
        outside = sum(law.values())
        for i in r:
            law[(i, n-2, n-1)] += 100*n*outside
        def response(W):
            return project(W, tuple(range(10, n+8))+(4, -4))
    W = pairs(law, n)
    raw_order, residual = signed_order(W), signed_order(response(W))
    def center(M):
        if repeated:
            tot = sum(law.values())
            for i in range(n):
                assert (M[i][i ^ 1]-max(x for j, x in enumerate(M[i]) if j != i ^ 1))*2*n >= tot
        else:
            assert selected(M) == [*r, n-1, n-2]
    center(W)
    for A in combinations(range(m), 3):
        for x, y in product((0, 1), repeat=2):
            t = tuple((4 if repeated else 2)*a+b for a, b in zip(A, (0, x, y)))
            alt = law.copy()
            move = change(t)
            alt.update(move)
            assert len(move) == 4 and min(alt.values()) > 0
            assert all(any(i ^ 1 in u for i in u) for u in move if u != t)
            new = pairs(alt, n)
            assert sum(new[i][j] != W[i][j] for i, j in edges(n)) == 4
            assert list(map(sum, new)) == list(map(sum, W))
            center(new)
            same_order(new, raw_order)
            same_order(response(new), residual)
            checks["two copies" if repeated else "heavy pair"] += 1
def wire_trace(p, B):
    n = len(p)
    keys = packed_keys(p)
    z = [(1, *row) for row in B]
    z.extend((0, *(x if p[i] == i else -x for x in row)) for i, row in enumerate(B))
    gates = []
    for j in range(1, 2*n):
        for i in reversed(range(j)):
            a, b = keys[i:i+2]
            u, v = z[i:i+2]
            c, d = min(a, b), max(a, b)
            keys[i:i+2] = c, d
            x, y = (u, v) if a == c else (v, u)
            z[i:i+2] = x, y
            gates.append((a, b, c, d, u, v, x, y))
    assert all(v[0] or v[1:] == u[1:] for u, v in zip(z, z[1:]))
    return gates, z


def flow_test(n):
    # All nonzero rank-one samples have entries ±1/4*n^-2. They are
    # in the signed hull by coordinatewise contraction of its least level.
    for k in range(1, n):
        p = [k]*k+[0]*(n-k)
        signs = [1]*k+[-1]*(n-k)
        c = F(1, 4*n*n)
        B = [[x*y*c for y in signs] for x in signs]
        left, out = wire_trace(p, B)
        for r in (list(range(n)), [1, 2, 0]+[0]*(n-3)):
            # Both a disjoint selector and an odd cycle.
            right, end = wire_trace(r, [[0]*n for _ in range(n)])
            for α in (F(1, 2), F(1, 512*n**4)):
                mix = lambda a, b: (1-α)*a+α*b
                ρ = sum(a != b for a, b in zip(p, r))*α
                assert ρ > 0
                T = 0
                for g, h in zip(left, right, strict=True):
                    a, b, d, e = map(mix, g[:4], h[:4])
                    assert d <= min(a, b) and d+e == a+b
                    T += (a-d)*(b-d)
                    for u, v, x, y in zip(*(tuple(map(mix, s, t)) for s, t in zip(g[4:], h[4:]))):
                        assert max(abs(x-u), abs(y-v)) <= a-d
                        assert max(abs(x-v), abs(y-u)) <= b-d
                        checks["mixed data coordinates"] += 1
                assert T <= 16*n**3*ρ
                data = [list(map(mix, u, v)) for u, v in zip(out, end)]
                for u, v in zip(data, data[1:]):
                    assert max(abs(a-b) for a, b in zip(u[1:], v[1:])) <= v[0]
                for key, u in zip(packed_keys(p)[:n], B):
                    if 256*n**3*ρ <= 1:
                        assert abs(data[key-1][0]-1) <= 32*n**3*ρ
                        assert max(abs(x-(1-α)*y) for x, y in zip(data[key-1][1:], u)) <= 32*n**3*ρ
                checks["mixed selectors"] += 1


if __name__ == "__main__":
    direct_prices()
    for n in range(2, 6):
        for p in product(range(n), repeat=n):
            packed_keys(list(p))
            checks["rank permutations"] += 1
    for n in (4, 6, 8):
        flow_test(n)
    for m in range(3, 8):
        adverse(m, True)
        adverse(m, False)
    labelings()
    for item in sorted(checks):
        print(item, checks[item])
