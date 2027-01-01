"""Exact joint accounting at prescribed mixtures from the small regions fixture.

The old body here is a segment of constant scores 0 and -1. Its joint
entries are immediate. This checks the identities, not a local-rank premise.
"""

from fractions import Fraction as F
from itertools import combinations
from math import comb, prod

from regions import (l, r, k, a, b, u, v, pool, H, common, keys, signs, selected,
                     mask, mix, law, signal, beta, word, g)

delta = theta = F(1, 10**12)
eta = rho = delta/2**100
base = (1-delta)*(beta(l)-eta)
mu, nu = law(beta(l)), law(beta(l)-eta)
K, tau, gamma = 10, rho/2, 10**53
A, M, margin = 2, r*r, F(1, 10**6)
pairs = list(combinations(range(l), 2))
edges = [ij for ij in keys if ij[0] < ij[1]]
parts = [(i,) for i in range(l)] + pairs
payloads = [set(), {a}, {a, b}, {u, v, pool[0]}, set(range(k)),
            set(range(1, k, 3)), set(range(2*l)), set(common)]
payloads.extend(selected(y) for y in signs[::5])


def rows():
    y = signs[10]
    pure = mask(common | selected(y))
    near = mask((common | selected(y) | {pool[-1]}) - {b})
    face = mix(H, near, theta)
    probe = mix(pure, face, rho)
    tie = mix(nu, signal(signs[3]), delta)
    yield from (tie, face, probe, mix(tie, probe, F(2, 5)), mix(probe, pure, F(1, 2)))
    yield from (pure, signal(y), mix(near, signal(signs[7]), F(1, 2)), mu)
    yield mix(pure, signal(signs[5]), F(1, 3))


def geometry(w):
    """Re-evaluate the actual support on both branches, C=1."""
    t = (w[u, u]-w[u, v])/delta
    p = w[a, b]-base*t
    h = 1-t-p
    L = p+theta*h
    z = [w[j, j]-w[j+1, j+1] for j in range(2*l, 4*l, 2)]
    D = [w[2*i, 2*i]-w[2*i+1, 2*i+1]-z[i] for i in range(l)]
    tests = [-p, p-1+rho, -h] + [abs(abs(d)-L) for d in D]
    for i in range(l):
        j = 2*l+2*i
        tests.append(abs(3*(w[j+1, j+1]-w[j, j+1])+z[i]-w[j, u]+w[j+1, u]
                         +w[j, v]-w[j+1, v]))

    def reading(i, j):
        if i >= 2*l:
            return L*int(i in common and j in common)
        di = (1-2*(i % 2))*D[i//2]
        if i == j or j >= 2*l:
            return (L+di)/2*int(i == j or j in common)
        if i//2 == j//2:
            return 0
        dj = (1-2*(j % 2))*D[j//2]
        cross = (1-2*(i % 2))*(1-2*(j % 2))*(abs(D[i//2]+D[j//2])-L)
        return (L+di+dj+cross)/4

    for i, j in keys:
        diff = w[i, j]-t*(1-delta)*nu[i, j]-reading(i, j)-(1-theta)*h*H[i, j]
        tests.append(abs(diff)-delta*t-theta*h)
        if j < 2*l:
            moment = 0
            if i % 2 == j % 2 == 0:
                ii, jj = 2*l+i, 2*l+j
                moment = (z[i//2] if i == j else
                          w[ii, jj]-w[ii+1, jj]-w[ii, jj+1]+w[ii+1, jj+1])
            tests.append(abs(diff-moment))
    return D, t, max(0, h), L, max(tests)


def coefficients(V):
    """Sign polynomial of the mode (0,1) loss on a selector mask."""
    delta_i = [int(2*i in V)-int(2*i+1 in V) for i in range(l)]
    twice = 2*len(common & V)+len(set(range(2*l)) & V)
    terms = [(twice-3)*d for d in delta_i] + [delta_i[i]*delta_i[j] for i,j in pairs]
    return [F(c, 4) for c in terms]


def check():
    count = ties = wins = losses = guard_ties = 0
    for no, w in enumerate(rows()):
        D, t, h, L, worst = geometry(w)
        signed = D+[D[i]+D[j] for i, j in pairs]
        ztop = K*sum(map(abs, signed))
        gtop = ztop+worst-tau
        top = max(ztop, gtop)
        gap = top-ztop
        assert (gap == 0) == (no < 5)
        assert (gtop == ztop) == (no == 4)
        magnitude = min(map(abs, D))
        sigma = tuple(1 if d >= 0 else -1 for d in D)
        pure = mask(selected(sigma) | common)
        R = {e: w[e]-magnitude*pure[e]-t*mu[e]-h*H[e] for e in edges}
        phi = margin*(t+h)-A*sum(map(abs, R.values()))
        assert phi > 0 or gap > 0
        assert phi+gamma*gap >= 0
        for V in payloads:
            G = word(w, V)
            bg = t*(word(mu, V)-margin)+h*(word(H, V)-margin)
            assert min(word(mu, V), word(H, V)) >= margin
            for (i, j), d in R.items():
                c = F(1, comb(r, 2))-F(int(i in V)+int(j in V), r-1)+int({i,j} <= V)
                assert abs(c) <= A
                bg += max(d, 0)*(A+c)+max(-d, 0)*(A-c)
            bg += phi+gamma*gap
            assert bg == G-magnitude*word(pure, V)+gamma*gap
            co = coefficients(V)
            assert max(map(abs, co)) <= M
            for y in signs:
                miss = [int(i != j) for i,j in zip(sigma, y)]
                price = magnitude*g(len((selected(y) | common) & V))
                for S, c in zip(parts, co):
                    charge = c*(prod(sigma[i] for i in S)-prod(y[i] for i in S))
                    charge += 2*M*sum(miss[i] for i in S)
                    assert charge >= 0
                    price += magnitude*charge
                for flip in (-1, 1):
                    ends = list(y)+[flip*y[i] for i, j in pairs]
                    slack = [abs(d)-e*d for e,d in zip(ends, signed)]
                    residual = [gamma*K*f-2*M*l*magnitude*j
                                for f, j in zip(slack, miss)]
                    assert min(residual) >= 0
                    rest = sum(residual)+gamma*K*sum(slack[l:])
                    value = K*sum(e*d for e,d in zip(ends, signed))
                    assert bg+price+rest == G+gamma*(top-value)
                    wins += top == value
                    losses += top > value
                    ties += top == value and magnitude == 0
                    count += 1
                    # The p bound meets the sign branch exactly at row 4.
                    # The other guard has segment length K+1 at index 0.
                    violation = w[a, b]-base*t-1+rho
                    for extra, cost in ((violation, -violation),
                                        (ends[0]*D[0]-L, L-abs(D[0])+slack[0])):
                        guard_value = value+extra
                        guard_slack = worst+cost+K*sum(slack)
                        assert guard_slack == ztop+worst-guard_value >= 0
                        for old in (0, -1):
                            other = G-old+(gamma*tau-1)*(-old)+gamma*(top-gtop+guard_slack)
                            loss = top-(guard_value+tau*(old-1))
                            assert other == G+gamma*loss
                            guard_ties += loss == 0 and top == ztop
                            count += 1
    assert guard_ties > 0
    print("joint checks", count, "guard ties", guard_ties, "sign wins", wins, "common ties", ties,
          "sign losses", losses)


if __name__ == "__main__":
    check()
