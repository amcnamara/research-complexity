"""Counts, diagonal completion, and common-component recovery. Exact tests."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys

from merge import inverse

here = Path(__file__).resolve()
sys.path.insert(0, str(here.parents[1] / "cc-rational-ordered"))
from boxes import base, edge, total  # noqa: E402


def counts(r, F, markers, blocks):
    """Independent formula for all pair counts of a hidden single layer."""
    n = 3*r
    p = len(F)
    A = len(markers)
    q = n-p
    c = [comb(p, r-i) for i in range(5)]
    T = sum(len(a)*len(b) for a, b in blocks)
    par = {}
    for j, block in enumerate(blocks):
        for side in (0, 1):
            a, b = block[side], block[1-side]
            for i in a:
                par[i] = (j, side, len(a), len(b))
    assert set(par).isdisjoint(markers | F)
    assert len(par)+A == q
    N = {
        1: A,
        2: comb(A, 2)+A*len(par)+T,
        3: T*(q-2) - sum(len(a)*comb(len(b), 2)+len(b)*comb(len(a), 2)
                         for a, b in blocks),
        4: sum(comb(len(a), 2)*comb(len(b), 2) for a, b in blocks)
        + sum(len(a)*len(b)*len(u)*len(v)
              for (a, b), (u, v) in combinations(blocks, 2)),
    }
    result = {}
    weights = {i: [1, q-1, T, 0] for i in markers}
    for i, (_, _, s, t) in par.items():
        weights[i] = [0, A+t, t*(q-2)-comb(t, 2)+T-s*t,
                      t*(T-s*t)+(s-1)*comb(t, 2)]
    assert all(sum(row[k-1] for row in weights.values()) == k*N[k] for k in N)
    ff = sum(N[k]*comb(p-2, r-k-2) for k in N if r-k >= 2)
    filler = {i: sum(row[k-1]*comb(p-1, r-k-1) for k in N if r-k >= 1)
              for i, row in weights.items()}
    for i, j in combinations(range(n), 2):
        if i in F and j in F:
            val = ff
        elif i in F or j in F:
            val = filler[i if j in F else j]
        elif i in markers and j in markers:
            val = c[2]
        elif i in markers or j in markers:
            val = c[2]+c[3]*par[i if j in markers else j][3]
        else:
            a, x, s, t = par[i]
            b, y, _, l = par[j]
            if a != b:
                val = (t+l)*c[3]+t*l*c[4]
            elif x == y:
                val = t*c[3]+comb(t, 2)*c[4]
            else:
                val = c[2]+(q-2)*c[3]+(T-s-t+1)*c[4]
        result[i, j] = val
    return result


def observed(r, F, marker_pair, Y, abc):
    """Only the word, candidate core, two marker labels and scalar rule."""
    a, b = marker_pair
    ext = set(range(3*r))-F
    p, q = len(F), len(ext)
    c2, c3 = (comb(p, r-j) for j in (2, 3))
    B = Y[edge(a, b)]
    U = {i: Y[edge(a, i)]-B for i in ext-{a}}
    I = sorted(i for i in U if 2*c2*U[i] > c3*B)
    A = q-len(I)
    V = Q(sum(U[i] for i in I), 2)
    alpha, beta, gamma = map(Q, abc)
    K = {i: {j: Q(Y[edge(i, j)]-U[i]-U[j]) for j in I if j != i} for i in I}
    for i in I:
        h = Q(sum(Y[edge(i, j)] for j in range(3*r) if j != i), r-1)
        R = sum(Y[edge(i, j)] for j in ext-{i})
        N2 = A*B+Q(c2, c3)*U[i]
        N3, N4 = 3*h-2*N2-R, R+N2-2*h
        W = (2*q-3)*U[i]+2*V-2*N3
        second = alpha*Q(c3, c2)*B+beta*U[i]+gamma*W
        D = (Q(c2, c3)+q-1)*U[i]-second+N4
        K[i][i] = D-2*U[i]
    return K


def oriented(block):
    U, V = block
    assert U and V and U.isdisjoint(V)
    return tuple(map(frozenset, (U, V) if min(U) < min(V) else (V, U)))


def recover(K, scale, anchors=()):
    """One candidate from the enumeration. Each anchor is a signed class."""
    X = set().union(*(A | B for A, B in anchors))
    R = sorted(set(K)-X)
    J = inverse([[int(i == j)+scale*K[i][j] for j in R] for i in R])
    out = set()
    for a, row in zip(R, J):
        if a in set().union(*(A | B for A, B in out)):
            continue
        keep = [(i, t) for i, t in zip(R, row) if 2*len(K)*abs(t) > 1]
        if keep:
            out.add(oriented(({i for i, t in keep if t > 0}, {i for i, t in keep if t < 0})))
    for A, B in anchors:
        v = [scale*(sum(K[i][j] for j in B)-sum(K[i][j] for j in A)) for i in R]
        z = [sum(a*b for a, b in zip(row, v)) for row in J]
        assert all(abs(x-round(x)) < Q(1, 4) and abs(round(x)) <= 1 for x in z)
        out.add(oriented((A | {i for i, t in zip(R, z) if round(t) == 1},
                          B | {i for i, t in zip(R, z) if round(t) == -1})))
    assert sum(len(A)+len(B) for A, B in out) == len(K)
    return out


def positive(A):
    """Check a rational positive semidefinite form by exact squares."""
    rank = 0
    while A:
        a = A[0][0]
        assert a >= 0
        if not a:
            assert not any(A[0])
            A = [row[1:] for row in A[1:]]
        else:
            v = A[0][1:]
            A = [[x-y*z/a for x, z in zip(row[1:], v)] for row, y in zip(A[1:], v)]
            rank += 1
    return rank


def direct(r, F, markers, blocks):
    """Centered matrix and signless Laplacian from hidden blocks for checking."""
    p = len(F)
    q = 3*r-p
    c2, c3, c4 = (comb(p, r-j) for j in (2, 3, 4))
    T = sum(len(a)*len(b) for a, b in blocks)
    Y = counts(r, F, markers, blocks)
    L = {i: set(b) for block in blocks for a, b in (block, block[::-1]) for i in a}
    K = {i: {j: Q(Y[edge(i, j)]-(len(L[i])+len(L[j]))*c3)
             for j in L if i != j} for i in L}
    for i in L:
        t = len(L[i])
        s = len(L[next(iter(L[i]))])
        S = t*c3+comb(t, 2)*c4
        O = c2+(q-2)*c3+(T-s-t+1)*c4
        K[i][i] = Q(t*O-(s-1)*S+(s-t)*t*c3-2*t*c3)
    assert all(sum(K[i][j] for j in a) == sum(K[i][j] for j in b)
               for a, b in blocks for i in K)
    assert positive([[K[i][j] for j in K] for i in K]) == len(K)-len(blocks)
    positive([[K[i][j]-c2*(len(L[i]) if i == j else int(j in L[i])) for j in K]
              for i in K])
    return K

def checks():
    r = 6
    markers = {0, 1}
    trials = 0
    for s, t, a, b in product(range(1, 6), repeat=4):
        if s+t+a+b > 8:
            continue
        k = 2
        layout = []
        for i, j in ((s, t), (a, b)):
            layout.append((set(range(k, k+i)), set(range(k+i, k+i+j))))
            k += i+j
        F = set(range(k, 3*r))
        Y = counts(r, F, markers, layout)
        assert Y == base(r, F, markers, layout)
        K = direct(r, F, markers, layout)
        if s+t == a+b:
            assert K == observed(r, F, (0, 1), Y, (0, 2*(s+t), -1))
        if len({s, t, a, b}) <= 2:
            x, y = min(s, t, a, b), max(s, t, a, b)
            assert K == observed(r, F, (0, 1), Y, (-x*y, x+y, 0))
        trials += 1
    return trials


def overlaps():
    rng = Random(701)
    r = 17
    n = 3*r
    markers = {0, 1, 2}
    F = set(range(27, n))
    delta = {e: rng.randrange(-500, 501) for e in combinations(range(n), 2)}
    weight = 1 << 245
    Q0 = weight*min(comb(len(F), r-i) for i in range(5))
    assert max(map(abs, delta.values())) * n**30 <= Q0
    scale = Q(1, 1 << (Q0.bit_length()-1))*n**6
    success = 0
    for sizes in ([(1, 1)]*12, [(1, 3)]*6, [(3, 1), (2, 2), (1, 3)]*2):
        for extra in (False, True):
            layers = []
            truth = []
            k = 3
            for s, t in sizes:
                truth.append((set(range(k, k+s)), set(range(k+s, k+s+t))))
                k += s+t
            A0, B0 = truth[0]
            if extra:
                # Merge two blocks and split them into unequal sides in
                # the new layout. The original rule may fail on this set.
                A1, B1 = truth[1]
                truth[:2] = [(A0 | A1, B0 | B1)]
            for step in range(3):
                layout = list(truth)
                if extra and step < 2:
                    layout[:1] = [(A0, B0), (A1, B1)]
                layers.append((weight << step, counts(r, F, markers, layout)))
            Y = total(*layers, (1, delta))
            rule = (0, 2*sum(sizes[0]), -1)
            K = observed(r, F, (0, 1), Y, rule)
            anchors = []
            if extra:
                # Guess the small exceptional set. Use all its labels
                # here, and force extension to one further visible block.
                anchors = [truth[0], ({min(truth[1][0])}, set())]
            assert recover(K, scale, anchors) == set(map(oriented, truth))
            success += 1
    # Balanced layers with no common size and arbitrary regrouping.
    layouts = []
    live = []
    for k in range(3, 27, 8):
        live.append((set(range(k, k+4)), set(range(k+4, k+8))))
    for step, width in enumerate((1, 2, 4, 1, 2)):
        layout = []
        for A, B in live:
            a, b = sorted(A), sorted(B)
            rng.shuffle(a)
            rng.shuffle(b)
            for t in range(0, len(A), width):
                layout.append((set(a[t:t+width]), set(b[t:t+width])))
        layouts.append((weight << step, counts(r, F, markers, layout)))
    Y = total(*layouts, (1, delta))
    K = observed(r, F, (1, 2), Y, (0, 0, Q(1, 3)))
    assert recover(K, scale) == set(map(oriented, live))
    return success+1


if __name__ == "__main__":
    print("verified count matrices and lower bounds", checks())
    print("perturbed visible-component recoveries", overlaps())
