"""Finite check of the exceptional matching prices and the margin test.

All prices and scaled gate values are integers. Complete graphs on 12 labels
admit exhaustive inspection of all vertex scores. The second length tests one
more stage than used in the asymptotic proof.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random

from penalty import matchings

N, T_SIZE = 12, 5
V = tuple(range(N))
E = tuple(combinations(V, 2))
D = len(E)
COLS = list(matchings(V))
RADIX = {e: 4**i for i, e in enumerate(E)}
A, R = 2**30, 2**50
rng = Random(112)


def matching(v):
    return set(rng.choice(list(matchings(sorted(v)))))


def trial(length):
    side = set(range(2*length))
    stars = {i: [e for e in E if i in e and (e[0] in side) == (e[1] in side)]
             for i in V}
    j = 2*length+1
    c = 16*D**2*4**D*A**j

    def f(w):
        return 2*max(sum(w[e] for e in m) for m in COLS)

    def h(w):
        return sum(max(w[e] for e in stars[i]) for i in V)

    def check(w):
        # F,H doubled, margin and residuals scaled by four times c.
        total = sum(w.values())
        fw, hw = f(w), h(w)
        v = {s: {e: c*w[e]+s*total*RADIX[e] for e in E} for s in (-1, 1)}
        change = max(f(v[s])+h(v[-s]) for s in v) - c*(fw+hw)
        margin = max(0, total-2*change)
        if fw != hw:
            assert margin == 0
        pos = 2*c*(fw-hw) - margin
        neg = 2*c*(hw-fw) - margin
        assert 2*c*hw + max(0, pos) - max(0, neg) == 2*c*fw
        return pos, neg

    def price(opponent):
        a, b = set(side), set(V)-side
        target = set()
        digits = []
        for i in range(length):
            if i == 0 and opponent:
                u = set(rng.sample(sorted(a), 2)+rng.sample(sorted(b), T_SIZE-2))
                z = rng.choice(sorted(u & b))
                other = rng.choice(sorted(b-u))
            else:
                z, other = rng.sample(sorted(a), 2)
                u = set(rng.sample(sorted(b), T_SIZE-1)) | {z}
            fixed = matching(u-{z}) | {tuple(sorted((z, other)))}
            a -= u | {other}
            b -= u | {other}
            digits.extend((set(combinations(sorted(u), 2)), fixed))
            target |= fixed
        target |= matching(a | b)
        digits.append(target)
        w = {e: rng.randint(-R, R)+R*sum(A**(j-i) for i, d in enumerate(digits) if e in d)
             for e in E}
        if not opponent:
            for i in V:
                assert max(stars[i], key=w.get) in target
                assert sum(w[e] == max(w[f] for f in stars[i]) for e in stars[i]) == 1
        assert f(w) == 2*sum(w[e] for e in target)
        return w

    opp = price(True)
    _, negative = check(opp)
    assert negative >= c*R*A**j
    for _ in range(12):
        w = price(False)
        assert max(check(w)) < 0
        assert negative * 2*A > 4*c*max(abs(w[e]-opp[e]) for e in E)
    for scale in (0, 1, 2, 7, 19):
        for _ in range(4):
            check({e: rng.randint(-scale, scale) for e in E})
    # Uniform stages. Count qualifying choices including the outside mate.
    mass = Fraction(1)
    for i in range(length):
        n, s, t = N-i*(T_SIZE+1), 2*(length-i), T_SIZE
        count = sum(sum(1 for z in u if z < s for y in range(s) if y not in u)
                    for u in combinations(range(n), t) if sum(x < s for x in u) == 1)
        assert count == s*comb(n-s, t-1)*(s-1)
        step = Fraction(count, comb(n, t)*t*(n-t))
        assert step == Fraction(s*(s-1)*comb(n-s, t-1), n*(n-t)*comb(n-1, t-1))
        mass *= step
    return mass


if __name__ == "__main__":
    print(len(COLS), "winners scored, event masses", *(trial(l) for l in (1, 2)))
