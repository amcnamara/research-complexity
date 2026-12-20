"""Two sites with noisy parity message and common decoder coin across sites."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import log2

r = F(1, 3)
words = list(product(range(4), repeat=2))
masks = list(product(range(2), repeat=2))


def mass(a):
    return r**sum(a) * (1-r)**(2-sum(a))


def marginal(law, fn):
    out = Counter()
    for row, p in law.items():
        out[fn(*row)] += p
    return out


def tilted():
    base = Counter()
    for x, a, coin, flip in product(words, masks, range(2), range(3)):
        j = (sum(x) + (flip == 0)) % 2
        z = tuple((x[i]+1+coin) % 4 if a[i] else (2*j+coin+i) % 4 for i in range(2))
        base[x, j, a, z] += mass(a) / 96
    assert sum(base.values()) == 1
    pairs = marginal(base, lambda x,j,a,z: (x,z))
    good = Counter()
    for (x,j,a,z), p in base.items():
        if all(x[i] != z[i] for i in range(2)):
            good[x,j,a,z] = p * min(1, F(1, 16*9)/pairs[x,z])
    overlap = sum(good.values())
    law = Counter({row: p/overlap for row, p in good.items()})
    assert all(p <= F(1, 16*9)/overlap for p in marginal(law, lambda x,j,a,z: (x,z)).values())
    return law, overlap


def transport(old):
    # Given the tilted mask b, infer the independent lower-threshold
    # Bernoulli mask a by intersecting intervals on one uniform per site.
    prefix = [marginal(old, lambda x,j,b,z: (x,j,b[:k])) for k in range(3)]
    assert any(p != mass(b)*prefix[0][x,j,()] for (x,j,b),p in prefix[2].items())
    full = Counter()
    for (x,j,b,z), p in old.items():
        for a in masks:
            w = p
            for i in range(2):
                s = prefix[i+1][x,j,b[:i]+(1,)] / prefix[i][x,j,b[:i]]
                both = min(s,r)
                prob = both/s if b[i] else (r-both)/(1-s)
                w *= prob if a[i] else 1-prob
            if w:
                full[x,j,b,z,a] = w
    assert marginal(full, lambda x,j,b,z,a: (x,j,b,z)) == old
    new = marginal(full, lambda x,j,b,z,a: (x,j,a,z))
    joint = marginal(new, lambda x,j,a,z: (x,j,a))
    for x,j,_ in prefix[0]:
        for a in masks:
            assert joint[x,j,a] == prefix[0][x,j,()] * mass(a)
    return new


def H(law, fn):
    return -sum(float(p)*log2(p) for p in marginal(law,fn).values())


def observation(x,a):
    return tuple(x[i] if a[i] else None for i in range(2))


def information(law, project):
    def data(x,j,a,z):
        return project(x,j,a,z)
    return (H(law, lambda *v: data(*v)[:2]) + H(law, lambda *v: data(*v)[1:])
            - H(law, data) - H(law, lambda *v: data(*v)[1]))


def check_chain(new):
    full = information(new, lambda x,j,a,z: (x,(j,observation(x,a)),z))
    chain = projected = 0
    for i in range(2):
        for first in (True, False):
            # Integrate t over [1/3,1]. Probability the other site is
            # included is t. An arrival of i means it is actually erased.
            part = Counter()
            for (x,j,a,z), p in new.items():
                if a[i]:
                    continue
                include = F(1) if a[1-i] else F(1, 2)
                w = include if first else 1-include
                if w:
                    part[x,j,a,z] += p*w
            scale = sum(part.values())
            part = Counter({v:p/scale for v,p in part.items()})
            def context(x,j):
                return (j, x[1-i] if first else None)
            chain += float(scale)*information(part,
                lambda x,j,a,z: (x[i],(context(x,j),a),z))
            projected += float(scale)*information(part,
                lambda x,j,a,z: (x[i],context(x,j),z[i]))
    assert abs(full-chain) < 1e-12 and 0 < projected < full
    print(f"Information {full:.9f}, integrated chain {chain:.9f}, projected {projected:.9f}")


if __name__ == "__main__":
    law, overlap = tilted()
    print("Exact average overlap", overlap)
    check_chain(transport(law))
