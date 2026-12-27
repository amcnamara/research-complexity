"""Finite port checks. Addresses and table bits use low positions first."""
from collections import Counter
from itertools import product


def paired():
    # One shared address x and independent pairs u,v on the two edited scopes.
    rows = [(1 << (8*x + u)) | (1 << (8*x + 4 + v))
            for x,u,v in product(range(2),range(4),range(4))]
    hit = Counter()
    for mask in range(1 << 16):
        misses = [r for r in rows if not r & mask]
        predicted = all(any((mask >> (8*x+j)) & 15 == 15 for j in (0,4))
                        for x in range(2))
        assert (not misses) == predicted
        if not misses:
            hit[mask.bit_count()] += 1
        if mask.bit_count() <= 7:
            assert len(misses) >= 32-4*mask.bit_count()
    assert sum(hit.values()) == 31**2 and min(hit) == 8 and hit[8] == 4
    print("two blocks:",len(rows),"rows,",1 << 16,"masks,",sum(hit.values()),
          "hitting,",hit[8],"smallest of size",min(hit))


def read(a,b):
    return sum(((b >> (2*i+((a >> i) & 1))) & 1) << i for i in range(3))


def repeat(protected,a,b):
    return sum((3*((read(a,b) >> i) & 1) if protected & (1 << i)
                else (b >> (2*i)) & 3) << (2*i) for i in range(3))


def one_block():
    checks = 0
    for b,a,w,protected in product(range(64),range(8),range(8),range(8)):
        new_a = (a & ~protected) | (w & protected)
        new_b = repeat(protected,a,b)
        assert read(new_a,new_b) == read(a,b)
        assert new_b == repeat(protected,a & protected,b)
        checks += 1
    print("clamp and repeat:",checks,"cases")

    checks = 0
    # X(a) picks just a. Block Y stores one exactly at the nonfailing tuples.
    for b,f in product(range(64),range(8)):
        y = sum((read(t,b) != f) << t for t in range(8))
        assert y.bit_count() in (0,4,6,7,8)
        for mask in range(255):  # any proper subset of the eight positions
            w = next(t for t in range(8) if not mask & (1 << t))
            for a in range(8):
                new_b = repeat(7,a,b)
                val = read(w,new_b) != f
                directed = not (val and not mask & (1 << w))
                assert directed == (read(a,b) == f)
                checks += 1
    print("masked labels:",checks,"cases")


if __name__ == "__main__":
    paired()
    one_block()
