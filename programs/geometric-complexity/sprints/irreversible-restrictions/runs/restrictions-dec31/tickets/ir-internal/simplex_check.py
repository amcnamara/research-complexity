"""Exact finite checks of the supplied graph and each directional execution.
Use seven parent bits for exhaustive score identities, including the one
register bit needed for the two selected weights. No minimization assumption.
"""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

n, m = 6, 7
z = n
Y = range(3, 6)
pairs = list(combinations(Y, 2))
raw = [(i, i) for i in range(m)] + list(combinations(range(m), 2))
D = len(raw)
d = sum(j == z for i, j in raw)
R = len(pairs)-1
eta = F(1, 2*d)
words = [tuple(ij for ij in raw if x[ij[0]] and x[ij[1]])
         for x in product((0, 1), repeat=m)]
rng = Random(818)
count = [0, 0]
# columns for the parent, two probes, base derivative, two derivatives,
# combined graph, and same graph with one internal comparison tree restored.
P, A, B, BASE, DA, DB, MIX, FIX = range(8)


class Wire(tuple):
    def __add__(self, y):
        return Wire(a+b for a, b in zip(self, y))

    def __neg__(self):
        return Wire(-a for a in self)

    def __sub__(self, y):
        return self+(-y)

    def __rmul__(self, c):
        return Wire(c*a for a in self)


zero = Wire([0]*8)


def H(v):
    count[0] += 1
    t = sum(v[j] != 0 for j in (A, B))
    s = sum(v[j] > 0 for j in (A, B))
    count[1] += t == 1
    out = [max(x, 0) for x in v]
    for i, j in ((DA, A), (DB, B)):
        if v[j] != 0:
            out[i] = v[i] if v[j] > 0 else 0
    for i in (MIX, FIX):
        out[i] = (1-t)*out[i]+s*v[i]
    return Wire(out)


def square(j):
    q = dict.fromkeys(raw, 0)
    q[z, z] = -1
    q[0, z], q[0, 0] = 2*j, -j
    return q


def retract(w, j):
    # Free auxiliary coordinates of the normal are (i,z). The basis
    # perturbs q_j by eta in each except (z,z), then by minus their sum.
    q = square(j)
    alpha = -w[z, z]
    v = [(1/eta)*(w[i, z]-q[i, z]*alpha) for i in range(n)]
    end = F(1, d)*(alpha-sum(v, zero))
    coeff = [a+end for a in v]+[end]
    t = end
    for x in coeff[:-1]:
        t = t-H(t-x)
    cap = 2*H(t)
    new = [x-H(x)+H(x-cap) for x in coeff]
    total = sum(new, zero)
    out = dict(w)
    out[z, z] = -total
    for i in range(n):
        out[i, z] = q[i, z]*total+eta*(new[i]-new[-1])
    # Preserve the restriction to z=0 or z=x_0.
    if j:
        for i in range(n):
            out[0, i] = w[0, i]+w[i, z]-out[i, z]
        out[0, 0] += w[z, z]-out[z, z]
    return out


def scores(w, col):
    return [sum(w[i][col] for i in word) for word in words]


def run(parent, u):
    count[:] = [0, 0]
    q0, q1 = square(0), square(1)
    w = {i: Wire([parent[i], q0[i], q1[i]]+[u[i]]*5) for i in raw}
    a = -w[z, z]-w[0, z]
    left = H(a)
    right = left-a
    w = retract(retract(w, 0), 1)
    assert max(scores(w, P)) == max(sum(parent[i] for i in word) for word in words)
    assert all(w[i][A:] == (0, 0)+(u[i],)*5 for i in raw)
    # One extra comparison in the child only, outside the parent count.
    penalty = max(0, F(u[3, 3], 3))
    for i in ((z, z), (1, z)):
        w[i] = Wire(w[i][:3]+(-penalty,)*5)
    t = F(1, 3)*w[3, 3]
    r = ray()
    tolerance = F(1, 16*D)*t
    dev = [w[i]-r[i]*t for i in raw]
    guard = H(t-16*sum((H(x-tolerance)+H(-x-tolerance) for x in dev), zero))
    shrunk = {i: H(x-4*guard)-H(-x-4*guard) for i, x in w.items()}
    assert all(x[A] == x[B] == 0 for x in shrunk.values())
    # Arbitrary old copy. Every gap is tied at both centers by homogeneity.
    # For these small identities use the literal maximum of the word scores.
    fallback = Wire(max(scores(shrunk, j)) for j in range(8))-(4*D)*guard
    leaves = [w[i, i]+w[j, j]+w[i, j] for i, j in pairs]
    start = count.copy()
    top = leaves[0]
    for leaf in leaves[1:]:
        gap = top-leaf
        combined = H(H(gap+left)-left+right)-right
        top = leaf+Wire(combined[:FIX]+(max(gap[FIX], 0),))
    assert [x-y for x, y in zip(count, start)] == [2*R, 2*R]
    assert top[MIX] == leaves[0][MIX]
    assert top[FIX] == max(v[FIX] for v in leaves)
    out = top+H(fallback-top)
    assert count[0] == 6*d+4*D+2*R+3
    assert out[P] == max(scores(w, P))
    truth = max(sum(u[i] for i in word) for word in words)
    assert all(out[i] == truth for i in (BASE, DA, DB, FIX))
    assert out[MIX] == max(fallback[MIX], leaves[0][MIX])
    if guard[FIX] > 0 and all(x[FIX] == 0 for x in shrunk.values()):
        assert out[FIX] == top[FIX]
    return out[MIX] != truth, guard[P] > 0, guard[FIX] > 0


def ray():
    return {(i, j): (3 if i in Y else -1) if i == j
            else -2 if i in Y and j in Y else -1 if (i, j) == (1, z) else 0
            for i, j in raw}


if __name__ == "__main__":
    stats = []
    for trial in range(72):
        par = {i: rng.randrange(-4, 5) for i in raw}
        u = {i: (rng.randrange(-4, 5) if i[1] < z else 0) for i in raw}
        if trial % 3 == 0:
            par = ray()
            u = {i: (x if i[1] < z else 0) for i, x in par.items()}
            u[pairs[(trial//3) % 3]] += F(1, 64*D)
        elif trial % 3 == 1:
            q = square(trial % 2)
            par = {i: q[i]+F(par[i], 100000) for i in raw}
        stats.append(run(par, u))
    print("trials, mixed failures, parent patches, child patches", len(stats),
          *map(sum, zip(*stats)))
    print("wrapper, unique hits", *count)
    assert sum(a for a, _, _ in stats) >= 16
