"""Exact score tests. Slot maxima are evaluated before taking either hull."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import comb


def subsets(s, n):
    return map(frozenset, combinations(sorted(s), n))


def loss(j):
    return (j-1)*(j-2)//2


@cache
def scores(K, H, a, b, anchor, mean):
    # Average the pure point scores by linearity in the slot coefficient.
    n = 1 << (b-a+1).bit_length()
    old = b-anchor
    P = [2*K*j*(b-mean)-K*j*j for j in range(n)]
    T = [P[j]+H*(b-j-mean) for j in range(n)]
    assert 0 <= old < n
    assert [i for i, x in enumerate(P) if x == max(P)] == [old]
    assert [i for i, x in enumerate(T) if x == max(T)] == [old]
    chosen = T if anchor == b else P
    assert chosen[old] == max(P+T)
    return max(P), max(P+T), P[old] == T[old]


def check(A, p, pp, z, K, H, alpha, t):
    r = len(A)
    ground = frozenset(range(3*r))
    U = ground - A - {z}
    D = {a: A - {a} | {z} for a in A}
    L = {i: A - {p} | {i} for i in U}
    base = [A, *D.values(), *L.values()]
    S = frozenset(sorted(U)[:r-1])
    traces = set()
    words = [Y for j in range(r) for Y in subsets(S, j)]
    gains, ties, branches = set(), set(), set()
    predicted = H*((3*r-1)*(r+1)*alpha/(3*r)-t*comb(r, 2))
    assert predicted > 0
    count = 0
    for B in subsets(U, r):
        w = dict.fromkeys(base, alpha/(3*r))
        w[A] += 1-alpha + (r-1)*t
        w[B] = t
        w[D[p]] += r*t
        for C in D.values():
            w[C] -= t
        for i in B:
            w[L[i]] -= t
        assert sum(w.values()) == 1 and min(w.values()) >= 0 and w[A] > 1-alpha
        traces.add(B & S)
        for Y in words:
            V = {p, pp} | Y
            assert sum(q*loss(len(C & V)) for C, q in w.items()) == t*loss(len(B & Y))
        slots = []
        for i in ground:
            f = sum(q for C, q in w.items() if i in C)
            expect = (1-2*alpha/3 if i == p else 1-alpha/(3*r) if i in A
                      else alpha/3 if i == z else alpha/(3*r))
            assert f == expect
            bit = int(i in A)
            slots.extend([(0, 1, bit, f), (-1, 0, -bit, -f)])
        row_ties = set()
        for edge in subsets(ground, 2):
            f = sum(q for C, q in w.items() if edge <= C)
            slots.append((0, 1, int(edge <= A), f))
            if edge <= U:
                assert f == (t if edge <= B else 0)
                if scores(K, H, *slots[-1])[2]:
                    row_ties.add(edge)
        ties.add(frozenset(row_ties))
        # Constant slots include a singleton range, both extremes and an interior.
        slots.extend([(-2, -2, -2, -2), (-4, 5, -4, -4),
                      (-4, 5, 5, 5), (-4, 5, 1, 1)])
        maxima = [scores(K, H, *slot) for slot in slots]
        h0 = sum(x for x, _, _ in maxima)
        h1 = sum(x for _, x, _ in maxima)
        gains.add(h1-h0)
        for shift in [predicted/2, predicted, 2*predicted]:
            cap = max(h0, h1-shift)
            branches.add((cap == h0, cap == h1-shift))
            assert cap == h0 + max(0, predicted-shift)
        count += 1
    assert gains == {predicted} and len(traces) == 2**(r-1)
    assert branches == {(True, False), (True, True), (False, True)}
    assert len(ties) == count > 1
    return count, count*len(words), count*len(slots), predicted


def run():
    cases = masks = words = slots = 0
    for r in range(2, 6):
        ground = frozenset(range(3*r))
        anchors = subsets(ground, r) if r == 2 else [frozenset(range(r))]
        for A in anchors:
            pins = [(p, pp) for p in A for pp in A if p != pp] if r == 2 else [(0, 1)]
            for p, pp in pins:
                for z in (ground-A if r == 2 else [r]):
                    for K, H in [(Q(2), Q(1)), (Q(101, 100), Q(1)), (Q(11), Q(1, 3))]:
                        limit = (K-H)/(2*K)
                        for alpha in [limit, limit/3]:
                            for t in [alpha/(3*r), alpha/(21*r)]:
                                m, w, s, _ = check(A, p, pp, z, K, H, alpha, t)
                                cases += 1
                                masks += m
                                words += w
                                slots += s
    print("parameter cases, masks, word entries, slot instances:", cases, masks, words, slots)
    # Breaking the common-t condition can reverse the strict section preference.
    example = (frozenset({0, 1}), 0, 1, 2, Q(2), Q(1), Q(1, 4))
    gains = [check(*example, t)[-1] for t in [Q(1, 48), Q(1, 24)]]
    assert gains[0] > Q(19, 32) > gains[1]
    print("two step sizes around the shift:", gains[0], ">", Q(19, 32), ">", gains[1])


if __name__ == "__main__":
    run()
