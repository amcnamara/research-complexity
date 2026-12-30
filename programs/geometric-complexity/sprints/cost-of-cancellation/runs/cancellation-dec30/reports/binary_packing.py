"""Finite arithmetic checks for the binary packing note. No random choices."""
from collections import Counter
from itertools import combinations, product


def rank3(d):
    """Real rank by minors, for a three-by-three integer matrix only."""
    a, b, c, x, y, z, u, v, w = d
    if a*(y*w-z*v)-b*(x*w-z*u)+c*(x*v-y*u):
        return 3
    if any(d[3*i+k]*d[3*j+l] != d[3*i+l]*d[3*j+k]
           for (i, j), (k, l) in product(combinations(range(3), 2), repeat=2)):
        return 2
    return int(any(d))


def masks():
    # Two literal copies and three copies of five parity observations.
    # The two orientations of each observation occupy separate positions.
    def encode(a):
        parity = 0
        for i, bit in enumerate(a):
            if bit:
                parity ^= 16+i
        # Four flips can cancel every one of the first five parities.
        # If the difference has full rank, at least two rows have odd weight.
        row_parities = (sum(a[:3]) % 2, sum(a[3:6]) % 2)
        bits = a*2 + tuple((parity >> j) & 1 for j in range(5))*3 + row_parities
        return sum(1 << (2*j+x) for j, x in enumerate(bits))

    entries = [(a, encode(a)) for a in product((0, 1), repeat=9)]
    ranks = Counter()
    for (a, u), (b, v) in product(entries, repeat=2):
        r = rank3(tuple(x-y for x, y in zip(a, b)))
        ranks[r] += 1
        assert (u & ~v).bit_count() == (v & ~u).bit_count() >= 3*r
    print("tuples", len(entries), "ordered pairs by real rank", sorted(ranks.items()))


def coordinates():
    # A 3-dimensional subspace constant on three disjoint blocks.
    # Sample two entries of each block with weight 128 each.
    block = 256
    n = 64*(block-2)  # two different errors can reduce separation by two
    selected = [block*i+j for i in range(3) for j in range(2)]
    data = []
    for tag in product((0, 1), repeat=3):
        z = tuple(x for x in tag for _ in range(block))
        # The binary row disagrees with its approximation in one coordinate.
        a = list(z)
        a[len(data)] ^= 1
        data.append((tuple(a), z))

    def square(x, y, weighted=False):
        if weighted:
            return 128*sum((x[i]-y[i])**2 for i in selected)
        return sum((a-b)**2 for a, b in zip(x, y))

    for (x, z), (y, w) in combinations(data, 2):
        assert square(x, y)*64 >= n
        assert square(z, w) == square(z, w, True)
    # Here the weighted error is too large on average for this first set.
    # Slide the sample to clean positions, keeping the exact norm equality.
    assert sum(square(x, z, True) for x, z in data) > len(data)
    selected[:] = [block*i+j for i in range(3) for j in (10, 11)]
    assert sum(square(x, z, True) for x, z in data) <= sum(square(x, z) for x, z in data)
    for (x, z), (y, w) in combinations(data, 2):
        assert square(z, w) == square(z, w, True)
    keep = [x for x, z in data if square(x, z, True)*65536 <= 16*n]
    assert all(square(x, z)*65536 <= 8*n for x, z in data)
    assert len(keep)*2 >= len(data)
    assert len({tuple(x[i] for i in selected) for x in keep}) == len(keep)
    print("binary rows", len(data), "coordinates", len(selected), "retained", len(keep))


def cube_average():
    # Orthogonal affine projection of a non-affine vector of Boolean masks.
    words = list(product((-1, 1), repeat=5))
    def bits(a):
        x, y, z, u, v = a
        return (int(x*y*z > 0), int(x+u+v > 0), int(y > z), int(u == v))
    width = len(bits(words[0]))
    # Coefficients and differences scaled by cube cardinality.
    coeffs = [[sum(a[i]*bits(a)[j] for a in words) for j in range(width)]
              for i in range(5)]
    energy = sum(v*v for row in coeffs for v in row)
    assert 4*energy <= width*len(words)**2
    count = 0
    for size in range(1, 6):
        for flip in combinations(range(5), size):
            total = 0
            for a in words:
                total += sum((2*sum(a[i]*coeffs[i][j] for i in flip))**2
                             for j in range(width))
                count += 1
            assert total == 4*len(words)*sum(v*v for i in flip for v in coeffs[i])
    print("affine differences", count)


if __name__ == "__main__":
    coordinates()
    cube_average()
    masks()
