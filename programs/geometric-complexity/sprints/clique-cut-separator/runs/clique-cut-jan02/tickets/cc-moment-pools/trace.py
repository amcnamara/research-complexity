"""Exact checks for the margin, complement map and signed overlap."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import sys
from probe import kernel

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"cc-moment-superposed"))
import image as demo
import controls


def gap(s):
    R, r, k = s**3, s+2, 3*s**3
    n = 2*R-2*r-1
    mat = kernel(s)
    a, b, c = mat[0][1], mat[0][2], mat[2][2]
    tests = 0
    for f, o, p in product(range(R-r+2), range(3*r+1), range(n+1)):
        if f+o+p < 3 or f+p < 2:
            continue
        loss = (1-f-a*o-b*p+f*(f-1)//2
                +f*(a*o+b*p)+a*b*o*p+c*(p*(p-1)//2))
        assert loss >= Q(1, k**3)
        tests += 1
    return tests


def trace(y, r, labels):
    m, h = demo.stats(y, r)
    q = len(labels)
    out = dict.fromkeys(combinations(range(3*q), 2), Q())
    for i, j in combinations(range(q), 2):
        u, v = labels[i], labels[j]
        z = y[min(u, v), max(u, v)]
        out[i, j] = z
        out[i, j+q] = h[u]-z
        out[j, i+q] = h[v]-z
        out[i+q, j+q] = m-h[u]-h[v]+z
    factor = r*(r-1)
    scaled = {e: factor*t for e, t in out.items()}
    assert all(t.denominator == 1 for t in scaled.values())
    M, H = demo.stats(scaled, q)
    assert M == factor*m and all(H[i] == factor*h[u] for i, u in enumerate(labels))
    assert all(H[i+q]+H[i] == M and H[i+2*q] == 0 for i in range(q))
    return scaled, M, H


def cube():
    r = 3
    count = 0
    for sign in (0, 1):
        masks = [frozenset(2*i+t for i, t in enumerate(bits))
                 for bits in product(range(2), repeat=3) if sum(bits) % 2 == sign]
        y = {e: sum(m.issuperset(e) for m in masks) for e in combinations(range(9), 2)}
        labels = [7, 3, 8, 1, 4, 2]
        q = len(labels)
        m, h = demo.stats(y, r)
        z, M, H = trace(y, r, labels)
        law = [frozenset(i+q*int(x not in a) for i, x in enumerate(labels)) for a in masks]
        for e, v in z.items():
            assert v == 6*sum(a.issuperset(e) for a in law)
        for b in product(range(2), repeat=q):
            t = {i for i in range(q) if b[i]}
            w = {labels[i] for i in t}
            assert demo.val(z, M, H, t) == 6*demo.val(y, m, h, w)
            count += 1
    return count


def blocks():
    tie, bad, free = [controls.block_pairs(t) for t in (Q(2), Q(3, 2), Q(5, 2))]
    test = [(tie, Q()), (free, Q(1, 16))]
    for b in (0, 1, 37, 257, 2048):
        test.append((tuple(x+Q(y-x, 2**b) for x, y in zip(tie, bad)), -Q(1, 8*2**b)))
    # Relabel the second layer, keeping exactly the old block and marker.
    # The added pool changes but a strict reading remains strict in both.
    k, R = demo.k, demo.R
    sigma = list(range(3*R))
    i, j = demo.pool.start, demo.pad.start
    sigma[i], sigma[j] = sigma[j], sigma[i]
    labels = [*range(k), demo.marker]
    words = [set(range(i)) | set(range(5, 5+j)) for i, j in product(range(6), range(11))]
    for weights, minimum in test:
        w = 2**2050*900
        assert all((v*w).denominator == 1 for v in weights)
        fields = {(i, j): (w*weights[(i >= 5)+(j >= 5)]+8, Q(8)) for i, j in demo.old}
        data, _ = demo.extension(fields, words)
        y = {e: a-b for e, (a, b) in data.items()}
        joint = {(i, j): v+y[tuple(sorted((sigma[i], sigma[j])))] for (i, j), v in y.items()}
        z, M, H = trace(joint, R, labels)
        assert min(demo.val(z, M, H, t | {k}) for t in words) == 2*demo.K*w*R*(R-1)*minimum
    return len(words)*len(test)


if __name__ == "__main__":
    print("positive margin at every applicable count", gap(3), gap(4))
    print("parity restrictions", cube())
    print("overlapping images, count restrictions", blocks())
