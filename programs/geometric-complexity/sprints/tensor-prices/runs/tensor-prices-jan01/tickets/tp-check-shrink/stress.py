"""Exact adversarial checks for the finite marked block. Run without -O."""
from fractions import Fraction as Q
from itertools import product


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def transpose(a):
    return list(zip(*a, strict=True))


def combine(weights, vectors):
    return [dot(weights, col) for col in transpose(vectors)]


def extend(rows):
    # An additional marked row with a negative affine coefficient.
    return rows + [combine([1, Q(1, 2), Q(-1, 2)], rows)]


edges = [(0, 1), (1, 2), (2, 0), (0, 1)]
p, labels = 5, [0, 0, 1, 2, 3, 3]
I, D, Z = range(p), range(len(labels)), range(3)
# The fourth slot repeats the first. The fifth vanishes on the marked block.
# X provides left coordinates, V right coordinates, W the excess coefficients.
X = extend([[2, -1, 0, 3, 2, -1],
            [-1, 1, 3, 0, -1, 1],
            [0, 0, 3, 3, 0, 0]])
V = [[6, 0, 0], [15, -6, 0], [0, 1, 1], [1, 0, 1],
     [0, 6, 0], [-6, 15, 0]]
W = extend([[2+3*(i == j) for j in Z] for i in Z])
F = range(len(X))
pos = [[int(f in edge or f == 3) for edge in edges] + [0] for f in F]
neg = [[int(z not in edge) for edge in edges] + [int(z == 1)] for z in Z]


def signed(i, f, z):
    return sum(X[f][a]*V[a][z] for a in D if labels[a] == i)


def atom_checks():
    def det(i):
        return signed(i, 0, 0)*signed(i, 1, 1)-signed(i, 0, 1)*signed(i, 1, 0)

    assert det(0) == -36 and det(3) == 36
    for f, z in product(F, Z):
        assert sum(signed(i, f, z) for i in I) == 1 + W[f][z]
        assert W[f][z] >= 0
        for a in D:
            assert pos[f][labels[a]] or X[f][a] == 0
            assert not neg[z][labels[a]] or V[a][z] == 0
    # Include two unmarked rows with positive and zero old entries.
    rows = range(6)
    u = [[Q((f+1)*pos[f][i], 2**(101+i)) for i in I] for f in F]
    u += [[3, 0, 1, 0, 8], [0, 7, 0, 2, 1]]
    v = [[Q((1-neg[z][i])*(i+1), 2**(79+z)) for z in Z] for i in I]
    old = [[dot(u[f], col) for col in transpose(v)] for f in rows]
    assert min(min(old[f]) for f in F) > 0
    factors = []
    for i in I:
        indices = [a for a in D if labels[a] == i]
        n = 1+len(indices)
        for a in [None]+indices:
            left, right = [], []
            for f in rows:
                b = X[f] if f in F else [0]*len(labels)
                slope = -sum(b[j] for j in indices) if a is None else b[a]
                left.append((u[f][i], slope))
            for z in Z:
                avg = Q(sum(V[j][z] for j in indices), n)
                right.append((v[i][z]/n, avg-(0 if a is None else V[a][z])))
            factors.append((left, right))
    assert len(factors) == p+len(D)
    bound = min(-Q(base)/slope for pair in factors for part in pair
                for base, slope in part if slope < 0)
    assert bound > 0

    def at(t):
        return [([b+t*h for b, h in l], [b+t*h for b, h in r]) for l, r in factors]

    assert min(min(vec) for pair in at(2*bound) for vec in pair) < 0
    checked = 0
    for t in [0, bound, bound/2, bound/17, bound/2**231]:
        atoms = at(t)
        for z in Z:
            atoms.append(([t*t*W[f][z] if f in F else 0 for f in rows],
                          [int(j == z) for j in Z]))
        assert len(atoms) == p+len(D)+len(Z)
        assert min(min(vec) for pair in atoms for vec in pair) >= 0
        for f, z in product(rows, Z):
            assert sum(l[f]*r[z] for l, r in atoms) == old[f][z]-t*t*(f in F)
            checked += 1
    # A distinct endpoint example. A is constant, and at e=1 the entire
    # marked row vanishes while an unmarked row still requires one product.
    for f, z in product(range(2), repeat=2):
        assert int(f == 0)+int(f == 1)*z-int(f == 0) == f*z
    print("shifted entries, products at each scale:", checked, len(atoms))

