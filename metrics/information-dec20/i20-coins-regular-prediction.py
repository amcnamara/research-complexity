"""Exact checks for conditional posterior changes and large feature alphabets."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def posterior():
    # X, J, observations, deterministic features, positive integer weight.
    data = []
    for x in product(range(3), repeat=3):
        j = (x[0]+x[2]) % 2
        w = (x[1]+3*x[2], (x[0]+x[1]) % 3, x[0]+3*x[1]+9*x[2])
        for y in product(range(2), repeat=3):
            m = 1+x[0]+x[1]*x[2]
            for a, b in zip(x, y):
                m *= a if b else 2-a
            if m:
                data.append((x, j, y, w, m))
    tests = 0
    for l in range(3):
        coarse, fine = Counter(), Counter()

        def key(j, y, w, i):
            return j, y[:l]+y[l+1:], w[:i]

        for _, j, y, w, m in data:
            for i in range(4):
                a = key(j, y, w, i)
                coarse[a] += m
                fine[a, y[l]] += m
        for _, j, y, w, m in data:
            for i in range(1, 4):
                a = key(j, y, w, i-1)
                b = key(j, y, w, i)
                pre = F(fine[a, y[l]], coarse[a])
                post = F(fine[b, y[l]], coarse[b])
                guess = F(fine[b, y[l]], fine[a, y[l]])
                leave = F(coarse[b], coarse[a])
                assert guess/leave == post/pre
                tests += 1
        for a, count in coarse.items():
            if len(a[-1]) == 3:
                continue
            branches = [b for b in coarse if b[2] and b[:2] == a[:2] and b[2][:-1] == a[2]]
            assert sum(coarse[b] for b in branches) == count
            for bit in range(2):
                assert sum(fine[b, bit] for b in branches) == fine[a, bit]
    return len(data), tests


def marker():
    # Exactly one feature carries the entire n-bit input at its marked site.
    # Even with the marker supplied to the predictor, the entropy is n bits.
    for n in range(2, 10):
        words = range(1 << n)
        for i in range(n):
            encoded = {tuple(1+x if j == i else 0 for j in range(n)) for x in words}
            assert len(encoded) == 1 << n
            assert all(sum(a != 0 for a in w) == 1 for w in encoded)
    return 8


if __name__ == "__main__":
    print("Posterior rows and likelihood identities:", posterior())
    print("Marker sizes:", marker())
