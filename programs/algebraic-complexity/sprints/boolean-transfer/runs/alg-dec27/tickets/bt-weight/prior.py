"""Reproduce the scalar Walsh comparison and the two-name restriction."""
from math import comb
from random import Random

from check import mobius
from counts import digits, valuation


def walsh_symmetric(n, mask):
    # The coefficient depends only on the support size of the linear
    # character. Apply successive differences in its named coordinates.
    rows = [(-1)**((j & mask).bit_count()) for j in range(n+1)]
    vals = []
    for marked in range(n+1):
        vals.append(sum(comb(n-marked, j)*v for j, v in enumerate(rows)))
        rows = [x-y for x, y in zip(rows, rows[1:])]
    return vals


def walsh_examples():
    for n, k, v in ((10, 4, 4), (16, 4, 4), (20, 8, 5), (36, 16, 5)):
        pure = walsh_symmetric(n, k)
        a = n % k
        mixed = walsh_symmetric(n, k | a)
        low = min(valuation(abs(x)) for x in pure if x)
        high = min(valuation(abs(x)) for x in mixed if x)
        assert (low, high) == (v, n//k+a.bit_count())
        if (n, k) == (10, 4):
            assert all(sum(1 for x in range(1 << n) if
                           bool(x.bit_count() & k) ^ bool((x & ((1 << b)-1)).bit_count() & 1))
                       == ((1 << n)-pure[b])//2 for b in range(n+1))
        if (n, k) == (16, 4):
            assert (2**n - pure[0])//2 == 28152
        print("n, k, scalar and mixed minimum Walsh valuations", n, k, low, high)


def xor_test(rng):
    tests = 0
    for k in (2, 4, 8):
        for n in range(k, 15):
            q, a = divmod(n, k)
            ds = digits(a)
            required = [k] + ds
            for altered in (False, True):
                outputs = []
                for d in required:
                    anf = [int(x.bit_count() == d) if not altered or x.bit_count() >= d
                           else rng.getrandbits(1) for x in range(1 << n)]
                    mobius(anf, n)
                    outputs.append(anf)
                for mask in (0, (1 << n)-1, rng.getrandbits(n)):
                    h = [sum(z << i for i, z in enumerate(bits))
                         for bits in zip(*outputs)]
                    g = [y ^ ((x & mask).bit_count() & 1) for x, y in enumerate(h)]
                    total = h.count((1 << len(required))-1) + h.count((1 << len(required))-2)
                    joint = g.count((1 << len(required))-1)
                    assert valuation(joint) == q-1 and total % (1 << (q+1)) == 0
                    walsh = [sum((-1)**((y & (2*t+1)).bit_count()) for y in g)
                             for t in range(1 << len(ds))]
                    assert sum((-1)**t.bit_count()*v for t, v in enumerate(walsh)) == (
                        total-2*joint) << len(ds)
                    vals = [valuation(abs(v)) for v in walsh if v]
                    assert min(vals) <= q+len(ds)
                    if not altered:
                        assert min(vals) == q+len(ds)
                        assert vals.count(min(vals)) % 2 == 1
                    tests += 1
    print("fixed characters and XOR masks", tests)


def two_names(rng):
    tests = 0
    for n, k in ((6, 2), (10, 4), (11, 4), (10, 6), (10, 8)):
        m = n-2
        anf = [int(x.bit_count() == k) if x.bit_count() >= k else rng.getrandbits(1)
               for x in range(1 << n)]
        mobius(anf, n)
        # Eliminate the last variable with any affine form on the
        # remaining n-1 names. Then set the penultimate one to parity.
        even_words = [x | ((x.bit_count() & 1) << m) for x in range(1 << m)]
        for L in range(1 << (m+1)):
            for c in (0, 1):
                out = [anf[x | ((((x & L).bit_count() & 1) ^ c) << (m+1))]
                       for x in even_words]
                mobius(out, m)
                assert all(z == int(i.bit_count() == k) for i, z in enumerate(out)
                           if i.bit_count() >= k)
                tests += 1
    print("two-name restrictions with both offsets", tests)


if __name__ == "__main__":
    random = Random(122709)
    walsh_examples()
    xor_test(random)
    two_names(random)
