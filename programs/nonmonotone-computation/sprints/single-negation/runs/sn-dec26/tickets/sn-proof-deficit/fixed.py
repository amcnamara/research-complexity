"""Three-bit tables for (9), with all positive exteriors and separators."""
from collections import Counter
from functools import cache
from itertools import product

M = 3
FULL = (1 << M) - 1
WORDS = range(1 << M)
TABLE = (1 << len(WORDS)) - 1


def mask(pred):
    return sum(1 << i for i in WORDS if pred(i))


def value(bits, i):
    return (bits >> i) & 1


def dual(bits):
    return mask(lambda i: not value(bits, i ^ FULL))


def subwords(x):
    y = x
    while True:
        yield y
        if y == 0:
            break
        y = (y-1) & x


@cache
def upward(bits):
    return mask(lambda i: any(value(bits, j) for j in subwords(i)))


@cache
def prune(test, budget, depth):
    if not depth:
        return test
    prev = prune(test, budget, depth-1)
    return test & mask(lambda z: sum(value(prev, z & ~(1 << i))
                                     for i in range(M)) >= M - budget)


@cache
def positive_layer(sep, i):
    # DNF of the middle separator, replacing each negative literal by the
    # i-threshold on the other bits. Extra ones above the layer allowed.
    def atom(z, x):
        return all(z & (1 << j) if x & (1 << j) else
                   (z & ~(1 << j)).bit_count() >= i for j in range(M))

    return mask(lambda z: z.bit_count() >= i and
                any(value(sep, x) and atom(z, x) for x in WORDS))


@cache
def union(sep, k, w):
    j = mask(lambda z: z.bit_count() > k+w)
    for i in range(k+1, k+w+1):
        j |= prune(positive_layer(sep, i), i, k+w-i)
    return j


def run():
    counts = Counter()
    positive = [s for s in range(TABLE+1) if upward(s) == s]
    assert len(positive) == 20
    for k in range(M):
        for w in range(M-k):
            low = mask(lambda x: x.bit_count() <= k)
            high = mask(lambda x: x.bit_count() > k+w)
            middle = TABLE ^ (low | high)
            for left, right in product(positive, repeat=2):
                ones = (left & low) | (right & high)
                rstar = dual(prune(dual(right), M-k-w-1, w))
                for yes in subwords(middle):
                    for no in subwords(middle ^ yes):
                        pos = ones | yes
                        neg = ((low | high) ^ ones) | no
                        forced = upward(pos)
                        if forced & neg:
                            continue
                        barred = TABLE ^ dual(upward(TABLE ^ dual(neg)))
                        counts['partial tables with exteriors'] += 1
                        for free in subwords(middle & ~(forced | barred)):
                            sep = (forced & middle) | free
                            counts['separators'] += 1
                            counts['middle falls'] += bool(upward(sep) & middle & ~sep)
                            j = union(sep, k, w)
                            a = j & rstar
                            b = a | left
                            out = a | (b & low)
                            assert upward(a) == a and upward(b) == b
                            assert upward(out) == out
                            assert out & pos == pos and not out & neg
                            if left == 0 and right == TABLE:
                                assert out == j
                            if w:
                                # Replacing the pruned dual by H directly can
                                # reject a middle one below its exterior.
                                raw = (j & right) | (left & low)
                                counts['lost ones without right pruning'] += bool(pos & ~raw)
    print(dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    run()
