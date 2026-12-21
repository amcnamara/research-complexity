"""Exact two-step adaptive experiment on the Bell state (|00>+|11>)/sqrt(2)."""
from fractions import Fraction as F
from itertools import product


def flip(e):
    a, b, x, y = e
    return 1-a, 1-b, -x, -y


def psd(e):
    a, b, x, y = e
    return a >= 0 and b >= 0 and a*b >= x*x+y*y


def rounded(e, q):
    a, b, x, y = [round(q*z) for z in e]
    f = tuple(F(v, q+6) for v in [a+3, b+3, x, y])
    assert psd(f) and psd(flip(f))
    return f


def law(e, f0, f1):
    # Tr(E^T F)/2 on this Bell pair. Second effect depends on the first outcome.
    p = []
    for (a, b, x, y), f in [(e, f0), (flip(e), f1)]:
        for c, d, u, v in [f, flip(f)]:
            p.append(F(a*c+b*d+2*(x*u-y*v), 2))
    assert min(p) >= 0 and sum(p) == 1
    return p


def main():
    effects = [(0, 0, 0, 0), (1, 1, 0, 0), (1, 0, 0, 0), (F(1, 2**30), 0, 0, 0),
               (F(1, 2), F(1, 2), F(3, 10), F(2, 5)), (F(1, 2), F(1, 2), 0, F(1, 2)),
               (F(1, 3), F(2, 3), F(-1, 4), F(1, 5))]
    count = 0
    for q in (32, 128, 512):
        pairs = [(e, rounded(e, q)) for e in effects]
        for policy in product(pairs, repeat=3):
            exact, grid = zip(*policy)
            p, r = law(*exact), law(*grid)
            assert sum(abs(x-y) for x, y in zip(p, r))/2 <= F(12, q+6)
            count += 1
    print(count, "adaptive Bell policies passed")


if __name__ == "__main__":
    main()
