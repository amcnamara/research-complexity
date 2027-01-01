"""One rational instance. Check all scalar minors through size three on six bits."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

n, d, m = 6, 3, 8
rng = Random(9729)


def norm_sq(v):
    return sum(x*x for x in v)


def reflect(v, w):
    scale = 2 * sum(x*y for x, y in zip(v, w)) / norm_sq(w)
    return [x-scale*y for x, y in zip(v, w)]


def rotate(c, s, x, y):
    return c*x-s*y, s*x+c*y


def phase():
    t = F(rng.randint(-12, 12), 11)
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


frames = [[[F(rng.randint(-7, 7)) for _ in range(m)] for _ in range(2)] for _ in range(9)]
banks = [[[[phase(), phase()] for _ in range(n)] for _ in range(d)] for _ in range(8)]


def vector(b):
    f = int(any(b))
    v = [F(f)] + [F(0)]*(m-1)
    for layer, frame in enumerate(frames):
        for w in frame:
            v = reflect(v, w)
        if layer < 8:
            for j, bank in enumerate(banks[layer]):
                for bit, pair in zip(b, bank):
                    i = 2+2*j
                    v[i], v[i+1] = rotate(*pair[bit], v[i], v[i+1])
    assert norm_sq(v) == f
    return v


def det(a):
    if len(a) == 1:
        return a[0][0]
    if len(a) == 2:
        return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    (x, y, z), (a, b, c), (l, h, i) = a
    return x*(b*i-c*h)-y*(a*i-c*l)+z*(a*h-b*l)


def check():
    modulus = 1000000007
    table = {}
    for w in product((0, 1), repeat=n):
        y = vector(w)[0]
        table[w] = y.numerator * pow(y.denominator, -1, modulus) % modulus
    counts = [0]*d
    for split in product((0, 1), repeat=n):
        if not split[0] or all(split):
            continue
        rows = list(product((0, 1), repeat=sum(split)))
        cols = list(product((0, 1), repeat=n-sum(split)))
        def entry(row, col):
            ij = [iter(col), iter(row)]
            return table[tuple(next(ij[x]) for x in split)]
        mat = [[entry(row, col) for col in cols] for row in rows]
        for k in range(1, d+1):
            for I in combinations(range(len(rows)), k):
                for J in combinations(range(len(cols)), k):
                    # Just one missing word. Every larger square has a matching.
                    if k == 1 and I == (0,) and J == (0,):
                        continue
                    A = [[mat[i][j] for j in J] for i in I]
                    assert det(A) % modulus
                    counts[k-1] += 1
    print(len(table), "rational length checks. Active minors by order", counts)


if __name__ == "__main__":
    check()
