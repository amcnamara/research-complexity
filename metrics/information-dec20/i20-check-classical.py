"""A correlated finite rotation process with uniform rotation marginals."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

unit = ((1, 0), (0, 1), (-1, 0), (0, -1))


def offset(step, label):
    return (2 if step % 2 else 1)*label


def doubled_mean(step, label):
    a = offset(step, label)
    return tuple(x+y for x, y in zip(unit[a], unit[a+1]))


def rotate(x, g):
    for _ in range(g):
        x = -x[1], x[0]
    return x


def check(t):
    # Independent coin c and t fresh label bits, no readback. At an angle
    # boundary retain only h. During subsequent angles store (h,h_next).
    runs = Counter()
    marginals = [Counter() for _ in range(t)]
    post = [Counter() for _ in range(t)]
    leaked = [set() for _ in range(4)]
    signal = 0
    for c, *h in product(range(2), repeat=t+1):
        prefix = [2*h[0]+c]
        for j in range(1, t):
            g = (offset(j+1, h[j])-offset(j, h[j-1])) % 4
            prefix.append(g)
            if j == 1:
                leaked[g].add(h[0])
            assert rotate(doubled_mean(j, h[j-1]), g) == doubled_mean(j+1, h[j])
        pos = 0
        for j, g in enumerate(prefix):
            pos = (pos+g) % 4
            marginals[j][g] += 1
            post[j][h[j], pos] += 1
        signal += unit[pos][0]*(1-2*h[-1])
        runs[tuple(prefix)] += 1
    total = 2**(t+1)
    assert all(len(s) == 1 for s in leaked)
    assert all(all(m[g]*4 == total for g in range(4)) for m in marginals)
    for j, m in enumerate(post, 1):
        for h in range(2):
            mean2 = doubled_mean(j, h)
            assert sum(x*x for x in mean2) == 2
            for i in range(2):
                assert 4*sum(m[h, k]*unit[k][i] for k in range(4)) == total*mean2[i]
    assert len(runs) == total and max(runs.values()) == 1
    assert signal*2 == total
    overlap = sum(min(F(v, total), F(1, 4**t)) for v in runs.values())
    assert overlap == F(1, 2**(t-1))
    return overlap


if __name__ == "__main__":
    for t in (2, 3, 7, 12):
        print(t, "uniform marginals, posterior energy 1/2, joint overlap", check(t))
