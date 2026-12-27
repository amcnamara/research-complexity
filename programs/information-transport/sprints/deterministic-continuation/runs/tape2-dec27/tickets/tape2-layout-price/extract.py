"""Check both changes of arity and the timed-filter injection in dependency.md."""
from itertools import combinations, product
from math import isqrt


def collisions():
    count = 0
    for m in range(2, 5):
        tags = list(product((0, 1), repeat=m))
        for t in range(1, m):
            for k in range(2 << t, len(tags)+1):
                for chosen in combinations(tags, k):
                    pairs = [(a, b) for a in chosen for b in chosen if a != b and a[:t] == b[:t]]
                    encodings = {a + b[t:] for a, b in pairs}
                    assert len(pairs) == len(encodings)
                    assert all(len(e) == 2*m-t and (e[:m], e[:t]+e[m:]) in pairs for e in encodings)
                    assert len(encodings)*(2 << t) >= k*k
                    count += 1
    print("families with a repeated prefix and all oriented encodings", count)


def threshold(n, a, b):
    # Exact integer b-th root of 2^(a*n), Newton from above.
    z = 1 << (a*n)
    s = 1 << ((a*n+b-1)//b)
    while True:
        y = ((b-1)*s + z//(s**(b-1)))//b
        if y >= s:
            assert s**b <= z < (s+1)**b
            return s
        s = y


def params(n, a, b):
    s = threshold(n, a, b)
    l = s.bit_length()-1
    j = (l-1).bit_length()
    u, w = s*l, 1 << (3*j)
    m = (3*u//(4*w))*w
    r = (u+3)//4 + s*(isqrt(l-1)+1)
    return u, m, r


def arities():
    tested = 0
    for a, b in [(1, 9), (1, 16), (3, 25)]:
        for d in (256, 512, 1024, 2052):
            size = 1 << d
            n = d*b//a
            while 5*params(n-1, a, b)[0] >= 21*size:
                n -= 1
            u, m, r = params(n, a, b)
            assert 5*params(n-1, a, b)[0] < 21*size <= 5*u < 25*size
            assert size <= r < m
            # lambda = 6/5. Test against the actual first-order target K.
            while 6*params(n, a, b)[0] > 5*size:
                n -= 1
            u, m, r = params(n, a, b)
            assert 6*u <= 5*size < 6*params(n+1, a, b)[0]
            t = 2*m-size
            assert 0 < t <= m-r-2
            tested += 1
    print("arity pairs", tested)


if __name__ == "__main__":
    arities()
    collisions()
