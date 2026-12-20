"""Exact checks for the finite conversion test. No floating point sampling."""
from fractions import Fraction as F
from random import Random

rng = Random(20261220)


def row(n):
    x = [rng.choice((0, 1, 2, 7, 113)) for _ in range(n)]
    if not sum(x):
        x[0] = 1
    return [F(i, sum(x)) for i in x]


def overlap(a, b):
    return sum(min(x, y) for x, y in zip(a, b))


def converse(b, s, g):
    # All rows use the same decoding alphabet. Joint success masks are latent.
    N, M, G = 2**s, 2**b, 2**g
    y, z = range(3), range(4)
    A = row(len(y))
    B = row(len(z))
    decoder = [[row(len(z)) for _ in y] for _ in range(N*M)]
    p = sum([row(M) for _ in range(N)], [])
    D = [[sum(A[i]*v[i][j] for i in y) for j in z] for v in decoder]
    actual = [sum(w*r[j]/N for w, r in zip(p, D)) for j in z]
    retained = [F(0) for _ in z]
    thin = tail = 0
    for w, r in zip(p, D):
        if w*M*G < 1:
            thin += w/N
            continue
        price = next(i for i in range(b+g+1) if 2**i*w >= 1)+g
        assert w/N <= F(2**(b+2*g-price), N*M)
        for j in z:
            if r[j] <= N*2**price*B[j]:
                retained[j] += w*r[j]/N
            else:
                assert actual[j] > G*B[j]
                tail += 1
    assert thin <= F(1, G) and sum(actual) == 1
    assert overlap(retained, B) >= overlap(actual, B)-F(2, G)
    return thin > 0, tail


def clocks(n, m):
    p, q = row(n), row(n)
    agreement = 0
    for i, w in enumerate(p):
        if not w or not q[i]:
            continue
        # Conditional on U=i, integrate the exponential against race time.
        extra = sum(max(0, w*v/q[i]-u) for u, v in zip(p, q))
        success = m/(m+extra)
        assert 1-success <= w/(m*q[i])
        agreement += w*success
    assert 0 <= agreement <= 1


def clipping():
    # Exact two-point mixture. The clipped mean can exceed target b.
    for _ in range(500):
        p, q = row(2)
        b = row(4)[0]
        cap = 2**rng.randrange(4)
        x, y = [min(cap*b, row(3)[0]) for _ in range(2)]
        mean = p*x+q*y
        variance = p*x*x+q*y*y-mean*mean
        assert 0 <= variance <= cap*b*mean
        deficit = min(mean, b)-p*min(x, b)-q*min(y, b)
        assert 0 <= deficit and deficit**2 <= variance


if __name__ == "__main__":
    cases = [converse(b, s, g) for b in range(4) for s in range(3)
             for g in (1, 2, 4) for _ in range(20)]
    print("Protocol rows, rows dropping thin atoms, tail cells:",
          len(cases), sum(a for a, _ in cases), sum(b for _, b in cases))
    for n in range(1, 11):
        for m in (1, 2, 4, 8):
            for _ in range(20):
                clocks(n, m)
    clipping()
    print("800 conditional clock races and 500 clipping tests passed")
