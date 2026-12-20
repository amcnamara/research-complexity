"""Finite checks of mixed-prefix leakage under a nonrectangular overlap tilt."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, prod


def entropy(rows, key):
    d = defaultdict(float)
    for row, p in rows:
        d[key(*row)] += p
    return -sum(x*log2(x) for x in d.values())


def run(n, steps, first):
    raw = []
    joint = defaultdict(F)
    target = {}
    for x, s in product(product(range(2), repeat=n), repeat=2):
        if sum(s) != 1:
            continue
        base = F(1, n)*prod(F(3 if a == b else 1, 4) for a, b in zip(x, s))
        for path in product(range(2), repeat=steps):
            wt = base
            for t, msg in enumerate(path):
                src = x if (t+first)%2 == 0 else s
                bit = src[(sum(path[:t])+t)%n] ^ src[-1]
                wt *= F(5 if bit == msg else 2, 7)
            for z in range(2):
                prob = wt*F(4 if z == (sum(path)+s[0])%2 else 1, 5)
                raw.append(((x, s, path, z), prob))
                joint[x,s,z] += prob
                target[x,s,z] = base*F(9 if z == x[s.index(1)] else 1, 10)
    assert sum(joint.values()) == sum(target.values()) == 1
    keep = {k:min(F(1), target[k]/v) for k, v in joint.items()}
    sub = [(r, p*keep[r[0],r[1],r[3]]) for r,p in raw]
    alpha = sum(p for _, p in sub)
    a = -log2(alpha)
    rows = [(r, float(p/alpha)) for r,p in sub]
    values = []
    for t in range(steps+1):
        def h(fun):
            return entropy(rows, lambda x,s,path,z: (path[:t], fun(x,s)))
        full = h(lambda x,s:(x,s))
        fx = full - h(lambda x,s:s)
        fs = full - h(lambda x,s:x)
        lx = ls = 0.
        for i in range(n):
            both = h(lambda x,s:(x[:i+1],s[i:]))
            lx += both - h(lambda x,s:(x[:i],s[i:]))
            ls += both - h(lambda x,s:(x[:i+1],s[i+1:]))
        assert abs((lx-fx)-(ls-fs)) < 1e-9 and lx >= fx-1e-9
        values.append((lx,ls,fx,fs))
    wrong = tilted = 0.
    for t in range(steps):
        j = 1-(first+t)%2
        wrong += values[t][j] - values[t+1][j]
        tilted += values[t][j+2] - values[t+1][j+2]
    initial, final = [v[0]-v[2] for v in (values[0],values[-1])]
    assert abs(wrong+final-initial-tilted) < 1e-9
    assert tilted <= a+1e-9
    assert wrong+final <= 2*a+log2(n+1)+1e-9
    return wrong


if __name__ == "__main__":
    vals = [run(3, t, first) for t in range(1, 7) for first in range(2)]
    print(len(vals), "tilted protocol tests, maximum wrong-direction sum", max(vals))
