"""Finite tests of the block boundary and conditional-entropy bookkeeping."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import log2


def tv(p, q):
    return sum(abs(p[x]-q[x]) for x in p.keys() | q.keys())/2


def table(p, q, z, order):
    # X=(c,d), Y=(c,v), U=(c,d xor k), V=v. Z is any Boolean map of (d xor k,v).
    P = Counter()
    for c, d, v, k in product(range(2), repeat=4):
        m = Q(1, 4)*(p if k else 1-p)*(q if v else 1-q)
        if m:
            P[(c,d),(c,v),(c,d^k),v,z[2*(d^k)+v]] += m
    def h(indices):
        counts = Counter()
        for row, mass in P.items():
            counts[tuple(row[i] for i in indices)] += mass
        return -sum(float(u)*log2(u) for u in counts.values())
    def cond(left, right):
        return h(left+right)-h(right)
    def info(left, right, side):
        return cond(left, side)-cond(left, side+right)
    X, Y, Z = [0], [1], [4]
    F, R, C = info(X, order, Y), info(Y, order, X), info(Z, order, X)
    past = []
    gained, used, f, r = 0, 0, 0, 0
    for i in order:
        sender, receiver = (X, Y) if i == 2 else (Y, X)
        a = cond([i], past+sender)
        b = cond([i], past+receiver)
        g = cond([i], past+X+Z)
        assert abs(a-cond([i], past+X+Y)) < 1e-12
        if i == 2:
            f += b-a
        else:
            r += b-a
        used += a
        gained += g
        past.append(i)
    assert max(abs(F-f), abs(R-r), abs(used-gained-C+R)) < 1e-12
    if p == Q(1,4) and q == Q(1,2) and z == (0,0,1,1):
        assert abs(info(X+Z, order, [])-2) < 1e-12
        assert 0 < F < 1 and abs(R-1) < 1e-12 and C < R


def chain(j, order):
    # The block i report is K_i. Bob communicates V_i. The next K is V_i.
    actual, ideal = Counter(), Counter()
    for v in product(range(2), repeat=j):
        for start in range(2):
            carry = start
            z = []
            for i in range(j):
                for turn in order:
                    if turn == 'B':
                        sent = v[i]
                    else:
                        z.append(carry)
                carry = sent
            actual[v, tuple(z)] += Q(1, 2**(j+1))
        for k in product(range(2), repeat=j):
            ideal[v, k] += Q(1, 4**j)
    def reports(law):
        out = Counter()
        for (_, z), prob in law.items():
            out[z] += prob
        return out
    assert tv(reports(actual), reports(ideal)) == 0
    assert tv(actual, ideal) == 1-Q(1,2**(j-1))


def parity():
    real, independent = Counter(), Counter()
    for k, v in product(range(2), repeat=2):
        real[k^v, k, v] += Q(1,4)
        for z in range(2):
            independent[z, k, v] += Q(1,8)
    for i in (1, 2):
        def drop(p):
            marginal = Counter()
            for row, mass in p.items():
                marginal[row[0],row[i]] += mass
            return marginal
        assert drop(real) == drop(independent)
    assert tv(real, independent) == Q(1,2)


if __name__ == '__main__':
    probs = [Q(i, 4) for i in range(5)]
    for p, q, z, turns in product(probs, probs, product(range(2),repeat=4), ([2,3], [3,2])):
        table(p,q,z,turns)
    for j, turns in product(range(1,8), ('AB','BA')):
        chain(j, turns)
    parity()
    for a,b,j in product(range(32), repeat=3):
        assert a+j*max(a-b,0) == (j+1)*max(a-b,0)+min(a,b)
    print("800 entropy tables, 14 chains, parity leak TV 1/2, 32768 startup budgets")
