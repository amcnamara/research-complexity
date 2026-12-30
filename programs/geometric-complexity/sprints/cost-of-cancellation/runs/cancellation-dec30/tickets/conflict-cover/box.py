"""Check the cube decomposition on affine slices of a four-position parity hull."""

from fractions import Fraction as F
from itertools import product


def ham(a, b):
    return sum(x != y for x, y in zip(a, b, strict=True))


def beta(x, z, checks):
    def parity(a, b):
        return sum(i*j for i, j in zip(a, b, strict=True)) % 2

    return F(sum(parity(x, c) != parity(z, c) for c in checks), len(checks))


def test():
    tested = invalid = erased = zeros = 0
    # Two even pairs, shifted in both pairs. Erasing a coordinate makes
    # that pair's check unusable. Redundant check lists are deliberately tiny.
    for mask in ((0, 1, 2, 3), (0, 1, 2), (1, 2, 3), (1, 3)):
        restrict = lambda x: tuple(x[i] for i in mask)
        high = {restrict((u, u, v, v)) for u, v in product((0, 1), repeat=2)}
        low = {restrict((u, 1-u, v, 1-v)) for u, v in product((0, 1), repeat=2)}
        checks = [restrict(c) for c in ((1, 1, 0, 0), (0, 0, 1, 1))
                  if sum(restrict(c)) == 2] or [(0,)*len(mask)]
        words = list(product((0, 1), repeat=len(mask)))
        m = len(mask)
        M = 1+2*m
        for mode in ("signed", "block"):
            blocks = [tuple(j for j, bit in enumerate(mask) if bit//2 == k)
                      for k in (0, 1)]
            blocks = [b for b in blocks if b]
            if mode == "signed":
                blocks = [(j,) for j in range(m)]

            def contributions(s, y, used):
                for b, flag in zip(blocks, used, strict=True):
                    ok = all(s[j] == y[j] for j in b)
                    yield flag * (1 if ok else -1 if mode == "signed" else 0)

            def top(x):
                return max(sum(contributions(x, y, (1,)*len(blocks)))
                           if mode == "block" else m-ham(x, y) for y in high)

            caps = set(map(top, low))
            assert len(caps) == 1
            cap = caps.pop()
            for x, z in product(low, words):
                b = beta(x, z, checks)
                assert b <= ham(x, z)
                assert (b == 0 and z in low) or (b >= F(1, 4) and z not in low)
                for y, used in product(high, product((0, 1), repeat=len(blocks))):
                    raw = list(contributions(z, y, used))
                    pay = list(contributions(x, y, used))
                    col = cap - sum(raw) + 4*m*b
                    mid = 4*m*(ham(x, z)-b)
                    end = [2*sum(x[j] != z[j] for j in J) + a-c
                           for J, a, c in zip(blocks, raw, pay, strict=True)]
                    slack = cap-sum(pay)+2*M*ham(x, z)
                    assert min(col, mid, *end) >= 0 and col+mid+sum(end) == slack
                    invalid += sum(raw) > cap
                    tested += 1
                    zeros += slack == 0
                    erased += m < 4
    assert min(tested, invalid, erased, zeros) > 0
    return tested, invalid, erased, zeros


if __name__ == "__main__":
    print("entries, excessive raw scores, masked entries, zeros:", test())
