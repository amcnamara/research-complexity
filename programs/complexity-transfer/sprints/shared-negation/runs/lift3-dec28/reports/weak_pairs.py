"""Small arithmetic, ordered-contrast and false-positive controls. No host-size inference."""
from itertools import product
from fractions import Fraction as Q


def clipping():
    n = 0
    for d, q, b in product(range(1, 8), range(13), range(29)):
        for a in range(b, 41):
            r = b // d
            g = int(a >= q+(r+1)*d)
            if a <= b+q or a >= b+q+d:
                assert g == int(a >= b+q+d)
            for j in range(30):
                assert (2*r+g >= 2*j+1) == (b >= (j+1)*d or
                        (b >= j*d and a >= q+(j+1)*d))
                n += 1
    return n


def telescope():
    # The three values per step are expectations of a positive test
    # before, on a replacement, and on a failed replacement.
    n = 0
    for h in range(1, 5):
        for t in product(range(4), repeat=h+1):
            for v in product(range(4), repeat=h):
                if any(max(v[i], t[i+1]) > t[i] for i in range(h)):
                    continue
                gap = sum(t[1:])-sum(v)
                assert -3 <= gap <= h * max([0]+[t[i+1]-v[i] for i in range(h)])
                n += 1
    return n


def two_signs():
    # The compressed two-control classifier on arbitrary repeated
    # permissions. All subsets of a choice of representatives are included.
    n = 0
    for w in product((0, 1), repeat=10):
        left = int(any(w[:2]) and any(w[2:4]))
        right = int(any(w[4:6]) and any(w[6:8]))
        data = w[8] & w[9]
        test = right | (left & data)
        assert test == any((a ^ b) and a <= right and b <= min(left, data)
                           for a, b in product((0, 1), repeat=2))
        if left and not right:
            assert test == data
        n += 1
    return n


def margin():
    n = 0
    for m in range(1, 21):
        for i, j in product(range(101), repeat=2):
            p, q = Q(i, 100), Q(j, 100)
            if p < 2*q+Q(1, m):
                continue
            assert q <= p/2
            assert Q(3, 4)*p-Q(5, 8)*p >= Q(1, 8*m)
            n += 1
    return n


if __name__ == "__main__":
    print("bin", clipping(), "path", telescope(), "controls", two_signs(), "margin", margin())
