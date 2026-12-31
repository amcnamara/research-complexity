"""Finite, exact stress cases. Run with assertions on, from the checkout root."""
from fractions import Fraction as Q
from itertools import combinations, product
from operator import xor
from functools import reduce


def triples():
    # Four parallel classes and their translates on 7 residues plus two points.
    base = (((0,7,8),(1,5,6),(2,3,4)), ((0,4,8),(1,5,7),(2,3,6)),
            ((0,6,7),(1,3,8),(2,4,5)), ((0,6,8),(1,3,5),(2,4,7)))
    groups = [[frozenset((v+s) % 7 if v < 7 else v for v in t) for t in g]
              for g in base for s in range(7)]
    cols = sum(groups, [])
    assert len(set(cols)) == 84 and all(len(t) == 3 for t in cols)
    assert all(len(set.union(*(set(t) for t in g))) == 9 for g in groups)
    rows = [sum(1 << j for j, c in enumerate(cols) if i in c) for i in range(9)]
    assert all(row.bit_count() == 28 for row in rows)
    weights = [reduce(xor, t).bit_count()
               for s in range(2, 10) for t in combinations(rows, s)]
    assert min(weights) > 28 and len(weights) == 502
    assert all(4 * len(a | b) > 7 * 2 for a, b in combinations(cols, 2))
    # Sparse expansion is not a claim about arbitrary sizes.
    # Four triples with identical combined incidence in two different pairs.
    cycle = {(0,1,2): 1, (0,3,4): 1, (0,1,3): -1, (0,2,4): -1}
    coeff = {cols.index(frozenset(t)): b for t, b in cycle.items()}
    # The leading response vanishes. Perturbing the anchors restores a
    # nonzero direction, whose squared norm shrinks exactly quadratically.
    def energy(eps):
        return sum(sum(b * (9 + eps * (1 + j//3)) for j, b in coeff.items()
                       if i in cols[j])**2 for i in range(9))
    assert energy(0) == 0 and energy(1) > 0
    for r in (5, 29, 500):
        e = Q(1, (1 << r) - 1)
        assert energy(e) == e*e*energy(1)
    print("triples", len(cols), "row sums", len(weights), "minimum weight", min(weights))


def digit_total(t, K, places):
    sign = -1 if t < 0 else 1
    digits = [sign * ((abs(t)//K**i) % K) for i in range(places)]
    assert all(abs(e) < K for e in digits)
    out = sum(e * K**i for i, e in enumerate(digits))
    assert out == t
    return out


def tags():
    # A reduced three-row incidence test with one option per group and row.
    # It tests forcing and lifting, separately from the distance example.
    K, q, P = 16, 4, 1 << 22
    D = (1 << 180) - 1
    eps = Q(P, D)
    b = [[(i if g == 0 else 0, (i * (1, 8, -9)[g]) % P)
          for i in range(3)] for g in range(3)]
    assert [t for t in product(range(3), repeat=3)
            if sum(b[g][i][1] for g, i in enumerate(t)) % P == 0] == [
                (j,j,j) for j in range(3)]
    hits = 0
    for A, T, y2 in product(range(1,K,2), range(1,K), (1,7,15)):
        y = (T * pow(A, -1, q)) % q
        if y == 3:
            continue
        # Simulate the identity in transformed target coordinates.
        ag = (1, 10, 14)
        X = [A + eps * a for a in ag]
        solutions = []
        for t in product(range(3), repeat=3):
            if all((D * target - sum(b[g][i][j] * int(D*X[g])
                                     for g, i in enumerate(t))) % mod == 0
                   for j, (target, mod) in enumerate(((T,q), (P*y2,P)))):
                solutions.append(t)
        assert solutions == [(y,y,y)]
        for j, (target, mod) in enumerate(((T,q), (P*y2,P))):
            labels = [b[g][y][j] for g in range(3)]
            carry = digit_total((target-A*sum(labels))//mod, K, 10)
            second = digit_total((P//mod)*sum(a*l for a,l in zip(ag, labels)), K, 10)
            got = sum(a*l for a,l in zip(X, labels)) + mod*(carry-Q(second,D))
            assert got == target
        assert [(x-A)/eps for x in X] == list(ag)
        hits += 1
    print("unique modular transversals and both exact tag identities", hits)


def bins():
    # All subsets as maps for a small family. Include cancellation and
    # zero totals, out of scope for the two-nonzero-bin guarantee.
    checked = 0
    for x in product(range(-2, 3), repeat=5):
        if not sum(x) or sum(t != 0 for t in x) < 2:
            continue
        n = 0
        for bits in product(range(2), repeat=5):
            z = [sum(c for c,b in zip(x,bits) if b == i) for i in range(2)]
            assert sum(z) == sum(x)
            # Independent formal mask coordinates cancel coefficient by coefficient.
            assert all(z[i]-sum(c for c,b in zip(x,bits) if b == i) == 0 for i in range(2))
            n += all(z)
        assert n >= 8
        checked += 1
    print("signed vectors with at least one quarter two-bin maps", checked)


def graph():
    # A four-vertex projection variant of SPAN's path and chord masks.
    # Coordinates are (input row, output column) in an 8 by 8 target.
    path = [(0,1),(1,2),(2,3)]
    chords = [(0,2),(0,3),(1,3),(1,2)]
    edges = path + chords
    def unit(i,j):
        return tuple(int(k == 8*i+j) for k in range(64))
    def mask(v,c):
        p = unit(4+v, 1+c)
        return tuple(10*(2*v+c+1)+z for z in p)
    def edge(i,c,d):
        v,w = edges[i]
        anchor = unit(i-3,0) if i >= 3 else (0,)*64
        return tuple(x-y+z for x,y,z in zip(mask(v,c),mask(w,d),anchor))
    # Ordinary coordinates, special completion and all colored edges.
    assert 8*7 + 4 + 4*len(edges) <= 8**3
    count = 0
    for colors in product(range(2), repeat=4):
        block = [edge(i,colors[v],colors[w]) for i,(v,w) in enumerate(edges)]
        # Subtraction at an unused tail position reveals the formal
        # endpoint mask equations without any ordinary support at these rows.
        for i,(v,w) in enumerate(edges):
            tail = block[i][-1]
            for r in range(4):
                for c in range(2):
                    assert block[i][8*(4+r)+1+c] - tail == (
                        int((r,c)==(v,colors[v])) - int((r,c)==(w,colors[w])))
        for a in ((1,1,1,1),(5,3,8,2),(2,6,3,9)):
            weights = [-sum(t for (v,w),t in zip(chords,a) if v <= k < w)
                       for k in range(3)] + list(a)
            for z in ((1,3,-2,1,0,4,2,9),(0,3,-2,1,0,4,2,9)):
                graph_part = [sum(c*b*z[0] for c,b in zip(weights,col)) for col in zip(*block)]
                ordinary = [(a[i] if i<4 else 0)*z[j]*int(j>0)
                            for i in range(8) for j in range(8)]
                assert [x+y for x,y in zip(graph_part,ordinary)] == [
                    (a[i] if i<4 else 0)*z[j] for i in range(8) for j in range(8)]
                if not z[0]:
                    assert not any(graph_part)
                count += 1
    print("graph identities and projections", count)


def ridge():
    # Non-nested supports and signed mixed terms. Each Z has rank one.
    policies = ((1, (3, -1, 0)), (2, (1, 2, 0)), (8, (0, -1, 4)), (20, (0, 0, 2)))
    total = sum(w for w,_ in policies)
    def mean(f):
        return sum(Q(w,total)*f(x) for w,x in policies)
    p = [mean(lambda x: int(x[i]!=0)) for i in range(3)]
    rho = Q(5,7)
    def dot(r,x):
        return sum(a*b for a,b in zip(r,x))
    signs = set()
    num = 0
    for r,v in product(((1,1,0),(1,-2,1),(1,2,3),(3,-1,0),(0,1,-1)), repeat=2):
        def base(x):
            return dot(r,x)*dot(v,x)
        def added(x):
            return sum(rho*r[i]*v[i]/p[i] for i in range(3) if x[i])
        assert mean(added) == rho*dot(r,v)
        mixed = 2*mean(lambda x: base(x)*added(x))
        signs.add((mixed>0)-(mixed<0))
        corr = sum(rho**2*r[i]*r[j]*v[i]*v[j] *
                   mean(lambda x: int(bool(x[i] and x[j])))/(p[i]*p[j])
                   for i,j in product(range(3),repeat=2))
        assert mean(lambda x: (base(x)+added(x))**2) == mean(lambda x: base(x)**2)+mixed+corr
        num += 1
    assert {-1,1} <= signs
    for power in (3, 10, 200):
        prob = Q(1, 1 << power)
        assert prob*(1/prob)**2 == 1/prob
    print("active ridge moments", num, "mixed term signs", sorted(signs))



def instability():
    # h=8, k=2. Independent masks and signals on disjoint coordinate axes.
    # This tests the singular perturbation and overlapping reassembly,
    # not the genericity or grid-size conditions of the full argument.
    h = 8
    nodes = list(range(1, 2*h+1))
    aux = nodes[h:]
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    def column(t,eps):
        return [Q(t**j) for j in range(h)] + [eps*int(t==i) for i in nodes[:h]]
    def coeffs(t,eps):
        # Interpolation on the auxiliary nodes.
        answer = [Q(int(t==i))/eps for i in nodes[:h]]
        for i in aux:
            f = Q(-1)/eps
            for j in aux:
                if i!=j:
                    f *= Q(t-j,i-j)
            answer.append(f)
        return answer
    tests = 0
    for t in nodes[:h]:
        prev = None
        target = [0]*h + [int(t==i) for i in nodes[:h]]
        for m in (4,8,16,40):
            eps = Q(1,1<<m)
            store = [column(i,eps) for i in nodes]
            c = coeffs(t,eps)
            assert sum(bool(x) for x in c) == h+1
            assert [dot(row,c) for row in zip(*store)] == target
            # Cauchy-Schwarz against the unit target bounds *all*
            # one-term-per-singleton-or-pair decompositions from below.
            # The inverse of the two-column Gram matrix is used explicitly.
            a = store[t-1]
            g = dot(a,a)
            mass = eps**2/g
            for j,b in enumerate(store):
                if j==t-1:
                    continue
                det = g*dot(b,b)-dot(a,b)**2
                assert det>0
                mass += eps**2*dot(b,b)/det
            lower = 1/mass
            upper = sum(z*z*dot(v,v) for z,v in zip(c,store))
            assert 1 < lower <= upper
            if prev is not None:
                assert lower > prev*100
            prev = lower
            tests += 1
    print("Vandermonde unmaskings and energy comparisons", tests)


def two_copies():
    # Three by three matrix units, two overlapping copies of the decoder.
    # Both Cauchy arrays are concrete witnesses, not a genericity test.
    u = 3
    D = u**2
    def cauchy(n):
        return [[Q(1,1+i+j) for j in range(n)] for i in range(n)]
    def multiply(a,b):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    def reduce_columns(rows,n):
        w = [list(r) for r in rows]
        for j in range(n):
            i = next(i for i in range(j,len(w)) if w[i][j])
            w[i],w[j] = w[j],w[i]
            w[j] = [x/w[j][j] for x in w[j]]
            for i in range(len(w)):
                if i != j and w[i][j]:
                    w[i] = [x-w[i][j]*y for x,y in zip(w[i],w[j])]
        assert all(w[i][j] == (i == j) for i in range(n) for j in range(n))
        return w
    def eye(n):
        return [[Q(i==j) for j in range(n)] for i in range(n)]
    R = cauchy(u)
    aug = [x+y for x,y in zip(R,eye(u))]
    inv = [row[u:] for row in reduce_columns(aug,u)]
    assert multiply(inv,R) == eye(u)
    basis = eye(D)
    rotated = [[Q(i//u == j//u)*R[i%u][j%u] for j in range(D)] for i in range(D)]
    A = cauchy(D)
    rows = multiply(basis+rotated,A)
    count = 0
    for k in range(1,u+1):
        for S in combinations(rows,k):
            reduce_columns(zip(*S),k)
            count += 1
    assert count == 987
    decoded = 0
    for m in (2,17,400):
        eps = Q(1,1<<m)
        store = [[x+eps*y for x,y in zip(row,e)] for row,e in zip(rows,basis)] + rows[D:]
        for a in ((0,0,0),(0,4,10),(80,19,23),(8,0,0)):
            common = [j for j in range(2*D) if a[(j%D)//u]]
            for z in eye(u)+[[3,-2,5]]:
                target = [x*y for x in a for y in z]
                rotated_test = multiply([z],inv)[0]
                c = target+[-x*y for x in a for y in rotated_test]
                assert all(not c[j] for j in range(2*D) if j not in common)
                got = [sum(c[j]*store[j][i] for j in common)/eps for i in range(D)]
                assert got == target
                decoded += 1
    print("two-copy transverse supports",count,"common-list identities",decoded)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    triples()
    tags()
    bins()
    graph()
    ridge()
    instability()
    two_copies()
