"""Exact checks of partial capture, its direction of implication and its limit."""
from collections import Counter
from itertools import product
from math import comb


def dense():
    # Four orthogonal dense outer products and four signed duplicates.
    # The row and column basis changes each contribute a factor two.
    plus = (1, 1)
    minus = (1, -1)
    signs = (plus, minus)
    store = [tuple(b[i]*c[j]*k for i, j in product(range(2), repeat=2))
             for k in (1, -1) for b in signs for c in signs]
    assert len(store) == 8 and all(all(row) for row in store)
    policy = {}
    for a in product(range(16), repeat=2):
        # Always use the first copy for the diagonal. On the other
        # requests allow the common set to depend on the parity of a.
        duplicate = sum(a) % 2
        sigma = (-1)**duplicate
        coefs = {}
        for i, b in enumerate(signs):
            value = a[0]*b[0] + a[1]*b[1]
            if value:
                for j, c in enumerate(signs):
                    coefs[4*duplicate+2*i+j] = tuple(sigma*value*x for x in c)
        policy[a] = sum(1 << k for k in coefs)
        for out in range(2):
            for i, j in product(range(2), repeat=2):
                got = sum(d[out] * store[k][2*i+j] for k, d in coefs.items())
                assert got == 4*a[i]*int(j == out)

    # Every sample, both positive savings thresholds and all queries.
    # For a fixed j, sum over samples and independently over queries.
    maxima = {}
    for j in (1, 2):
        observed = Counter()
        for X in range(256):
            w = X.bit_count()
            captured = {a for a, S in policy.items() if (S & ~X).bit_count() <= 2-j}
            assert len(captured) <= 16**min(2, w//j)
            maxima[j, w] = max(maxima.get((j, w), 0), len(captured))
            observed[w] += len(captured)
            if X == (1 << j)-1:
                assert captured == {(t, t) for t in range(16)}
                assert (len(captured)-1)*j > w
        for w in range(9):
            expected = sum(hits(8, S.bit_count(), w, 2-j) for S in policy.values())
            assert observed[w] == expected
            b = 4-2+j
            if w >= b:
                assert expected >= 256 * comb(8-b, w-b)
    assert maxima[1, 1] == maxima[2, 2] == 16
    # Four basis labels span every answer. Yet the fixed policy can use
    # the opposite copies. The largest four-label capture consists of
    # all 128 odd requests and the empty list for the zero request.
    assert maxima[2, 4] == 129 and maxima[2, 8] == 256
    assert all(store[k] == tuple(-d for d in store[k+4]) for k in range(4))
    assert sum((S & ~15) == 0 for S in policy.values()) == 128
    print("matrix units", 256*2*4, "sample/query comparisons", 2*256*256,
          "sharp one-dimensional slices", maxima[1, 1], maxima[2, 2])


def hits(L, s, w, missing):
    # Number of w-subsets meeting the list in at least s-missing labels.
    return sum(comb(s, t)*comb(L-s, w-t)
               for t in range(max(s-missing, 0, w-L+s), min(s, w)+1))


def obstruction():
    # For each fixed j, event probabilities are monotone in w. Test
    # the last nontrivial size for each j, keeping all integers exact.
    tested = 0
    nonempty = 0
    for u in (8, 16, 32, 64):
        for j in range(1, u+1):
            w = u*j-1
            s = 5*u
            n = u**3
            count = hits(n, s, w, u-j)
            nonempty += int(count > 0)
            assert u**(4*u)*count < comb(n, w)
            b = 4*u+j
            if b <= w:
                fixed = comb(n-b, w-b)
                assert fixed <= count <= comb(s, b)*fixed
            tested += 1
    print("last sample sizes", tested, "positive hit counts", nonempty)


def floors():
    tested = 0
    for q in (2, 3, 5, 8, 16, 64):
        first = max(48*q*q, (8*q*q)**q)
        for u in (first, first+1, first+q-1, 2*first+7):
            j = u//q
            w = j*j
            assert 0 < j <= u and w//j == j and 12*u <= w <= u**3
            assert u**3 <= 8*q*q*u*(w-6*u)
            assert (8*q*q)**q <= u
            tested += 1
    print("integer threshold and floor tests", tested)


if __name__ == "__main__":
    dense()
    obstruction()
    floors()
