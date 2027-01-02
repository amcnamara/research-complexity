"""Exact arithmetic probes of stability.md, including the zero-margin failure."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random


def g(j):
    return (j-1)*(j-2)//2


def layer(t):
    eta = F(1, t**4)
    high = [t**8*i**2 for i in range(1, t+1)]
    w = {1: F(1, 2), 2: F(1, 2)}
    w.update({j: eta/(4*t*j*j) for j in high})
    ell = {j: prod(F(a, a-j) for a in w if a != j) for j in w}
    assert all(abs(ell[j]) <= 4 for j in [1, 2])
    assert all(abs(ell[j])*j*j <= 16 for j in high)
    for q in range(t+2):
        assert sum(ell[j]*j**q for j in w) == int(q == 0)
    leverage = eta*sum(ell[j]**2/w[j] for j in w)
    assert leverage <= 64*eta + 1024*t*sum(F(1, j*j) for j in high)
    assert leverage < F(1, 2)
    w[0] = -eta

    def read(fun):
        return sum(v*fun(j) for j, v in w.items())/sum(w.values())

    assert -2*eta <= read(g) <= -7*eta/8
    assert read(lambda j: j*j) < 4
    # Exact extremum over this family. Localizing it can remove the base.
    q0 = read(g)
    cross = read(lambda j: (g(j)-q0)*j)
    second = read(lambda j: (g(j)-q0)*j*j)
    assert cross > 0 and second > 0
    assert read(lambda j: (g(j)-q0)*(1-j*cross/second)**2) < 0
    m, groups, h = t**10, t**160, t**132
    assert (q0*(groups-h) + g(m)*h)/groups <= -eta/2
    return t+2


def interpolate(z, nodes, vals):
    return sum(v*prod(F(z-y, x-y) for y in nodes if y != x)
               for x, v in zip(nodes, vals))


def thinning():
    # Exact average after restoring a uniformly random set of groups.
    rng = Random(91)
    total = 0
    for d in range(4, 12):
        a = [rng.randrange(-5, 6) for _ in range(d)]
        b = {(i, j): rng.randrange(-8, 9) for i, j in combinations(range(d), 2)}
        vals = []
        for z in range(d+1):
            val = sum(3+sum(a[i] for i in s)
                      + sum(b[pair] for pair in combinations(s, 2))
                      for s in combinations(range(d), d-z))
            vals.append(F(val, comb(d, z)))
        for left in range(1, d//2+1):
            nodes = [left, (d+left)//2, d]
            assert interpolate(0, nodes, [vals[i] for i in nodes]) == vals[0]
            total += 1
    return total


def tensor():
    # Check the four types of sector contributions on actual degree-two
    # observables. The two coordinates in a group have a non-product law.
    rng = Random(92)
    groups = range(4)
    bits = list(product(range(2), repeat=2))
    prob = [F(u, 10) for u in (1, 3, 2, 4)]
    mu = [sum(w*x[i] for w, x in zip(prob, bits)) for i in range(2)]
    linear = [[rng.randrange(-4, 5) for _ in range(2)] for _ in groups]
    cross = {(i, j): [rng.randrange(-5, 6) for _ in range(4)]
             for i, j in combinations(groups, 2)}
    sets = [frozenset(s) for d in range(4) for s in combinations(groups, d)]
    pairs = list(combinations(sets, 2)) + [(s, s) for s in sets]
    full = dict.fromkeys(pairs, 0)
    restricted = dict.fromkeys(pairs, 0)
    for point in product(range(4), repeat=4):
        mass = prod(prob[i] for i in point)
        y = [[bits[i][j]-mu[j] for j in range(2)] for i in point]
        terms = {frozenset(): F(1)}
        for i in groups:
            terms[frozenset([i])] = sum(x*a for x, a in zip(y[i], linear[i]))
        for (i, j), a in cross.items():
            terms[frozenset([i, j])] = sum(a[2*u+v]*y[i][u]*y[j][v]
                                            for u, v in product(range(2), repeat=2))
        q = sum(terms.values())
        sector = {s: prod(y[i][i % 2] for i in s) for s in sets}
        for s, t in pairs:
            v = mass*sector[s]*sector[t]
            full[s, t] += v*q
            restricted[s, t] += v*sum(c for r, c in terms.items() if (s^t) <= r <= (s|t))
    assert restricted == full
    return len(pairs)


def changes():
    # Smaller parameters exercise the actual padded sets and every one-
    # and two-bit change. First copies are the first member of each row.
    t, m = 2, 3
    copies = t+1
    r = 2*copies*m
    anchor = list(range(r, r+copies))
    pad = list(range(r+copies, 2*r+copies-2))
    extra = list(range(pad[-1]+1, pad[-1]+1+copies))
    weight = 10*(m+t+2)**2
    main = [i*2*copies for i in range(m)]+pad[:r-m]
    masks = []
    for i in range(m):
        base = 2*copies*i
        for a, b in product(range(copies), repeat=2):
            pair = [base+a, base+copies+b]
            masks.append(pair+pad)
            for j in anchor:
                masks.extend([pair+[j]+pad[1:], pair+[j]+pad[:-1]])
    masks.extend([[a, b]+pad for a, b in product(anchor, extra)])
    assert all(len(set(x)) == len(x) == r for x in masks+[main])
    checks = 0
    for vals in product(range(2), repeat=m):
        word = []
        for v in vals:
            word.extend([v]*copies + [1-v]*copies)
        word += [1]*copies+[0]*(r-2+copies)
        assert all(g(sum(word[i] for i in mask)) == 0 for mask in masks)
        for d in [1, 2]:
            for s in combinations(range(len(word)), d):
                new = word.copy()
                for i in s:
                    new[i] ^= 1
                cost = g(sum(new[i] for i in main))
                # The first positive auxiliary loss already covers the change.
                if any(g(sum(new[i] for i in mask)) > 0 for mask in masks):
                    cost += weight
                assert cost >= g(sum(vals))
                if s[0] < r+copies:
                    assert cost > g(sum(vals))
                checks += 1
    return checks


if __name__ == '__main__':
    print("Interpolation moments", sum(layer(t) for t in [4, 5, 7, 11, 16, 21, 32]))
    print("Uniform restoration identities", thinning())
    print("Orthogonal component pairs", tensor())
    print("Padded word changes", changes())
