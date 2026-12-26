"""A small exact test for cutting arbitrary switches at interval transversals."""
from fractions import Fraction as F
from itertools import product
from math import prod

M = ((1, 1), (1, 2))
I = ((1, 0), (0, 1))
bits = (0, 1)
stats = dict(controls=0, words=0, estimates=0, conflict=0)


def split(n, hard):
    # Ends included. Gap r-1 stabs [l,r].
    gaps = []
    for l, r in sorted(hard, key=lambda z: z[1]):
        if not gaps or gaps[-1] < l:
            gaps.append(r-1)
    assert all(any(l <= i < r for i in gaps) for l, r in hard)
    pieces = list(zip([0]+[i+1 for i in gaps], gaps+[n-1]))
    assert all(all(not (a <= l and r <= b) for l, r in hard) for a, b in pieces)
    return pieces, gaps


def controls():
    for n in range(1, 6):
        spans = [(i, j) for i in range(n) for j in range(i+1, n)]
        for mask in product(bits, repeat=len(spans)):
            hard = [ij for ij, flag in zip(spans, mask) if flag]
            _, gaps = split(n, hard)
            best = [0]*(n+1)
            for i in range(n):
                best[i+1] = max([best[i]] + [1+best[a] for a, b in hard if b == i])
            assert len(gaps) <= 2*best[-1]
            stats["controls"] += 1


def exact(site, sw, l, r, first=None, last=None):
    u = [site[l][a]*int(first is None or first == a) for a in bits]
    for i in range(l, r):
        link = (I, M)[sw[i]]
        u = [site[i+1][a]*sum(link[b][a]*u[b] for b in bits) for a in bits]
    return sum(u) if last is None else u[last]


def piece(site, sw, l, r, first, last):
    steps = [i for i in range(l, r) if sw[i]]
    stretches = zip([l]+[i+1 for i in steps], steps+[r])
    q = 1
    for i, j in stretches:
        forced = set()
        if i == l:
            forced.add(first)
        if j == r:
            forced.add(last)
        if len(forced) == 2:
            q = 0
            stats["conflict"] += 1
            break
        choices = [prod(site[t][b] for t in range(i, j+1)) for b in bits]
        q *= choices[next(iter(forced))] if forced else max(choices)
    z = exact(site, sw, l, r, first, last)
    assert q <= z <= 2**(3*(r-l+1))*q
    stats["estimates"] += 1
    return z


def compare():
    for n in range(2, 7):
        # Treat each sign change as a possible source of hard comparisons.
        coeffs = [11, 19, -9, 31, -101, -27][:n]
        hard = [(i, j) for i in range(n) for j in range(i+1, n)
                if min(coeffs[i:j+1]) < 0 < max(coeffs[i:j+1])]
        parts, cuts = split(n, hard)
        for row in product(bits, repeat=2*n-1):
            data, sw = row[:n], row[n:]
            site = [(F(2)**(w*x), F(2)**(-w*x)) for w, x in zip(coeffs, data)]
            factors = [{(a, b): piece(site, sw, l, r, a, b)
                        for a, b in product(bits, repeat=2)} for l, r in parts]
            actual = 0
            for p in product(bits, repeat=2*len(parts)):
                f = prod(mat[p[2*i], p[2*i+1]] for i, mat in enumerate(factors))
                actual += f*prod((I, M)[sw[c]][p[2*i+1]][p[2*i+2]] for i, c in enumerate(cuts))
            assert actual == exact(site, sw, 0, n-1)
            stats["words"] += 1


if __name__ == "__main__":
    controls()
    compare()
    print(stats)
