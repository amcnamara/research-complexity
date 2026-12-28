"""Bounded tests for endpoint, bracket and product calculations.

Integer/Fraction tests for paths, powers and recurrences. Floating-point
checks below only test evaluations of (8)--(11), not the hand proof.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import acos, comb, cos, exp, fsum, log, pi, prod, sin


def stacks():
    steps = 0
    for n in range(9):
        for letters in product("01", repeat=n):
            tail = "".join(letters)
            for sym in "01":
                long = sym + tail
                for p in (2, 3, 4):
                    def powers(s):
                        out = defaultdict(lambda: [0]*6)
                        for i in range(len(s)-p):
                            v = s[i:i+p+1]
                            for d in range(6):
                                out[v][d] += i**d
                        return out
                    after, before = powers(long), powers(tail)
                    for word in after.keys() | before.keys():
                        for l, moment in enumerate(after[word]):
                            e = int(l == 0 and long.startswith(word))
                            assert moment == e + sum(
                                comb(l, j) * before[word][j] for j in range(l+1))
                        steps += 1
                    if len(long) > p:
                        for next_letter in "01":
                            v = long[:p] + next_letter
                            other = long[:p] + str(1-int(next_letter))
                            def periodic(z):
                                return any(z[:len(z)-g] == z[g:]
                                           for g in range(1, p//2 + 1))
                            assert not (periodic(v) and periodic(other))
    return steps


def cyclic_keys():
    # Compare signs after deleting high digits of the key, on interval
    # lengths 1..6. Wrap the initial phase deliberately in both directions.
    cases = 0
    for length in range(1, 5):
        mod = 12*length + 1
        for lengths in product(range(1, 7), repeat=length):
            for start in range(mod):
                end = (start + sum(lengths)) % mod
                residue = (end-start) % mod
                assert 0 < 2*residue < mod
                assert ((start-end) % mod)-mod == -sum(lengths)
                cases += 1
    return cases


def strip_check():
    # Exact digit totals on floor-slope squares. The recurrent sum uses
    # the excluded endpoints, including when no cells intervene.
    cases = 0
    for numer in range(8, 42, 3):
        alpha = F(numer, 7)
        for t in range(80):
            p, q = (2, 1) if alpha <= 3 else (1, 3)
            beta = p*alpha/q
            def val(x, a):
                return int(x*a)
            def carry(x):
                return p*val(x, alpha)-q*val(x, beta)
            for left in (0, 1, 7, 53):
                for gap in (0, 1, 19, 87):
                    right = left + 1 + gap
                    z = val(right, alpha)-val(left+1, alpha)
                    w = val(right, beta)-val(left+1, beta)
                    assert p*z-q*w == carry(right)-carry(left+1)
                    assert abs(p*z-q*w) <= 3
                    assert gap <= z <= 6*gap
                    cases += 1
            alpha = beta
    return cases


def affine_moment_test():
    # Finite-exchangeable draws without replacement can have negative
    # formal variance. Test (6) directly in that regime.
    tests = 0
    for j, u in ((0, 6), (11, 12), (1, 101), (200, 201)):
        for m in range(2, 8):
            for hits in range(1, m):
                # The first l conditional means of the indicator product.
                b = [F(comb(hits, l), comb(m, l)) for l in range(m+1)]
                a = [sum(comb(l, i)*j**(l-i)*(u-j)**i*b[i]
                         for i in range(l+1)) for l in range(m+1)]
                assert a[2] < a[1]**2
                for k in range(1, 10):
                    roots = [F(k*(t+1), 3) for t in range(m)]
                    v = a
                    for r in roots:
                        v = [x-y/r for x, y in zip(v, v[1:])]
                    assert abs(v[0]) <= prod(max(abs(1-j/r), abs(1-u/r))
                                             for r in roots)
                    tests += 1
    return tests


def filters():
    # Largest perturbed root product for each real test point.
    one = many = 0
    for M in (2, 3, 5, 10, 20):
        B, N = M*M, 8*M
        eta = 1/(4*N**3)
        roots = [B * sin(pi*j/N)**2 for j in range(1, N)]
        def log_max(x):
            y = (1-eta)*x
            return fsum(log(max(abs(1-x/r), abs(1-y/r))) for r in roots)
        def check_scale(x):
            bound = log_max(x)
            if x <= 1/8:
                assert bound <= log(1-(1-eta)*x/B) + 1e-8
            if x <= B:
                assert bound <= -log(16*x) + 1e-8
                # Also check the unperturbed kernel identity.
                if x >= 1/16:
                    t = acos(max(-1.0, 1-2*x/B))
                    val = prod(1-x/r for r in roots)
                    assert abs(val-(1-cos(N*t))*B/(2*N*N*x)) < 1e-9
            if x >= B:
                assert bound <= (N-1)*log(16*x/B) + 1e-7

        for x in roots + [B*exp(-k/80) for k in range(-200, 1500)]:
            check_scale(x)
            one += 1
        c, h = 64*N, 6
        m = (N-1)*sum(c**i for i in range(h))
        # Strip off the repetition q by taking its qth root.
        for k in range(1001):
            x = exp(-log(8) + k/1000*(log(8)+(h+1)*log(B)))
            v = fsum(c**i * log_max(x/B**i) for i in range(h))
            if x <= B**h:
                assert v <= -log(2)
            else:
                assert v <= m*log(32*x/B**h)
            many += 1
    return one, many


if __name__ == "__main__":
    print("window updates", stacks())
    print("short cyclic keys", cyclic_keys())
    print("strip intervals", strip_check())
    print("negative variance tests", affine_moment_test())
    print("one and several scales", filters())
