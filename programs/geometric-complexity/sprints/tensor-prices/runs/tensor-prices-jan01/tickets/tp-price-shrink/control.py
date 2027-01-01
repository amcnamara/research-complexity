"""Exact controls on a polytope for the full r=2 direct family."""

from fractions import Fraction as Q
from itertools import combinations, product

pairs = tuple(combinations(range(6), 2))
d = len(pairs)
Z = range(3)
edges = ((0, 1), (1, 2), (2, 0))


def unit(i, n):
    return [int(i == j) for j in range(n)]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def losses():
    for s, t, *v in product(range(2), repeat=8):
        yield [t*(1-s)+(s-t)*(v[i]+v[j])+v[i]*v[j] for i, j in pairs]


def facets():
    for i in range(d):
        yield [-x for x in unit(i, d)], 1
    yield [-int(i in Z) for i in range(d)], 2
    for k in range(1, 4):
        for subset in combinations(Z, k):
            yield [int(i in subset) for i in range(d)], 1
    for i in range(3, d):
        yield unit(i, d), 0


walls = list(facets())
words = list(losses())
marked = [int(any(dot(n, x) < 0 for x in words)) for n, b in walls]
S = [[b-n[z] for z in Z] for n, b in walls]


def table(atoms):
    assert all(min(u) >= 0 and min(v) >= 0 for u, v in atoms)
    return [[sum(u[f]*v[z] for u, v in atoms) for z in Z] for f in range(len(S))]


def old_pair(i, j, t):
    den = 1+t+t*t
    u, v = [0]*len(S), [0]*3
    u[i], u[j] = 1+t, 1
    v[i], v[j] = (1+t)/den, 1/den
    return u, v


def supplements(e, emerge):
    for z in Z:
        u = [int(f == z)*e*emerge if f in Z else S[f][z]-e*marked[f]
             for f in range(len(S))]
        yield u, unit(z, 3)


def contrast(M):
    return sum((1 if i == j else -1)*M[i][j] for i in Z for j in Z)


def rotation(t):
    e = t*t/(1+t+t*t)
    goal = [[x-e*m for x in row] for m, row in zip(marked, S)]
    rot = [old_pair(i, j, t) for i, j in edges]
    flat = [([x*(1-e) for x in u], v)
            for u, v in [old_pair(i, j, Q(0)) for i, j in edges]]
    assert table(rot+list(supplements(e, False))) == goal
    assert table(flat+list(supplements(e, True))) == goal
    assert contrast(goal) == 3*e
    assert contrast(table(flat)) == 0
    assert contrast(table(rot)) == 3*e
    assert all((u[i]-u[j])*(v[i]-v[j]) == e for (i, j), (u, v) in zip(edges, rot))


def probe_path(a, b, sign):
    # Centred displacements with two mutually orthogonal pairs of signs.
    e = a*b
    atoms = list(supplements(e, False))
    for (i, j), change in zip(edges, (1, -1, 0)):
        g = Q(-1, 4)+sign*change*Q(1, 8)
        for x, y in product((-1, 1), repeat=2):
            u, v = [0]*len(S), [0]*3
            for l, orientation in ((i, 1), (j, -1)):
                u[l] = (1+a*(x+y*orientation))/4
                v[l] = 1-b*(Q(3, 4)*x+g*y*orientation)
            atoms.append((u, v))
    T = table(atoms)
    D = [[(x-y)/e for x, y in zip(old, new)] for old, new in zip(S, T)]
    assert all(sum(row) == 3*m for m, row in zip(marked, D))
    assert all(sum(col) == sum(marked) for col in zip(*D))
    assert sum(D[i][i] for i in Z) == 3
    assert all(all(x > 0 if m else x == 0 for x in row) for m, row in zip(marked, D))
    return D


def simplex():
    # Rows of selected columns at the sharp box endpoints, with cancelling signs.
    count = 0
    for t in range(1, 5):
        for u in product((-1, 1), repeat=t):
            for c in product((-1, 0, 1), repeat=t):
                h = Q(3*t-sum(c), 2*t)
                left = [1+x for x in u]+[t-sum(u)]
                right = [x+h for x in c]+[h]
                assert min(left+right) >= 0
                assert dot(left, right) == 3*t+dot(u, c)
                count += 1
    return count


def main():
    assert marked == [1]*16+[0]*19
    assert S[:3] == [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
    count = 0
    for (n, rhs), m in zip(walls, marked):
        assert rhs == max(n[:3])+sum(max(0, -x) for x in n)
        qmax = max(n[:3])+Q(1, 2)*sum(max(0, -x) for x in n)
        assert qmax <= rhs-m*Q(1, 2)
        for word in words:
            assert 6*qmax-dot(n, word) <= 6*rhs
            count += 1
    ts = [Q(0), Q(1), Q(9, 2)]+[Q(1, 2**j) for j in range(1, 20)]
    for t in ts:
        rotation(t)
    for t in ts[3:]:
        p, q = [probe_path(t, t*t, s) for s in (-1, 1)]
        assert p != q
        assert all(x+y == 2*m for m, l, r in zip(marked, p, q)
                   for x, y in zip(l, r))
    print(f"{len(walls)} facets, {sum(marked)} marked, {count} translated walls")
    print(f"{len(ts)} scales for both six-term paths, {len(ts)-3} exact probe mixtures")
    print(f"{simplex()} signed correction cells")


if __name__ == "__main__":
    main()
