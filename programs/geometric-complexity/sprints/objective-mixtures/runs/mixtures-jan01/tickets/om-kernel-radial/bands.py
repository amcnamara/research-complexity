"""Exact equal-singleton witnesses and the actual crossed masks of bands.md."""

from fractions import Fraction as F
from itertools import combinations


def freq(r):
    return ([F(3, 2*r)+F(2*i-2*r-1, 64*r*r) for i in range(1, 2*r+1)]
            + [1-F(3, r)+F(2*j-r-1, 64*r*r) for j in range(1, r+1)])


def tests(r):
    p = r//2
    single = freq(r)
    assert sum(single) == r and all(a < b for a, b in zip(single, single[1:]))
    m = 2*(r-p)
    fixed, never = set(range(0, m, 2)), set(range(1, m, 2))
    variable, padding = set(range(m, m+p)), list(range(m+p, 2*r))
    outside = list(range(2*r, 3*r))

    def pad(a):
        return a | set(outside[:r-len(a)])
    fixed_masks = [pad({0, i}) for i in range(2*r)] + [pad({0} | never)]
    assert all(len(a) == r for a in fixed_masks)
    subsets = [set(x) for j in range(p+1) for x in combinations(variable, j)]
    crossed = 0
    for J in subsets:
        v = fixed | J | set(padding[:p-len(J)])
        mu = sum(single[i] for i in v)
        assert abs(mu-F(3, 2)) <= F(1, 32)
        restored = [0]*(3*r)
        for j, w in [(1, 2-mu), (2, mu-1)]:
            mean = [x + ((j-mu)/r if i in v else (mu-j)/(2*r))
                    for i, x in enumerate(single)]
            assert all(0 < x < 1 for x in mean)
            assert sum(mean[i] for i in v) == j and sum(mean) == r
            restored = [a+w*b for a, b in zip(restored, mean)]
        assert restored == single
        assert all(1 <= len(v & a) <= 2 for a in fixed_masks)
        for I in subsets:
            a = pad(I)
            assert len(a) == r and len(a & v) == len(I & J)
            crossed += 1
    return len(subsets), crossed


if __name__ == "__main__":
    sizes = [tests(r) for r in range(8, 19)]
    print("singleton laws and crossed entries", *map(sum, zip(*sizes)))
