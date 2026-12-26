"""Mixed signed observations with shared parity coins, and a single
sign cutoff on all three blocks. Small-scale stress test only.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, lcm

from helpers import binary, output
from ports import terminal, optional


def project(raw, role):
    # A,B target (activity, left cut, right cut) = (1,0,1).
    # P targets (left child, right child, parent) = (1,1,0).
    w = (0, 1, 0, 1, 0, 0) if role == "P" else (0, 1, 0, 0, 0, 1)
    other = (1, 0)+w[2:]
    ret = Counter()
    for x, weight in raw.items():
        if not weight:
            continue
        for u in binary(3):
            actual = tuple(b for a, t in zip(u, x) for b in (a, a ^ t))
            for first, second in binary(2):
                out = output(actual, w, first)
                key = (out[0], out[1], out[6])
                if role == "A":
                    key += (out[7], output(actual, other, second)[8])
                if role == "P":
                    key += (second,)  # private pad for a root word
                ret[key] += weight/32
    assert sum(ret.values()) == 1
    price = sum(v for y, v in ret.items() if y[:3] == (0, 1, 0))
    assert price == (F(1, 2560) if role == "A" else 0)
    return ret


def transform(v):
    out = v.copy()
    gap = 1
    while gap < len(out):
        for start in range(0, len(out), gap*2):
            for i in range(start, start+gap):
                x, y = out[i], out[i+gap]
                out[i], out[i+gap] = x+y, x-y
        gap *= 2
    return out


def distance_kernel(t, q):
    # Count the retained signs by distance from each specific full word.
    return [sum((-1)**i*comb(d, i)*comb(t-d, j-i)
                for j in range(q+1) for i in range(j+1)) for d in range(t+1)]


def analyze(raw, scale, q):
    t = 12
    coeff = transform(raw)
    cut = transform([v if i.bit_count() <= q else 0 for i, v in enumerate(coeff)])
    den = scale*(1 << t)
    assert sum(cut) == den
    if q == 3:
        kernel = distance_kernel(t, q)
        support = [(i, w) for i, w in enumerate(raw) if w]
        for x, value in enumerate(cut):
            assert value == sum(w*kernel[(x ^ i).bit_count()] for i, w in support)
    all_peak = [0]*(t+1)
    peaks = [0]*3
    masks = legal = 0
    sources = [(7 << i, 2 << i) for i in (0, 5, 8)]

    def visit(i, mask, ones, pre, post):
        nonlocal masks, legal
        if i == t:
            masks += 1
            degree = mask.bit_count()
            v = abs(post[0])
            all_peak[degree] = max(all_peak[degree], v)
            if degree <= q:
                assert post[0] == pre[0] << t
            used = False
            for j, (bits, val) in enumerate(sources):
                if mask & bits == bits and ones & bits == val:
                    used = True
                    if j:
                        assert pre[0] == 0
                    peaks[j] = max(peaks[j], v)
            legal += int(used)
            return
        a, b = pre[::2], pre[1::2]
        c, d = post[::2], post[1::2]
        visit(i+1, mask | 1 << i, ones, a, c)
        visit(i+1, mask | 1 << i, ones | 1 << i, b, d)
        visit(i+1, mask, ones, [x+y for x, y in zip(a, b)],
              [x+y for x, y in zip(c, d)])

    visit(0, 0, 0, raw, cut)
    assert masks == 3**t
    print("cutoff", q, "masks", masks, "extending a chosen source", legal,
          "peaks", *(F(p, den) for p in peaks), "full peak", F(all_peak[-1], den))


def run():
    # n=5, K=1 for this local test only. The smaller pyramid has two
    # leaves. The first large children read them and the root is false.
    pyramid = {(0, 0, 0): F(-1), (0, 1, 0): F(1), (1, 0, 0): F(1)}
    a = project(terminal(5), "A")
    b = project(optional(5), "B")
    p = project(pyramid, "P")
    atoms = [F(0)]*(1 << 12)
    for x, y, z in product(a, b, p):
        word = sum(u << j for j, u in enumerate(x+y+z))
        atoms[word] = a[x]*b[y]*p[z]
    scale = lcm(*(w.denominator for w in atoms))
    numerators = [int(w*scale) for w in atoms]
    assert sum(numerators) == scale
    print("signed variation", sum(map(abs, atoms)), "nonzero atoms", sum(map(bool, atoms)))
    for q in (3, 6, 12):
        analyze(numerators, scale, q)


if __name__ == "__main__":
    run()
