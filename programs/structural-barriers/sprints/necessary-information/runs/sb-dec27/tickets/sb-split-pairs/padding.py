"""Check finite informative padding within the two exact alphabets."""
from math import comb, isqrt, prod


def test(n):
    h, q = n//8, 3*n//4
    cap = 1 << ((n**h).bit_length()-1)
    direct = prod(n-1-2*i for i in range(h))
    late = prod(n-1-2*i for i in range(h, 2*h))
    extra = q//1024
    choices = comb(q, extra)
    assert extra > 0 and choices**100 <= 2**n
    assert direct*choices <= cap and late <= cap
    # Prefix no longer than floor((1-sqrt(2/3))*q).
    a = q - isqrt((2*q*q)//3) - 1
    assert 3*(q-a-1)**2 < 2*q*q <= 3*(q-a)**2
    assert 2*h - a >= extra
    # All second-half endpoints except the first h can be in the prefix's
    # complement, or the record can just pair consecutive residual vertices.
    for partners in (range(h, 2*h), range(q-h, q)):
        chosen = set(range(h)).union(partners)
        assert len(chosen) == 2*h
        outside = sorted(chosen.difference(range(a)))[:extra]
        assert len(outside) == extra
        # Test that coverage succeeds on precisely the same paths.
        for r in (h, a):
            prefix = set(range(r))
            assert (prefix.union(outside) <= chosen) == (prefix <= chosen)
            assert len(prefix.union(outside)) == r + extra
    print(n, "additional vertices", extra, "subset bits", (choices-1).bit_length(),
          "whole spare bits", (cap//direct).bit_length()-1)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    for size in (2048, 4096, 8192, 16384):
        test(size)
