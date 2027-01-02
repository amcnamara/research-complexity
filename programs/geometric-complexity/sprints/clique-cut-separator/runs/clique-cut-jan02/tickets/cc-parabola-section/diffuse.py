"""Opposite-pair span check on four independent bits. Units are four times g."""
from fractions import Fraction as F
from itertools import combinations, product
from groups import plus, literal, norm, read, pairs


def verify(k):
    n = 2*k

    def tight(a, y):
        return {tuple(sorted((2*a, 2*a+1, y))): F(1)}

    def offset(a):
        if a == 0:
            return {}
        return plus(plus(tight(a, 0), tight(a, 1)), plus(tight(0, 2*a), tight(0, 2*a+1)), -1)

    def switched(a, y):
        return plus(tight(a, y), offset(a), F(-1, 2))

    def physical(I):
        return plus({}, literal(I, (1, 1, 1)), F(1, 2))

    count = words = 0
    largest = 0
    for triple in combinations(range(k), 3):
        for signs in product((-1, 1), repeat=3):
            rep = plus({(): F(1)}, {(): 1, (0, 1): 1}, F(-3, 2))
            corr = {}
            for i, j in pairs(3):
                a, b = triple[i], triple[j]
                s, t = signs[i], signs[j]
                rep = plus(rep, {(2*a, 2*b): 1}, s*t)
                rep = plus(rep, {(): 1, (0, 1): 1}, F(s*t, 2))
                if s < 0:
                    corr = plus(corr, switched(a, 2*b+int(t < 0)))
                if t < 0:
                    corr = plus(corr, switched(b, 2*a), s)
            assert norm(corr) <= 18
            largest = max(largest, norm(corr))
            real = physical(tuple(2*a+int(s < 0) for a, s in zip(triple, signs)))
            for E, w in corr.items():
                assert len(set(i//2 for i in E)) == 2
                assert 1-w/18 >= 0
                real = plus(real, physical(E), -w)
            assert norm(plus(real, rep, -1)) == 0
            count += 1
            for x in product((-1, 1), repeat=k):
                y = [value for t in x for value in (t, -t)]
                assert 2*read(rep, y) == read(literal(triple, signs), x)
                words += 1
    return count, words, largest


def check_controls(s):
    n = 3*s+2
    q = s+2
    hits = [0]*n
    p = {}
    for r, A in enumerate(combinations(range(3*s), s)):
        mask = (*A, n-2, n-1)
        wt = 1+r % 7
        for i in mask:
            hits[i] += wt
        p = plus(p, literal(mask, [1]*q), wt)
    for i in range(n):
        incident = [abs(v) for key, v in p.items() if i in key]
        assert sum(incident)-2*max(incident) == 4*hits[i] > 0  # units of 8g
    assert sum(abs(p[i,]) for i in range(n)) >= 2*p[()]
    return n


if __name__ == "__main__":
    print("lifts, restricted words, max correction norm", verify(5))
    print("control-face rows checked", sum(check_controls(s) for s in range(2, 6)))