def gate_checks():
    # The cone can also have a free line. Add two opposite generators
    # on a fourth coordinate, invisible to all three separating readings.
    def image(a):
        return [sum(a[d]*V[d][z] for d in D)-a[6+z] for z in Z]+[a[9]-a[10]]

    A = [X[f]+W[f]+[1, 1] for f in F]
    coeff = extend([[int(j == i) for j in Z] for i in Z])
    h = [sum(map(abs, c)) for c in transpose(coeff)]
    L, H = 1+sum(h), combine(h, A[:3])
    vertices = [[L*a-b for a, b in zip(row, H)] for row in A[:3]]
    target = [1, 1, 1, 0]
    assert all(image(b) == target for b in vertices+A)
    M = max(abs(row[d]) for row in A for d in D)

    def weights(c):
        return [Q(x+t)/L for x, t in zip(c, h)]

    def slacks(x, a):
        return ([M*x[labels[d]]-a[d] for d in D]+
                [M*x[labels[d]]+a[d] for d in D]+a[6:])

    for f in F:
        w = weights(coeff[f])
        a = combine(w, vertices)
        assert sum(w) == 1 and min(w) >= 0 and a == A[f]
        assert min(slacks(pos[f], a)) >= 0
    # A linear identity on the three basis weights certifies the
    # rejection for EVERY feasible nonnegative combination.
    for z in Z:
        dual = ([max(V[d][z], 0) for d in D]+[max(-V[d][z], 0) for d in D]+
                [int(z == j) for j in Z]+[0, 0])
        assert min(dual) >= 0
        for a in vertices:
            assert dot(dual, slacks(neg[z], a)) == -1
        assert dot(dual, slacks(neg[z], [0]*11)) == 0
    # Remove just the third cone sign. A rejected input then scores one.
    bad = weights([1, 1, -1])
    assert min(bad) >= 0 and sum(bad) == 1
    holes = slacks(neg[2], combine(bad, vertices))
    assert [i for i, e in enumerate(holes) if e < 0] == [2*len(D)+2]
    assert holes[2*len(D)+2] == -1
    print("simplex accepts, certified rejects, spurious score after deletion:",
          len(F), len(Z), sum(bad))


def dual_checks():
    # A separate gate. Mixed-sign offsets, a redundant upper bound,
    # a free nonnegative variable and two types of nonpositive optima.
    tiny = Q(1, 2**263)
    B = [[1, 0, -1, 0], [0, -1, 0, 0], [0, 1, 0, 0], [1, 0, 0, 0]]
    b = [0, -3, 5, 12]
    U = [[2, 2, 2, 0, 1]]+[[0]*p for _ in range(3)]
    c = [tiny, -tiny, -2*tiny, 0]
    dual = [tiny, tiny, 0, 0]
    price = [dot(dual, a) for a in transpose(U)]
    reduced = [dot(dual, a)-r for a, r in zip(transpose(B), c)]
    assert min(dual+price+reduced) >= 0

    def rhs(x):
        return [d+dot(r, x) for d, r in zip(b, U)]

    def slack(x, w):
        return [rr-dot(r, w) for r, rr in zip(B, rhs(x))]

    for x in pos+neg:
        for free in (0, 2**350):
            opt = [rhs(x)[0], 3, 0, free]
            assert min(opt+slack(x, opt)) >= 0
            assert dot(c, opt) == dot(dual, rhs(x))
    assert {dot(dual, rhs(y)) for y in neg} == {0, -tiny}
    for x, y in product(pos, neg):
        # Use suboptimal feasible accepts to exercise both slack payments.
        w = [rhs(x)[0]-Q(1, 4), Q(25, 8), Q(1, 8), 13]
        r, alpha, beta = slack(x, w), dot(c, w), dot(dual, rhs(y))
        assert min(w+r) >= 0 and alpha > 0 >= beta
        d = [x[i]*(1-y[i])*price[i]/alpha for i in I]
        extra = ([w[j]*reduced[j]/alpha for j in range(len(w))]+
                 [r[j]*dual[j]/alpha for j in range(len(r))]+
                 [(1-x[i])*y[i]*price[i]/alpha for i in I]+[-beta/alpha])
        assert min(d+extra) >= 0 and sum(d) == 1+sum(extra)
        assert len(d+extra) == len(B)+len(c)+2*p+1
        assert dot(w, reduced) > 0 and dot(r, dual) > 0
    print("dual comparisons and total products per decomposition:", len(F)*len(Z), len(d+extra))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    atom_checks()
    gate_checks()
    dual_checks()
