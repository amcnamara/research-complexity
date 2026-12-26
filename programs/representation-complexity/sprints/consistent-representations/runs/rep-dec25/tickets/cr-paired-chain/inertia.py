"""Exact real inertia tests on binary restrictions. No optimized choice of weights."""
from fractions import Fraction as Q
from itertools import product

from chunk import bilinear

# Pairs represent a+b sqrt(2). All inputs to div have fractional components.
zero, one = (Q(0), Q(0)), (Q(1), Q(0))


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c+2*b*d, a*d+b*c


def inv(x):
    a, b = x
    n = a*a-2*b*b
    return a/n, -b/n


def positive(x):
    a, b = x
    assert x != zero
    if a*b >= 0:
        return a+b > 0
    return (a > 0) == (a*a > 2*b*b)


def inertia(matrix):
    # Real symmetric congruence. If the diagonal vanishes, a nonzero
    # off-diagonal pair gives exactly one positive and one negative.
    pos = neg = 0
    A = matrix
    while A:
        ids = range(len(A))
        p = next((i for i in ids if A[i][i] != zero), None)
        if p is not None:
            left = [i for i in ids if i != p]
            if positive(A[p][p]):
                pos += 1
            else:
                neg += 1
            u = inv(A[p][p])
            d = {i: mul(A[i][p], u) for i in left}
            A = [[sub(A[i][j], mul(d[i], A[p][j]))
                  for j in left] for i in left]
        else:
            pair = next(((i, j) for i in ids for j in range(i) if A[i][j] != zero), None)
            if pair is None:
                break
            p, q = pair
            left = [i for i in ids if i not in pair]
            pos += 1
            neg += 1
            u = inv(A[p][q])
            A = [[sub(A[i][j], mul(u, add(mul(A[i][p], A[q][j]),
                                           mul(A[i][q], A[p][j]))))
                  for j in left] for i in left]
    return pos, neg


def coefficient(word, length, reset):
    if reset:
        return sum(word) % 2, (-1)**(sum(word)//2), 0
    bits = [2*b for b in word]
    pins, mask, sign = [], [0]*length, 1
    for j in range(0, len(word), length+1):
        part = bits[j:j+length]
        if j+length < len(word):
            pins.append(bits[j+length])
        sign *= (-1)**bilinear(mask, part)
        for d, a in enumerate(part):
            mask[d] ^= a
    power = sum(x*y for x, y in zip(word, word[1:]))
    return tuple(pins+mask), sign, power


def check(k, length, reset=False):
    def words(n):
        return list(product((0, 1), repeat=n))

    V = {z: coefficient(z, length, reset) for z in words(k)}

    def dot(z, w):
        a, b, c = V[z]
        u, v, e = V[w]
        if a != u:
            return zero
        m = Q(b*v*2**((c+e)//2))
        return (m, Q(0)) if (c+e) % 2 == 0 else (Q(0), m)

    def gram(i, initial=(((), ()),)):
        tails = words(k-i-len(initial[0][0]))
        def pair(z, w):
            val = zero
            for suffix in tails:
                for x, y in initial:
                    val = add(val, dot(z+x+suffix, w+y+suffix))
            return val
        return [[pair(z, w) for w in words(i)] for z in words(i)]

    # Compare kernels on all prefix words via their Gram. Redundancy
    # changes only the zero inertia, including for the four forms.
    ranks, tests = [], []
    for i in range(k+1):
        R, neg = inertia(gram(i))
        assert neg == 0
        ranks.append(R)
        if i+2 > k:
            continue
        remaining = k-i-2

        def mass(b):
            return sum(2**sum(x*y for x, y in zip((b,)+tail, tail))
                       for tail in words(remaining)) if not reset else 2**remaining

        h = [mass(b) for b in (0, 1)]
        weighted = [[h[b]*(1 if reset else 2**(a*b)) for b in (0, 1)] for a in (0, 1)]
        prob = [[Q(w, sum(row)) for w in row] for row in weighted]
        assert (prob[0][1] == prob[1][1]) == reset
        first = [gram(i, [((a,), (a,))]) for a in (0, 1)]
        levels = []
        for a_choices in ((0,), (1,), (0, 1)):
            for b in a_choices:
                pairs = [((a, b), (c, b)) for a, c in product(a_choices, repeat=2)]
                M = gram(i, pairs)
                for s, t in product(range(2**i), repeat=2):
                    for a in a_choices:
                        M[s][t] = sub(M[s][t], mul((prob[a][b], 0), first[a][s][t]))
                # Every product input must evaluate to zero. Group equal monomials.
                terms = {}
                for s, z in enumerate(words(i)):
                    for t, w in enumerate(words(i)):
                        key = tuple(x+y for x, y in zip(z, w))
                        terms[key] = add(terms.get(key, zero), M[s][t])
                assert set(terms.values()) == {zero}
                pos, neg = inertia(M)
                assert pos + neg <= R
                levels.append(neg)
        tests.append(levels)
    for i in range(k-2):
        if reset:
            assert not any(tests[i])
        else:
            assert ranks[i+2] >= 2*ranks[i]-sum(tests[i][2:])-sum(tests[i+1][:2])
    print(k, "reset" if reset else length, "ranks", ranks,
          "indices", ['/'.join(map(str, v)) for v in tests])
    return len(tests)*4


if __name__ == "__main__":
    count = sum(check(k, b) for k, b in [(3, 1), (5, 1), (5, 2), (6, 2),
                                          (7, 1), (7, 2), (7, 3)])
    print("quadratic tests", count+check(7, 0, True))
