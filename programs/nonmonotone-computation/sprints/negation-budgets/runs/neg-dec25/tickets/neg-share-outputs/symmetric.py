"""Integer checks of the symmetrized total and of scale rounding."""
from itertools import combinations
from math import lcm
from fractions import Fraction as F
from outputs import boards


def pair_sum(s, q):
    return sum(q[i]**2*q[j] for i in s for j in s if i != j)


def grouped(out, q):
    sums = lambda s: [sum(q[i]**t for i in s) for t in (1, 2, 3)]
    p1, p2, p3 = sums(range(len(q)))
    cycles = (len(q)-2)*(p1*p2-p3)
    for v, s in enumerate(out):
        p1, p2, p3 = sums(s)
        cycles -= ((len(s)-1)*(q[v]**2*p1+q[v]*p2) + (p2*p1-p3))
    return cycles


def verify(n):
    triples = list(combinations(range(n), 3))
    S = lcm(*range(1, n+1))
    H = sum(F(1, i) for i in range(1, n+1))
    B = 64*n
    scale = [F(1, 512)]
    while 4*scale[-1]/3 <= 2*(1+2*H**2):
        scale.append(4*scale[-1]/3)
    count = 0
    for x in boards(n):
        out = [{j for i, j in x if i == v} for v in range(n)]
        losses1 = [n-len(s) for s in out]
        winners = losses1.count(1)
        r = [S//d for d in losses1]
        p = [(B+d-1)//d for d in losses1]
        direct, rounded = 0, 0
        fwd, rev = 0, 0
        for a, b, c in triples:
            if (b in out[a]) == (c in out[b]) == (a in out[c]):
                if b not in out[a]:
                    a, b = b, a
                direct += pair_sum((a, b, c), r)
                rounded += pair_sum((a, b, c), p)
                fwd += r[a]*r[b]**2 + r[b]*r[c]**2 + r[c]*r[a]**2
                rev += r[b]*r[a]**2 + r[c]*r[b]**2 + r[a]*r[c]**2
        assert direct == grouped(out, r) == fwd+rev
        assert rounded == grouped(out, p)
        assert rev <= sum(r)**2*S and fwd <= 2*H*S**3
        mu = winners + F(direct, 6*S**3)
        est = winners + F(rounded, 6*B**3)
        assert F(1, 432) <= mu <= 1+2*H**2
        assert mu <= est <= F(17, 16)*mu
        level = max(a for a in scale if a <= est)
        assert level <= est < 4*level/3
        assert F(2, 3) <= F(4, 5)*F(15, 16)*mu/level
        assert F(4, 5)*F(17, 16)*mu/level <= F(4, 3)
        count += 1
    return count


if __name__ == "__main__":
    print("both totals and both concentration endpoints", sum(verify(n) for n in range(3, 7)))
