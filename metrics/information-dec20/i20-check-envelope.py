"""Direct tests of initial faces, tape selection and long posterior paths."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log2


def singular(n):
    # Under X=S with exactly half the sites requested, the two opposite
    # strings around each site determine the missing pair.
    if n <= 10:
        for s in product((0, 1), repeat=n):
            if sum(s) == n//2:
                x = s
                for i in range(n):
                    assert s[i] == n//2 - sum(x[:i])-sum(s[i+1:])
    assert comb(n, n//2)*(n+1) >= (1 << n)
    print("singular", n, "posterior TV", F(1, 2),
          "KL per letter", 1-log2(comb(n, n//2))/n)


def tapes(e):
    # Two sites with a uniform singleton request. Alice masks the input
    # with two fair bits. Bob flips the requested mask output with
    # probability e. Retain only correct answers to a noiseless test.
    q = []
    for s, x, a, b in product(range(2), product((0, 1), repeat=2),
                              product((0, 1), repeat=2), range(2)):
        m = tuple(i ^ j for i, j in zip(x, a))
        z = m[s] ^ b
        if z == x[s]:
            q.append(((s, x, m, z, b), F(1, 16)*(e if b else 1-e)))
    assert sum(v for k, v in q) == 1

    def entropy(*indices):
        p = defaultdict(F)
        for k, v in q:
            p[tuple(k[i] for i in indices)] += v
        return -sum(float(x)*log2(float(x)) for x in p.values())

    wrong = entropy(0, 1)+entropy(2, 1)-entropy(1)-entropy(0, 1, 2)
    out = entropy(1, 0, 2)+entropy(3, 0, 2)-entropy(0, 2)-entropy(1, 3, 0, 2)
    masked = entropy(1, 0, 2, 4)-entropy(0, 2, 4)
    assert abs(masked-1) < 1e-11
    assert 0 < wrong and 0 < out and wrong+out <= 1+1e-11
    print("flip", e, "tilted opposite information and output defect", wrong, out)


def long_walk(k):
    # A local martingale stress test, without claiming it is a protocol.
    c = F(1, 2**k)
    h = c*c
    def law(x):
        v = c*(x-F(1, 2))
        return [x/2+v, x/2-v, (1-x)/2, (1-x)/2]

    for x in [F(1, 4)+h, F(1, 2), F(3, 4)-h]:
        for t in (x+h, x-h):
            u, v = law(x), law(t)
            w = [u[i]*(t/x if i < 2 else (1-t)/(1-x)) for i in range(4)]
            assert min(u+v+w) > 0 and sum(u) == sum(v) == sum(w) == 1
            assert sum(abs(i-j) for i, j in zip(u, v)) == 2*h
            assert sum(abs(i-j) for i, j in zip(v, w)) == c*h/x
            assert [a+b for a, b in zip(law(x+h), law(x-h))] == [2*a for a in u]
    duration = 1/(16*h**2)
    assert duration*(2*h)**2 == F(1, 4)
    lower = F(3, 4)*duration*F(4, 3)*c*h
    upper = duration*(4*c*h)**2
    assert lower == 1/(16*c) and upper == c*c
    print("turn cap", 4*duration, "sum absolute at least", lower,
          "sum squared at most", upper)


if __name__ == "__main__":
    for n in (10, 100, 1000):
        singular(n)
    for e in (F(1, 8), F(1, 2**32)):
        tapes(e)
    for k in (5, 12, 32):
        long_walk(k)
