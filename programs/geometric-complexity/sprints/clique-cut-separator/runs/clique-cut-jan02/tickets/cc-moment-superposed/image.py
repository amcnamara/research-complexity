"""Witnesses for the signed map at r=5. Use a smaller bit cap for the sample."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt, lcm
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"cc-moment-joint"))
import controls
import face


r, s, R = 5, 3, 27
n, k, marker = 2*R-2*r-1, 3*r, 3*r
pool = range(k+1, k+1+n)
pad = range(pool.stop, 3*R)
pairs = list(combinations(range(3*R), 2))
old = list(combinations(range(k), 2))
D = isqrt(s)
K = r*(r-1)
width = 2200
delta = 4*n**2*D*n**(2*D)
budget = K*len(old)*2**width
scale = k*s*(s-1)*(1+budget)
z = {(i, j): scale*(delta*comb(n-2, s-2)+sum(((i-k)*(j-k))**d for d in range(1, D+1)))
     for i, j in combinations(pool, 2)}
B = sum(z.values())//comb(s, 2)
h = {i: sum(v for e, v in z.items() if i in e)//(s-1) for i in pool}
assert sum(h.values()) == s*B and B > budget and B % k == 0
assert all(t % k == 0 for t in h.values()) and len(set(h.values())) == n


def stats(y, size):
    m = Q(sum(y.values()), comb(size, 2))
    single = [Q(0)]*(3*size)
    for (i, j), a in y.items():
        single[i] += a
        single[j] += a
    return m, [v/(size-1) for v in single]


def val(y, m, single, word):
    return m-sum(single[i] for i in word)+sum(y[e] for e in combinations(sorted(word), 2))


def extension(fields, words, keep=False):
    assert all(0 <= a < 2**width for ab in fields.values() for a in ab)
    y = {e: a-b for e, (a, b) in fields.items()}
    m, single = stats(y, r)
    factor = 1 if keep and all(v.denominator == 1 for v in [m]+single) else K
    data = {}
    for i, j in pairs:
        if j < k:
            data[i, j] = tuple(factor*a for a in fields[i, j])
            continue
        if i < k:
            v = h[j]//k if j in pool else B//k
            if j in pad:
                v += factor*single[i]
        elif i in pool and j in pool:
            v = z[i, j]
        elif i in pool or j in pool:
            v = h[i if i in pool else j]
        else:
            v = B+(factor*m if i in pad else 0)
        tag = int(factor == 1 and i == marker and j == pad.start)
        assert v == int(v)
        data[i, j] = (max(int(v), 0)+tag, max(-int(v), 0)+tag)
    flag = data[marker, pad.start][1]
    assert flag == (factor == 1)
    assert all(tuple(v//factor for v in data[e]) == fields[e] for e in old)
    extended = {e: a-b for e, (a, b) in data.items()}
    M, H = stats(extended, R)
    assert M == factor*m+B and H[marker] == B and all(H[i] == M for i in pad)
    assert all(H[i] == h[i] for i in pool)
    assert all(H[i] == factor*single[i]+B//k for i in range(k))
    assert all(H[i] == extended[marker, i] for i in pool)
    assert min(y.values()) >= 0 or min(extended.values()) < 0
    rng = Random(17)
    for word in words:
        loss = val(y, m, single, word)
        assert val(extended, M, H, word | {marker}) == factor*loss
        j = rng.randrange(len(pad)+1)
        core = word | set(pad[:j])
        count = rng.randrange(n+1)
        chosen = sorted(rng.sample(list(pool), count))
        state = rng.randrange(2)
        full = core | set(chosen) | ({marker} if state else set())
        old_h = sum(single[i] for i in word)
        first = factor*(loss+j*old_h+Q(j*(j-3), 2)*m)
        h0 = sum(h[i] for i in chosen)
        cross = h0*len(word)//k
        base = j+state
        second = (B*controls.g(base)+(base-1)*(h0+len(word)*(B//k))+cross
                  +sum(z[e] for e in combinations(chosen, 2)))
        assert second >= 0 and val(extended, M, H, full) == first+second
    return data, H


def block_test():
    tie, bad, free = (controls.block_pairs(t) for t in (Q(2), Q(3, 2), Q(5, 2)))
    cases = [(tie, Q()), (free, Q(1, 16))]
    for b in (0, 1, 37, 257, 2048):
        eps = Q(1, 2**b)
        cases.append((tuple(a+eps*(v-a) for a, v in zip(tie, bad)), -eps/8))
    words = [set(range(i)) | set(range(5, 5+j)) for i, j in product(range(6), range(11))]
    for weights, target in cases:
        assert min(controls.table(weights).values()) == target
        denominator = lcm(*(w.denominator for w in weights))
        fields = {(i, j): (int(denominator*weights[(i >= 5)+(j >= 5)])+16, 16)
                  for i, j in old}
        extension(fields, words)
    cancellation = {e: (1 << i, 1 << i) for i, e in enumerate(old)}
    extension(cancellation, words)
    extension({**cancellation, (0, 1): (17, 18)}, words)
    return len(words)*(len(cases)+2)


def defect_test():
    markers, fillers = {0, 1}, set(range(8, 15))
    axes = [({2, 3}, {4}), ({5}, {6, 7})]
    center = face.center(k, markers, fillers, axes)
    y = [[v*2**(14*r**3) for v in row] for row in center]

    def trade(a, b, w):
        for i, j, sign in [(a, b, 1), (8, 9, 1), (a, 9, -1), (8, b, -1)]:
            face.inc(y, i, j, sign*w)

    for i in (2, 6):
        trade(0, i, 2**(11*r**3))
    words = [face.word((markers, fillers, axes), bits) for bits in product(range(2), repeat=2)]
    selected = face.word((markers, fillers, axes), (1, 0))
    tie = {(i, j): y[i][j] for i, j in old}
    for sign in (0, -1, 1):
        trade(0, 1, sign)
        assert face.inspect(y) == (sign, selected)
        fields = {(i, j): (max(y[i][j], v)+8, 8+max(0, v-y[i][j]))
                  for (i, j), v in tie.items()}
        actual, H = extension(fields, words, keep=True)
        if sign == 0:
            reference, H0 = actual, H
        else:
            assert H == H0
            assert sum((a ^ b).bit_count() for e in pairs
                       for a, b in zip(actual[e], reference[e])) == 4
        trade(0, 1, -sign)
    return len(words)*3


if __name__ == "__main__":
    print("block, zero and negative checks", block_test())
    print("fixed readings and four-bit controls", defect_test())
