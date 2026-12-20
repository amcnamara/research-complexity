"""Exact replay for an unbalanced CHSH game with a strict operator norm gap."""
from fractions import Fraction as F
from itertools import product
from math import log1p, log2, log

p = (F(4, 7), F(3, 7))
q = (F(1, 2),) * 2
u = F(5, 7)
indices = range(2)
M = [[p[i]*q[j]*(-1)**(i*j) for j in indices] for i in indices]
a = [x*x/(2*u) for x in p]
b = [u/4, u/4]
gamma = min(c/t for c, t in zip(a+b, p+q, strict=True))


def check_dual():
    assert sum(a) == sum(b) == u/2
    assert gamma == F(3, 10)
    assert u*u < max(p)
    # Eliminate the positive diagonal block a of the dual.
    for i, j in product(indices, repeat=2):
        assert sum(M[k][i]*M[k][j]/(4*a[k]) for k in indices) == b[i]*(i == j)
    # Alice measures Z or X and Bob measures the indicated unit vector
    # in that real plane on the other half of a Bell pair.
    responses = [(F(4, 5), F(3, 5)), (F(4, 5), -F(3, 5))]
    assert all(sum(x*x for x in r) == 1 for r in responses)
    assert sum(M[i][j]*responses[j][i] for i, j in product(indices, repeat=2)) == u
    assert (1-u)/p[1] == F(2, 3)
    print('bias', u, 'dual', a, b, 'gamma', gamma)


def rotation(vec, t):
    x, y = vec
    return ((1-t*t)*x-2*t*y)/(1+t*t), (2*t*x+(1-t*t)*y)/(1+t*t)


def interactive(rounds):
    # Alternating single-wire rotations. Fixed projections onto |0>
    # need not be leading ones for the defect and backward inequalities.
    base = actual = loss = backward = cross = pulled = 0
    for i, j in product(indices, repeat=2):
        weight = p[i]*q[j]
        sign = (-1)**(i*j)
        angles = [F((-1)**(i if r % 2 == 0 else j), 64 + r) for r in range(rounds)]
        true = kept = (F(1), F(0))
        misses = []
        for t in angles:
            true = rotation(true, t)
            misses.append(true[1])
            kept = (rotation(kept, t)[0], F(0))
        base += weight*sign*kept[0]**2
        actual += weight*sign*(true[0]**2 - true[1]**2)
        loss += weight*sum(t*t for t in misses)
        back = (sign*kept[0], F(0))
        for t, miss in zip(reversed(angles), reversed(misses), strict=True):
            cross += weight*miss*back[1]
            backward += weight*back[1]**2
            back = rotation((back[0], F(0)), -t)
        pulled += weight*back[0]**2
    assert gamma*backward <= gamma*(1-pulled) <= u-base
    assert cross**2 <= loss*backward
    assert actual <= base + 2*cross + loss
    assert gamma*(actual-u) <= (gamma+1)*loss
    print(rounds, 'sends, exact defect and cross term passed')


def switches():
    # Use the most likely input on inactive wires. The inert side
    # ignores that question copy and uses the no-message answer.
    for k in (8, 32, 128, 512):
        delta = (1-u)*F(1, 1 << k)
        mass = p[1]*delta/(1-u)
        assert mass/delta == F(3, 2)
        h = -float(mass)*log2(mass) - float(1-mass)*log1p(-float(mass))/log(2)
        print('switch 2^-%d, normalized entropy %.6f' % (k, h/(float(delta)*-log2(delta))))


if __name__ == '__main__':
    check_dual()
    for rounds in (1, 2, 7, 32):
        interactive(rounds)
    switches()
