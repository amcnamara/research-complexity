"""Four-bit stress test for a repeated log relation on translated states."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

bits = list(product((0, 1), repeat=4))
w = [(3-2*v[0]) * (-1)**sum(v[1:]) for v in bits]
letters = range(len(w))
monomials = [[1] + list(v) + [v[i]*v[j] for i in range(4)
                              for j in range(i)] for v in bits]


def normalize(a):
    return [x/sum(a) for x in a] if sum(a) else [Q(0)]*len(a)


def paths():
    assert all(sum(c*x for c, x in zip(w, row)) == 0 for row in zip(*monomials))
    assert sum(v*v for v in w) == 80
    # delta = 1/2, unnormalized target 2^(2w), unnormalized extra factor 2^w
    target = normalize([Q(2)**(2*x) for x in w])
    pos = [i for i in letters for _ in range(w[i])]
    neg = [i for i in letters for _ in range(-w[i])]
    assert len(pos) == len(neg) == 16
    rng = Random(772)
    length = 97
    states = range(length)
    slots = [1+i%7 for i in states]
    mu = normalize([Q(x) for x in slots])
    valid = flagged = 0
    for k in range(12):
        coefficients = [rng.randrange(-2, 3) for _ in monomials[0]]
        H = [sum(x*y for x, y in zip(row, coefficients)) for row in monomials]
        # Arbitrary continuation function. At state 0 it fakes a perfect fit.
        W = [Q(2)**rng.randrange(-7, 8) for _ in states]
        for j in letters:
            W[j] = Q(2)**(w[j]-H[j])
        if k % 3:
            W[25:25+k*2] = [Q(0)]*(2*k)
        post = [normalize([Q(2)**(H[j]+w[j])*W[(r+j)%length]
                           for j in letters]) for r in states]
        assert post[0] == target
        loss = [min(Q(1), 2*max(abs(x-y) for x, y in zip(row, target))
                    / min(target)) for row in post]
        assert loss[0] == 0
        base = sum(x*y for x, y in zip(mu, loss))
        for _ in range(3):
            rng.shuffle(pos)
            rng.shuffle(neg)
            v = neg[0]
            shifts = []
            for s, t in zip(pos, neg):
                shifts.append((v-t) % length)
                v += s-t
            assert v == neg[0]  # no closure by modular coincidence
            for r in states:
                rows = [post[(r+j)%length] for j in shifts]
                if all(all(a) for a in rows):
                    ratio = prod(a[s]/a[t] for a, s, t in zip(rows, pos, neg))
                    assert ratio == 2**80
                    valid += 1
                else:
                    flagged += 1
                assert 2*sum(loss[(r+j)%length] for j in shifts) >= 1
            for j in set(shifts):
                moved = sum(mu[r]*loss[(r+j)%length] for r in states)
                tv = sum(abs(mu[r]-mu[(r-j)%length]) for r in states)/2
                assert moved <= base+tv
    assert valid and flagged
    return valid, flagged


def budget():
    # Grid laws including redundant coordinates. Probe worst rounding and
    # ensure common reserve overflow bound even for very rare components.
    rng = Random(2)
    tests = 0
    for n in (83, 1007, 10007, 100003):
        costs = []
        for _ in range(60):
            coeff = [Q(rng.randrange(9*n//10, 11*n//10), n)
                     for _ in monomials[0]]
            p = normalize([prod(v**a for v, a in zip(coeff, row))
                           for row in monomials])
            u = [int(n*x) for x in p]
            for j in range(n-sum(u)):
                u[j] += 1
            i, j = rng.sample(list(letters), 2)
            shift = min(u[j], rng.randrange(int(n**0.7)+1))
            u[i] += shift
            u[j] -= shift
            r = (max(abs(y-n*x) for x, y in zip(p, u))+1)/min(p)
            m = min(n, -(-r.numerator//r.denominator))
            z = [int((n-m)*x) for x in p]
            for j in range(n-m-sum(z)):
                z[j] += 1
            assert all(a <= b for a, b in zip(z, u)) and sum(z) == n-m
            costs.append(m)
            tests += 1
        weights = normalize([Q(1, 2**k) for k in range(len(costs))])
        mean = sum(x*y for x, y in zip(weights, costs))
        for threshold in sorted(set(costs)):
            assert threshold*sum(x for x, y in zip(weights, costs)
                                 if y > threshold) <= mean
    return tests


if __name__ == "__main__":
    print("translated finite, flagged", paths())
    print("reserve and rounding checks", budget())
