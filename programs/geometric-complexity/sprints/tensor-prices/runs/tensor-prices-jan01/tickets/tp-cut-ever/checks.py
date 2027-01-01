"""Exact finite checks for the mixed table, the anchor face and the tie construction."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def mixed_columns():
    # Visible scores from two distinct pair readings. Give each physical point
    # its own ignored coordinate, making all five vertices of a simplex.
    rows = list(product(range(5), repeat=2))
    # Each pair of quarter frequencies is a law on the four pure pair patterns.
    masks = ({1, 3, 5}, {1, 3, 4}, {1, 2, 3, 4}, {1, 2, 5})
    masks = tuple(a | set(range(6, 6 + 6 - len(a))) for a in masks)
    winners = [0, 1, 2]
    seen = set()
    checks = 0
    for a, b in rows:
        p, q = F(a, 4), F(b, 4)
        weights = ((1-p)*(1-q), (1-p)*q, p*q, p*(1-q))
        assert sum(weights) == 1 and min(weights) >= 0
        assert all(len(A) == 6 for A in masks)
        def pair(i, j):
            return sum(w for A, w in zip(masks, weights) if {i, j} <= A)
        assert (pair(1, 2), pair(3, 4)) == (p, q)
        loss = [0, p, q, 1, pair(2, 4)]  # zero, two pairs, empty mode 01, one pair
        mid = (p+q)/2
        v = [p, q, mid, mid-F(1, 8), mid-F(1, 8)]
        T = [max(v) - z for z in v]
        seen.update(i for i, t in enumerate(T) if not t)
        J = {("T", i): t for i, t in enumerate(T)}
        J.update({(x, i): m + T[i] for x, m in enumerate(loss) for i in winners})
        for L in (1, 2, 17):
            for i, t in enumerate(T):
                for x, m in enumerate(loss):
                    coefs = {("T", i): L if x == 0 else L-1}
                    if x:
                        if i in winners:
                            coefs[x, i] = 1
                        else:
                            coefs[x, 0] = coefs[x, 1] = F(1, 2)
                    assert min(coefs.values()) >= 0
                    y = sum(z * J[key] for key, z in coefs.items())
                    target = m + L*t
                    assert 0 <= target-y <= F(target, L)
                    assert target-y == (0 if i in winners or not x else F(1, 8))
                    # Adjoin a segment [0,p-q] at scale 7, both endpoints.
                    for bit in (0, 1):
                        deficits = (max(0, p-q), max(0, q-p))
                        added = 7*(max(0, p-q)-bit*(p-q))
                        assert added == 7*deficits[bit]
                        assert 0 <= target+added-(y+7*deficits[bit]) <= F(target+added, L)
                        checks += 1
    assert seen == set(winners)
    print("Mixed-table and added-segment entries:", checks)


def bank():
    m, r = 4, 6
    anchor = (1 << r)-1
    filler = 3
    pins = (4, 1, 3)
    def loss(hits):
        return (hits-1)*(hits-2)//2
    assert all(loss((anchor & j).bit_count()) == 0 for j in pins)
    cases = 0
    # By relabeling the outside positions any fixed small mask has this form.
    C = (1 << m)-1
    for V in range(1 << (3*m)):
        for s, t in product((0, 1), repeat=2):
            upgraded = (V << r) | pins[s+1-t]
            assert loss((upgraded & anchor).bit_count()) == 0
            assert loss((upgraded & ((C << r) | filler)).bit_count()) == loss(
                (C & V).bit_count()+s+1-t)
            cases += 1
    # Basis for pulling back the large linear readings, on every small mask.
    for mask in combinations(range(3*m), m):
        pairs = list(combinations(mask, 2))
        assert F(len(pairs), comb(m, 2)) == 1
        for i in range(3*m):
            assert F(sum(i in pair for pair in pairs), m-1) == int(i in mask)
    print("All words at a canonical anchor direction:", cases, "small masks:", comb(3*m, m))


def price_patch():
    # r=3 suffices for the hull construction. Use actual 3-mask laws on
    # nine labels to realize the entire box [-6,6]^(d-2), including a switch
    # of the old face outside the smaller guarded box.
    labels = set(range(1, 10))
    pairs = list(combinations(sorted(labels), 2))
    masks = [set(A) for A in combinations(sorted(labels), 3)]
    face = [A for A in masks if not {1, 2} <= A]
    n = len(face)
    assert pairs[0] == (1, 2) and pairs[-1] == (8, 9)
    variables = pairs[1:-1]
    def read(weights):
        return tuple(sum(w for w, A in zip(weights, face) if set(e) <= A) for e in pairs)
    def exchange(a, b, c, omit):
        # D_c = e_ac - e_bc. A triple swap at t gives D_c + D_t.
        # Adding two swaps and subtracting the swap on their two auxiliaries
        # yields 2 D_c, entirely within the pair-zero face.
        t, u = sorted(labels - {a, b, c, omit})[:2]
        delta = [0]*n
        for i, j, sign in [(c, t, 1), (c, u, 1), (t, u, -1)]:
            delta[face.index({a, i, j})] += sign
            delta[face.index({b, i, j})] -= sign
        return delta
    directions = []
    for i, j in variables:
        omit = 1 if 1 not in (i, j) else 2
        if j == 9:
            column = exchange(i, 8, 9, omit)
        elif j == 8:
            column = exchange(i, 9, 8, omit)
        else:
            column = [a+b for a, b in zip(exchange(i, 8, j, omit),
                                          exchange(j, 9, 8, omit))]
        assert not sum(column)
        assert read(column) == tuple(2*((e == (i, j))-(e == (8, 9))) for e in pairs)
        directions.append(column)
    # Numerators of the mask weights, denominator n*base. All nonnegative
    # even at the corners by a rowwise absolute sum bound.
    base = 1 + 6*max(sum(map(abs, row)) for row in zip(*directions))
    A = F(n*base, 2)
    center = read([F(1, n)]*n)
    uniform = tuple(F(sum(set(e) <= M for M in masks), len(masks)) for e in pairs)
    def coordinates(w):
        p = w[0]
        h = sum(w)/3 - p/uniform[0]
        return p, h, tuple(A*(v-h*c-p*u/uniform[0]) for v, c, u
                            in zip(w[1:-1], center[1:-1], uniform[1:-1]))
    assert coordinates(uniform) == (uniform[0], 0, (0,)*len(variables))
    def check_tuple(ts):
        assert max(map(abs, ts)) <= 6
        weights = [F(base + sum(x*y for x, y in zip(ts, row)), n*base)
                   for row in zip(*directions)]
        assert min(weights) > 0 and sum(weights) == 1
        assert coordinates(read(weights)) == (0, 1, ts+(0,)*(len(variables)-len(ts)))
    for ts in product((-3, 1), repeat=5):
        check_tuple(ts)
    for ts in [(-6, -3, -3, -3), (-5,), (-4,), (0, -1, -1, 0), (4,)*len(variables)]:
        check_tuple(ts)
    print("Tangential coordinates:", len(variables), "face masks:", n, "scale:", A)
    return len(variables)



def all_subsets(indices):
    for size in range(len(indices)+1):
        yield from map(frozenset, combinations(indices, size))


def face_images(s):
    # Old body [0,e]+[0,5h+t_1]. On p=0, the best L-score on its winning
    # face is -5 for t_1 > -5 and zero for t_1 <= -5, ties included.
    nodes = range(4)
    edges = list(combinations(nodes, 2))
    graphs = list(all_subsets(edges))
    targets = [{I for I in all_subsets(nodes) if not any(i in I and j in I for i, j in G)}
               for G in graphs]
    images = [set() for _ in graphs]
    cases = ties = failures_without_guards = 0
    for ts in product((-6, -5, -4, -3, -1, 0, 1, 4, 6), repeat=len(nodes)):
        old = -5 if 5 + ts[0] > 0 else 0
        # On a tie, either endpoint is allowed. For guards and edges the
        # larger L-score selects the nonzero endpoint. For e it selects zero.
        guards = 2*s - sum(abs(t) > 4 for t in ts)
        ok = {ij for ij in edges if -1 - ts[ij[0]] - ts[ij[1]] >= 0}
        positive = frozenset(i for i, t in enumerate(ts) if t > 0)
        zero = [i for i, t in enumerate(ts) if t == 0]
        options = [positive | X for X in all_subsets(zero)]
        for G, target, image in zip(graphs, targets, images):
            score = old + 7*(guards + len(G & ok))
            goal = -5 + 7*(2*s + len(G))
            assert score <= goal
            if score == goal:
                assert old == -5 and guards == 2*s and G <= ok
                assert all(I in target for I in options)
                image.update(options)
                ties += bool(zero)
            if old + 7*len(G & ok) > -5 + 7*len(G):
                failures_without_guards += 1
            cases += 1
    assert images == targets and ties > 0 and failures_without_guards > 0
    print("Graph/price checks:", cases, "node ties at maximum:", ties,
          "unguarded old-score failures:", failures_without_guards)
    print("Projected graph/set pairs:", sum(map(len, images)))


if __name__ == "__main__":
    mixed_columns()
    bank()
    face_images(price_patch())
