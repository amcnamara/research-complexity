"""Run python3.13 -B metrics/information-dec20b/j20-mix-profile.py."""
from itertools import combinations, product
from math import comb, log, sqrt

import numpy as np


def normalize(p):
    return p/p.sum()


def entropy(p):
    x = p[p > 0]
    return -np.dot(x, np.log(x))


def check_power():
    # Pairwise scores, including limits on the balanced slice and a point.
    words = np.array(list(product((-1, 1), repeat=4)))
    u = np.ones(16)/16
    z = (words[:, 0]*words[:, 1]+words[:, 2]*words[:, 3])/sqrt(2)
    rows = [u, normalize(np.arange(16) == 3), normalize(words.sum(axis=1) == 0)]
    for k in range(4):
        score = sum((-1)**(i*j+i+k)*words[:, i]*words[:, j]
                    for i, j in combinations(range(4), 2))+words[:, k]
        rows.append(normalize(np.exp(score)))
    targets = [normalize(z == 0), normalize(np.exp(-z*z)), u]
    cases = 0
    for pair, pi, delta, p in product(combinations(rows, 2),
                                     ([.5, .5], [.001, .999]), (.02, .25, .9), targets):
        old = np.asarray(pair)
        joint = np.asarray(pi)[:, None]*old
        q = joint.sum(axis=0)
        v = joint*np.minimum(1., np.divide(p, q, out=np.zeros_like(p), where=q > 0))
        powered = np.asarray(pi)[:, None]*old**(1-delta)*u**delta
        new = powered.sum(axis=0)+(1-powered.sum())*u
        outweights = np.r_[powered.sum(axis=1), max(0., 1-powered.sum())]
        h = entropy(np.asarray(pi))
        budget = log(16)-entropy(p)+h+np.exp(-1.)
        assert np.minimum(v, powered).sum() >= v.sum()-delta*budget-1e-12
        assert np.minimum(p, new).sum() >= v.sum()-delta*budget-1e-12
        assert entropy(outweights) <= h+log(2)+1e-12
        assert delta*(log(16)-entropy(new)) <= 1-powered.sum()+1e-12
        assert abs(new.sum()-1) < 1e-12
        cases += 1
    print('power cases', cases)


def contamination():
    # The spike remains a spike if each power is normalized at its old weight.
    for n in (16, 256, 4096):
        d = log(4)*n
        before = .4*d-log(2)
        after = .4*np.exp(-d/sqrt(n))*d
        assert before > .3*n and after < .04
        print('spike n, lower before, upper after', n, before, after)


def score(a, b, z):
    return -0.4*(a*a+b*b)+.6*a-.4*b+.5*z


def compare(a, b, z, w):
    assert abs(w.sum()-1) < 1e-11
    target = normalize(w*(1+.5*np.sin(a)*np.sin(z)))
    q = .5*normalize(w*np.exp(score(a, b, z)))+.5*normalize(w*np.exp(score(-a, -b, -z)))
    return .5*np.abs(q-target).sum()


def types(n):
    # Number of ++, +-, -+, -- pairs. All words of a given type have equal mass.
    t = np.array([(i, j, k, n-i-j-k, comb(n, i)*comb(n-i, j)*comb(n-i-j, k)/4**n)
                  for i in range(n+1) for j in range(n-i+1) for k in range(n-i-j+1)])
    a, b, z = t[:, :4].dot(np.array([[1, 1, -1, -1], [1, -1, 1, -1],
                                    [1, -1, -1, 1]]).T).T/sqrt(n)
    return len(t), compare(a, b, z, t[:, 4])


def normal(order):
    grid, weight = np.polynomial.hermite.hermgauss(order)
    a, b, z = np.meshgrid(*([sqrt(2)*grid]*3), indexing='ij')
    w = np.einsum('i,j,k->ijk', weight, weight, weight)/np.pi**1.5
    return compare(a, b, z, w)


if __name__ == '__main__':
    check_power()
    contamination()
    print('normal quadrature', normal(48), normal(72))
    for n in (8, 32, 64, 128):
        print('n, types, TV', n, *types(n))
