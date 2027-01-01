"""Exact checks on the stated common-winner mixtures and a box control."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def pairs(A):
    return combinations(sorted(A), 2)


def b(r, s, t, V, i, j):
    v, w = i in V, j in V
    return 2*t*(1-s) + r*(s-t)*(v+w) + r*(r-1)*v*w


def g(s, t, j):
    return t*(1-s) + (s-t)*j + comb(j, 2)


def box():
    edges = list(pairs(range(6)))
    d = len(edges)
    z = (1, -1) + (0,)*(d-2)
    losses = [[g(s, t, bits[i] + bits[j]) for i, j in edges]
              for s, t, *bits in product((0, 1), repeat=8)]
    assert min(map(min, losses)) == 0 and max(map(max, losses)) == 3
    for k in (2, 3):
        assert [int(k == i) for i in range(d)] in losses
    # At -e_3 the third coordinate is already at its lower bound.
    omitted = [0, 0, -1] + [0]*(d-3)
    assert omitted[4] == 0
    for scale in (1, 6, 10**40):
        assert scale*omitted[2] - 1 < -scale
    # Two different outward words at the shared face. Maximize w=e_5.
    y = (0, -1, -1, -1) + (0,)*(d-4)
    preimages = 0
    for a in range(9):
        t = F(a, 8)
        v = [t, 1-t, 1, 1] + [0]*(d-4)
        assert all(0 <= e <= 1 for e in v)
        assert tuple(t*w-e for w, e in zip(z, v)) == y
        assert y[4] == 0 and y[2] == y[3] == -1
        preimages += 1
    tests = marks = 0
    for S in [(i,) for i in range(d)] + [(0, 1)]:
        for sig in (1, -1):
            directed = [sig*sum(row[i] for i in S) for row in losses]
            mark = min(directed) < 0
            marks += mark
            assert mark == (sig < 0)
            support = max(0, sig*sum(z[i] for i in S))
            big = support + mark*len(S)
            small = support + mark*F(len(S), 2)
            assert small <= big - mark*F(1, 2)
            for loss in directed:
                assert 6*small-loss <= 6*big
                tests += 1
    print('box:', tests, 'checks,', marks, 'marks,', preimages, 'preimages')


def layer(r):
    labels = range(3*r)
    masks = list(map(frozenset, combinations(labels, r)))
    V = masks[0]
    O = frozenset(labels) - V
    E = list(pairs(labels))
    d = len(E)
    U = 1 << (((12*r+2)**2-1).bit_length())
    C = 32*d*U + 2
    buckets = [[A for A in masks if len(A & V) == j] for j in range(3)]
    data = [(len(A & V), tuple(pairs(A))) for A in masks]
    v = {e: sum(F(sum(set(e) <= A for A in group), 2*len(group))
                for group in buckets[1:]) for e in E}
    # One nearby outward direction. No assertion that it is itself a ray.
    y = v.copy()
    y[(0, r)] += max(v.values())/C
    assert max(abs(y[e]/max(y.values())-v[e]/max(v.values())) for e in E) <= F(2, C)
    assert min(y.values()) > 0
    cases = marked = swaps = direct = 0

    def verify(u, fixture=None):
        nonlocal cases, marked, direct
        S = sum(map(abs, u.values()))
        totals = [0]*3
        for A, (hits, edges) in zip(masks, data):
            value = sum(u[e] for e in edges)
            assert value >= 0
            if fixture is not None:
                s, t, W = fixture
                assert value == r*(r-1)*g(s, t, len(W & A))
                direct += 1
            if hits <= 2:
                totals[hits] += value
        m = [F(t, len(G)) for t, G in zip(totals, buckets)]
        assert S <= 43*d*sum(m)
        assert sum(v[e]*u[e] for e in E) == (m[1]+m[2])/2
        bad = sum(y[e]*u[e] for e in E) < 0
        if bad:
            marked += 1
            assert C*(m[1]+m[2]) <= 4*S
            assert 172*d*(m[0]/2 - m[1]) >= S
        cases += 1
        return bad

    # One instance per label set for r=3. For r=4 use orbit representatives
    # under the stabilizer of V and of the perturbed cross edge.
    if r == 3:
        words = [frozenset(i for i, bit in enumerate(bits) if bit)
                 for bits in product((0, 1), repeat=3*r)]
    else:
        words = [frozenset(list(range(1, l+1))+list(range(r+1, r+h+1))+
                           [k for k, z in [(0, a), (r, c)] if z])
                 for l, h, a, c in product(range(r), range(2*r), (0, 1), (0, 1))]
    for W, s, t in product(words, range(2), range(2)):
        bad = verify({e: b(r, s, t, W, *e) for e in E}, (s, t, W))
        if s == 0 and t == 1 and W == V:
            assert bad
    # Extra real-direction fixtures, independent of word scale.
    for k in range(1, 13):
        u = {e: (k*(i+3)*(j+1)+i-j) % 31 - 16 for e in E for i, j in [e]}
        low = min(sum(u[e] for e in J) for _, J in data)
        u = {e: comb(r, 2)*a-low for e, a in u.items()}
        verify(u)
        verify({e: u[e]+10**20*b(r, 0, 1, V, *e) for e in E})
    # Check the swap identity on every ordered quadruple, one outside filler.
    def score(A):
        return sum(u[e] for e in pairs(A))
    def c(i, j):
        return u[tuple(sorted((i, j)))]
    for i, j, h, l in permutations(labels, 4):
        if h not in O or l not in O:
            continue
        T = sorted(O-{i, j, h, l})[:r-2]
        assert len(T) == r-2
        assert (score(T+[i, j])-score(T+[h, j])-score(T+[i, l])+score(T+[h, l])
                == c(i, j)-c(h, j)-c(i, l)+c(h, l))
        swaps += 1
    print('r =', r, ':', direct, 'direct entries,', cases, 'arrays,', marked,
          'outward,', swaps, 'two-swap identities')


if __name__ == '__main__':
    box()
    for r in (3, 4):
        layer(r)
