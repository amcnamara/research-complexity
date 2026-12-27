"""Compare a per-bit update with direct polynomial squaring and evaluation."""
from itertools import combinations, product
from random import Random

from check import mul, long_product


# In the field basis the indeterminate has encoding 2.
A = 2


def segment_update(bits, y, d, n, h):
    """One moving line of h accumulators. Cache powers only in this test."""
    powers = [1]
    for _ in range(1, n):
        powers.append(mul(powers[-1], y, d))
    values = [0] * h
    for r, bit in enumerate(bits):
        if not bit:  # Zero terms still cost time on tape.
            continue
        scale, e = bit, r
        for i in range(h):
            assert 0 <= e < n
            values[i] ^= mul(scale, powers[e], d)
            scale = mul(scale, scale, d)
            e *= 2
            if e >= n:
                scale = mul(scale, A, d)
                e -= n
    return (y, *values)


def remainders(bits, d, n, h):
    f = list(bits) + [0] * (n - len(bits))
    for _ in range(h):
        yield f
        # Ordinary product of polynomials, then long division by U^n - A.
        prod = [0] * (2*n - 1)
        nz = [(i, c) for i, c in enumerate(f) if c]
        for i, c in nz:
            for j, e in nz:
                prod[i+j] ^= long_product(c, e, d)
        while len(prod) > n:
            lead = prod.pop()
            prod[len(prod)-n] ^= long_product(A, lead, d)
        f = prod


def horner(f, y, d):
    answer = 0
    for c in reversed(f):
        answer = long_product(answer, y, d) ^ c
    return answer


def compare(bits, d, n, h, points):
    assert len(bits) <= n and h * (n-1) < 1 << d
    direct = list(remainders(bits, d, n, h))
    records = set()
    for y in points:
        expected = (y, *(horner(f, y, d) for f in direct))
        assert expected == segment_update(bits, y, d, n, h)
        records.add(expected)
    return records


def main():
    # Restrict to seven points. This leaves a nontrivial eight-word test.
    menus = [compare(bits, 6, 3, 3, range(7)) for bits in product(range(2), repeat=3)]
    for k in range(1, 9):
        for group in combinations(menus, k):
            assert len(set().union(*group)) >= k
    print("seven points, all 255 nonempty subcollections satisfy Hall")

    count = sum(len(compare(bits, 6, 9, 7, range(64)))
                for bits in product(range(2), repeat=8))
    print("shorter valid field width, matching records", count)

    rng = Random(8557)
    for N, h in ((19, 19), (70, 42)):
        d, n = 2, 1
        while d < 2 * N.bit_length() + 2:
            d *= 3
        while n < N:
            n *= 3
        assert d < h
        points = {0, 1, 2, (1 << d)-1}
        points.update(rng.sample(range(3, (1 << d)-1), 8))
        inputs = [[0]*N, [1]*N, [0]*(N-1)+[1]]
        inputs.extend([rng.randrange(2) for _ in range(N)] for _ in range(3))
        for bits in inputs:
            compare(bits, d, n, h, points)
        print("N,h,d,n", N, h, d, n, "matching records", len(inputs)*len(points))


if __name__ == "__main__":
    main()
