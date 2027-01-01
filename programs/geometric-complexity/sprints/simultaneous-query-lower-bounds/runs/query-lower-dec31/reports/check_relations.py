"""Small exact controls for the cost of ordinary relations and input flags."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb


def rank(vectors):
    pivots = {}
    for x in vectors:
        z = list(map(Q, x))
        for i in sorted(pivots):
            if z[i]:
                z = [a-z[i]*b for a, b in zip(z, pivots[i])]
        j = next((i for i, v in enumerate(z) if v), None)
        if j is not None:
            pivots[j] = [a/z[j] for a in z]
    return len(pivots)


def rho(a):
    return Q(a * 2**a, 2**a-1) if a else Q(0)


def plus(x, y, c=1):
    return tuple(a+c*b for a, b in zip(x, y))


def cost(x, width):
    return Q(sum(any(x[i:i+width]) for i in range(0, len(x), width)),
             len(x)//width)


def common_class():
    # Actual flattened functions on 4 signs with 4 outputs.
    u = 4
    words = list(product((-1, 1), repeat=u))
    units = [tuple(x[i]*(j == k) for x in words for k in range(u))
             for i in range(u) for j in range(u)]
    h = plus(units[0], units[u])
    v = tuple(h[t*u+k]*((x[2]+1) + (x[3]+1)//2)
              for t, x in enumerate(words) for k in range(u))
    shifts = [tuple(-j*x for x in h) for j in range(4)]
    shifts += [tuple(10*x for x in f) for f in units[1:]]
    cols = [plus(v, g) for g in shifts]
    assert len(set(shifts)) == len(cols) == 19
    assert rank(units+[v]) == rank(cols) == 17
    assert rank(units+cols) == 17
    p = [cost(f, u) for f in cols]
    assert p == [Q(3, 8)]*4+[1]*15
    # P(v) = -shift[j] kills exactly j. Distinct shifts exclude all other ties.
    hits = [[int(any(plus(g, target, -1))) for g in shifts] for target in shifts]
    assert all(sum(row) == 18 for row in hits)
    for j in range(1, 5):
        for part in combinations(range(4), j):
            # At most one member can vanish, uniform killing attains this floor.
            assert min(sum(row[i] for i in part) for row in hits) == j-1
            b = Q(j-1, 1)/sum(p[i] for i in part)
            assert all(sum(hits[k][i] for k in part) == j*b*p[i] for i in part)
            assert (b == 2) == (j == 4)
    assert all(sum(row[i] for row in hits[:4]) <= 4*2*p[i] for i in range(19))
    assert Q(18, 1)/sum(p) == Q(12, 11) < 2
    # Projectively all the same, with one quotient dimension. A sublist is
    # independent exactly when at most two of the first four occur.
    independent_count, c = 0, 0
    for i in range(3):
        for j in range(16):
            if i+j:
                independent_count += comb(4, i)*comb(15, j)
                c = max(c, (i+j-1)/(i*Q(3, 8)+j))
    assert c == Q(4, 3)
    print('one quotient class, independent sublists, C, B, whole ratio',
          independent_count, c, 2, Q(12, 11))


def flag(basis, order):
    # Row operations at one output also change the remaining outputs.
    remaining = [tuple(map(Q, z)) for z in basis]
    forms = []
    for j in order:
        for k in range(3):
            col = 3*j+k
            pivot = next((z for z in remaining if z[col]), None)
            if pivot is None:
                continue
            remaining.remove(pivot)
            forms.append(pivot[3*j:3*j+3])
            remaining = [plus(z, pivot, -z[col]/pivot[col]) for z in remaining]
    assert not any(any(z) for z in remaining)
    return forms


def flags():
    signs = list(product((-1, 1), repeat=3))
    flat = [(1, 0, 0, 0, 1, 0, 0, 0, 0), (1, 0, 0, 0, 2, -1, 0, 0, 0)]
    assert rank(flag(flat, (0, 1, 2))) == 2
    assert rank([z[:3] for z in flat]) == 1
    e = [tuple(int(i == j) for j in range(9)) for i in range(9)]
    tests = [flat, e, [e[0], e[3], e[6]], [plus(e[0], e[4]), e[6], e[7]],
             [plus(e[0], e[5]), plus(e[1], e[3]), plus(e[3], e[7]), e[8]]]
    screens = issued = 0
    for basis in tests:
        values = [[tuple(sum(h[3*j+i]*x[i] for i in range(3)) for j in range(3))
                   for h in basis] for x in signs]
        def output_rank(S):
            return rank([t for k in S for t in zip(*values[k])])
        if basis == flat:
            assert output_rank([7]) == 1
        for order in permutations(range(3)):
            forms = flag(basis, order)
            a = rank(forms)
            assert a <= min(3, rank(basis))
            rows = [tuple(sum(h[i]*x[i] for i in range(3)) for h in forms)
                    for x in signs]
            sizes = {}
            for n in range(9):
                for S in combinations(range(8), n):
                    m = rank([rows[k] for k in S])
                    sizes[S] = m
                    if m == a:
                        assert output_rank(S) == len(basis)
                    assert a-m <= rho(a)*Q(8-n, 8)
                    screens += 1
            # All binary costs and several nonbinary costs in sorted order.
            for weights in list(product(range(2), repeat=8))+[
                    tuple((i*i+17*i+t) % 11 for i in range(8)) for t in range(11)]:
                chosen = ()
                for k in sorted(range(8), key=weights.__getitem__):
                    T = tuple(sorted(chosen+(k,)))
                    if sizes[T] > len(chosen):
                        chosen = T
                assert len(chosen) == a
                assert sum(weights[i] for i in chosen) <= rho(a)*Q(sum(weights), 8)
                issued += 1
    print('threshold subspaces and weighted bases', screens, issued)


def sign_block():
    # One output on three signs. The columns use one representative per
    # antipodal pair. Repeat on separate blocks and output coordinates.
    x = list(product((-1, 1), repeat=3))
    H = list(zip(*x))
    F = [tuple(v[0] if tuple(v[0]*a for a in v) == w else 0 for v in x)
         for w in x if w[0] == 1]
    def mix(first):
        return [tuple(sum(i**j*f[t] for j, f in enumerate(F))
                      for t in range(8)) for i in range(first, first+4)]
    # A node at one produces exactly the first linear sign.
    assert mix(1)[0] == H[0]
    for L, answer in ((F, 3), (mix(1), 1), (mix(2), Q(3, 4))):
        assert rank(L) == rank(L+H) == 4
        best = 0
        for n in range(1, 5):
            for K in combinations(L, n):
                d = n+3-rank(list(K)+H)
                best = max(best, d/sum(cost(c, 1) for c in K))
        assert best == answer
        print('width three, independent price', best)


if __name__ == "__main__":
    common_class()
    flags()
    sign_block()
