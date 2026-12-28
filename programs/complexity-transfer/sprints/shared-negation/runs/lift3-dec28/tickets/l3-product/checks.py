"""Finite checks of the product and rank arguments. Use Python 3.12+ without -O."""
from itertools import product


def marginals():
    # A socket with internal coordinates bundled into one index, and up to
    # three outgoing coordinates. Test non-singleton odd supports as well.
    odd = [v for v in product(range(2), repeat=3) if sum(v) % 2]
    count = repeated = 0
    for degree in range(4):
        labels = list(product(range(3), repeat=degree + 1))
        for vectors in product(odd, repeat=degree + 1):
            support = [z for z in labels if all(v[i] for i, v in zip(z, vectors))]
            for a, v in enumerate(vectors):
                assert tuple(sum(z[a] == k for z in support) % 2 for k in range(3)) == v
            # Enabled coefficients project into the permitted logical support.
            repeated += len(support) > sum(vectors[0])
            count += 1
    print("odd local extensions", count, "with repeated permission wires", repeated)


def middle():
    count = 0
    for n in range(4, 51):
        for c in range(2*n//3 + 1, n+1):
            for a in range((c+2)//3, c//2+1):
                assert n <= 3*(c-a) <= 2*n
                assert 3*min(a, n-a) >= c
                count += 1
    print("rounded middle cuts", count)


def hulls():
    # Two groups sharing both crossing coordinates. A nonempty list in F2^2
    # spans itself unless it has at least three elements, when it spans all.
    def hull(bits):
        return 15 if bits.bit_count() >= 3 else bits

    def state(pair):
        a, b = map(hull, pair)
        return a & b, sum(x.bit_count().bit_length() - 1 for x in (a, b))

    states = [(x, state(x)) for x in product(range(16), repeat=2)]
    live = [(x, s) for x, s in states if s[0]]
    pairs = dependent = 0
    for x, (zx, rx) in live:
        for y, (zy, ry) in live:
            if any(i & ~j for i, j in zip(x, y)):
                continue
            assert zx & ~zy == 0 and rx <= ry
            ratio = zx.bit_count() << (ry - rx)
            assert ratio >= zy.bit_count()
            dependent += ratio > zy.bit_count()
            pairs += 1
    # A fixed witness test is increasing on arbitrary lists, even empty ones.
    for x, (zx, _) in states:
        for y, (zy, _) in states:
            if all(not (i & ~j) for i, j in zip(x, y)):
                assert zx & ~zy == 0
    print("comparable live pairs", pairs, "strict density bounds", dependent)


def intervals():
    checks = 0
    for d in range(3, 36):
        step = (d+1)//4
        for r in range(d+1, 129):
            for t in range(r-d):
                assert r//4 - t//4 >= step
                checks += 1
        for k in range(2, 11):
            for j in range(k+1):
                width = 1 << (k-j)
                visits = [0] * (1 << j)
                for a in range((1 << k)-1, -1, -step):
                    visits[a//width] += 1
                assert max(visits) == 1 + (width-1)//step
    print("width-four drops", checks)


if __name__ == "__main__":
    assert __debug__
    marginals()
    middle()
    hulls()
    intervals()
