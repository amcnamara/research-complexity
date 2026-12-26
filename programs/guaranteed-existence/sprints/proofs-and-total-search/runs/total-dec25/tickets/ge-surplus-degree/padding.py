"""Exhaust rectangular masks. Check corrected padding, moments and balanced bound."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial, lcm, perm, prod


def moments(r, n, s):
    # T counts coincidences with a fixed injection.
    N, h = r*n, perm(r, n)
    counts = [comb(n, t)*sum((-1)**a*comb(n-t, a)*perm(r-t-a, n-t-a)
                             for a in range(n-t+1)) for t in range(n+1)]
    assert sum(counts) == h and min(counts) >= 0
    assert sum((3**t)*c for t, c in enumerate(counts)) == sum(
        comb(n, a)*2**a*perm(r-a, n-a) for a in range(n+1))

    def p(k):
        return Q(perm(s, k), perm(N, k)) if k <= s else 0

    return h*p(n), h*sum(c*p(2*n-t) for t, c in enumerate(counts))


def words(r, n):
    return [sum(1 << (r*j+i) for j, i in enumerate(inj))
            for inj in permutations(range(r), n)]


def exhaustive(r, n):
    real, square = words(r, n), words(r, r)
    N, h = r*n, perm(r, n)
    dummy = ((1 << (r*r))-1) ^ ((1 << N)-1)
    extensions = factorial(r-n)
    u = lcm(*range(1, r+1))
    weights = [0]+[factorial(j)**(u//j) for j in range(1, r+1)]
    by_size = defaultdict(Counter)
    by_profile = defaultdict(set)
    for mask in range(1 << N):
        s = mask.bit_count()
        b = [((mask >> (j*r)) & ((1 << r)-1)).bit_count() for j in range(n)]
        cnt = sum(mask & inj == inj for inj in real)
        padded = sum((mask | dummy) & pi == pi for pi in square)
        assert padded == extensions*cnt
        assert padded**u <= prod(weights[j] for j in b)*weights[r]**(r-n)
        d, a = divmod(s, n)
        assert prod(weights[j] for j in b) <= weights[d]**(n-a)*(weights[d+1]**a if a else 1)
        by_size[s][cnt] += 1
        by_profile[tuple(sorted(b))].add(cnt)

    for s, dist in by_size.items():
        mean, second = moments(r, n, s)
        assert sum(dist.values()) == comb(N, s)
        assert sum(t*c for t, c in dist.items()) == mean*comb(N, s)
        assert sum(t*t*c for t, c in dist.items()) == second*comb(N, s)
        d, a = divmod(s, n)
        balanced = Q(h*d**(n-a)*(d+1)**a, r**n)
        assert max(dist) >= balanced
    assert max(by_size[n]) == 1 and max(by_size[N]) == h
    print(f"r={r} n={n} masks={1 << N} extensions={extensions} "
          f"maxima={[max(by_size[s]) for s in range(N+1)]}")
    if (r, n) == (5, 3):
        print(f"same degree profile (2,2,2) responses={sorted(by_profile[(2,)*3])}")
        assert min(by_profile[(2,)*3]) == 0 and max(by_profile[(2,)*3]) > 0
        assert extensions == 2 and factorial(n)//extensions == 3
    if (r, n) == (5, 2):
        assert factorial(n) == 2 and extensions == 6


def dense(n):
    r = 2*n-1
    s = n*n//2-n
    alpha = Q(s, r*n)
    mean, second = moments(r, n, s)
    correction = mean/(perm(r, n)*alpha**n)
    relative_variance = second/mean**2-1
    assert relative_variance >= 0
    print(f"n={n} degree={s+n} random mean / independent mean={float(correction):.6f} "
          f"relative variance={float(relative_variance):.6f} "
          f"dual bound <= {float(factorial(n)/mean):.6g}")


if __name__ == "__main__":
    for shape in ((3, 2), (5, 2), (4, 3), (5, 3), (4, 4)):
        exhaustive(*shape)
    for n in (8, 16, 32, 64, 128, 256):
        dense(n)
