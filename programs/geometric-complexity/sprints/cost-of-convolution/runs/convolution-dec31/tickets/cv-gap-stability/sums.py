"""Adverse and combinatorial checks of the displayed certificates."""

from itertools import product
from math import isqrt


def sparse():
    count = 0
    for size in range(1, 4):
        words = tuple(product((0, 1), repeat=size))
        # The first bit is the distinguishing bit. The other positions
        # are exactly the remaining singleton or pair coordinate bits.
        for i, j in product(words, repeat=2):
            if i[0] == j[0]:
                continue
            for has_pivot in (0, 1):
                if not 1 <= size-1+has_pivot <= 2:
                    continue

                def price(x, shift):
                    l = int(x[0] == i[0])
                    di = sum(a != b for a, b in zip(x[1:], i[1:], strict=True))
                    dj = sum(a != b for a, b in zip(x[1:], j[1:], strict=True))
                    return 3*l-l*di+(1-l)*dj+shift*int(all(x[1-has_pivot:]))

                for s, z in product((-1, 0, 1), words):
                    assert price(j, s) <= price(z, s) <= price(i, s)
                    count += 1
    return count


def freezing():
    # For a fixed set of common values, every monomial is removed,
    # retained or turned into one singleton, including the constant cases.
    count = 0
    for r in (1, 2):
        for frozen in product((0, 1, None), repeat=r):
            rest = [j for j in range(r) if frozen[j] is None]
            for z in product((0, 1), repeat=r):
                vals = tuple(x if c is None else c for x, c in zip(z, frozen, strict=True))
                assert all(vals) == (0 not in frozen and all(z[j] for j in rest))
                if len(rest) < r:
                    assert len(rest) <= 1
                count += 1
    for n in range(2, 1001):
        D = n*(n+1)//2
        h = isqrt(n-1)+1
        # Integer forms of the color and balanced height bounds.
        assert (1+3*(n+(D-1)//h))**2 <= 100*n**3
        assert ((D-1).bit_length())**4 <= 8**4*n
    assert 60*2**24 + 870 < 2**30
    return count


def adverse():
    count = 0
    for d in range(2, 18):
        for M in (1, 2, 10, 10**6):
            # The transverse stretch has axial eigenvalue 1. Compare
            # squared lengths in the inverse transpose and in the primal.
            # Denominators are cleared in both identities.
            assert M*M + d-1 <= d*M*M
            assert (d-1)**2*M*M + d-1 <= d*(d-1)*M*M
            assert 2*(1+(d-1)*M*M) >= d*M*M
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    print("sparse signed scores", sparse())
    print("freezing identities", freezing())
    print("cut stretch checks", adverse())
