"""Finite checks independent of the binary execution test. Python standard library."""
from itertools import combinations, product
from math import comb, lcm, prod


def arithmetic(n, catalogue):
    size = len(catalogue)
    k = n*n*size*size
    bound = 4*(k+1)
    b = 1+bound.bit_length()
    rows = [sorted({x >> shift for x in catalogue}) for shift in range(n)]
    d = prod(y-x for row in rows for x, y in combinations(row, 2))
    assert 1 <= d <= 1 << k
    m = next(j for j in range(2, bound+1) if d % j)
    assert 2*m < 1 << b
    assert all(len(set(x % m for x in row)) == len(row) for row in rows)
    return b


def mask(n, catalogue, b):
    # d is the least integer with 2^d >= 2*size.
    size = len(catalogue)
    d = (2*size-1).bit_length()
    assert d <= min(n, b)
    r = min(b, 1 << d).bit_length()-1
    q = 1 << r
    live = {x >> (n-d) for x in catalogue}
    groups = [tuple((i << r)+j in live for j in range(q)) for i in range(1 << (d-r))]
    parent = min(range(len(groups)), key=lambda i: sum(groups[i]))
    rejects = {x for x in range(1 << n)
               if x >> (n-d+r) == parent and not groups[parent][(x >> (n-d)) % q]}
    assert rejects.isdisjoint(catalogue)
    assert len(rejects) >= (q//2)*(1 << (n-d))
    return len(rejects)


def examples():
    count = 0
    for n in range(1, 5):
        for size in range(1, (1 << (n-1))+1):
            for catalogue in combinations(range(1 << n), size):
                b = arithmetic(n, catalogue)
                mask(n, catalogue, b)
                count += 1
    for n in (8, 12, 16):
        for size in (20, 51, 100):
            for stride in (1, 7, 23):
                catalogue = tuple((i*stride) % (1 << n) for i in range(size))
                mask(n, catalogue, arithmetic(n, catalogue))
                count += 1
    print("modulus and mask tests", count)


def lcm_test():
    common = 1
    for j in range(1, 257):
        common = lcm(j, common)
        assert all(common % comb(j, i) == 0 for i in range(j+1))
        if j >= 8 and j % 4 == 0:
            assert common > 1 << (j//4-1)
    print("LCM rows", 256)


def delay(digits):
    """Logical low-to-high decrement and return. Both legs cost k."""
    a = list(digits)
    k = len(a)
    cost = 2*k  # initial zero test
    while any(a):
        debt = 1
        for i in range(k):
            v = a[i]-debt
            a[i], debt = v & 1, int(v < 0)
        assert debt == 0
        cost += 2*k
    return cost


def timing():
    chunks = 0
    for k in range(1, 10):
        offsets, durations = set(), set()
        for bits in product(range(2), repeat=k):
            before = delay(bits)
            offsets.add(before)
            durations.add(before+delay(1-v for v in bits))
            chunks += 1
        assert len(offsets) == 1 << k
        assert durations == {2*k*((1 << k)+1)}
    print("complementary chunk timings", chunks)


def groups():
    """A small adversarial test of the simultaneous projection argument."""
    n = 8
    allbits = (1 << n)-1
    masks = [i for i in range(1 << n) if n//4 <= i.bit_count() <= 3*n//4]
    tested = 0
    for a, b in combinations(masks, 2):
        # Each nonzero XOR below differs on both sides of both projections.
        good = [x for x in range(1, allbits+1)
                if x & a and x & (allbits ^ a) and x & b and x & (allbits ^ b)]
        assert len(good) >= (1 << n)-sum((1 << m.bit_count())+
                                        (1 << (n-m.bit_count()))-1 for m in (a, b))
        tested += 1
    print("pairs of balanced projections", tested)


if __name__ == "__main__":
    lcm_test()
    examples()
    timing()
    groups()
