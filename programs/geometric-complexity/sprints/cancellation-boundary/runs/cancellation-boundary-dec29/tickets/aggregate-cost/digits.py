"""A finite group identity and bit transfer for the order-count upper example."""
from itertools import permutations, product
from caps import ID, M, inverse


def walk(*path):
    v = ID
    for w in path:
        v = tuple(w[i] for i in v)
    return v


def conj(s, v):
    return walk(s, v, inverse(s))


def gate(a, x, y):
    b = conj(a, y)
    d = walk(x, b, x, b)
    e = conj(a, d)
    return walk(e, M, e, M, e)


def closed_caps():
    perms = list(permutations(ID))
    valid = [(a, b) for a, b in product(perms, repeat=2)
             if walk(a, a, a) == walk(b, b, b, b, b) and walk(inverse(a), b, b) == M]
    assert len(valid) == 9
    active = []
    for a, b in valid:
        lon = walk(a, a, a, *([M]*15))
        assert lon == (ID if a == M else M)
        assert (a == M) == (b == M)
        for x, y in product((ID, M), repeat=2):
            assert gate(a, x, y) == (M if a != M and x == M and y == M else ID)
        if lon == M:
            active.append(a)
    return active


def read(a, pairs):
    # Zero and one as ID and M. XOR is concatenation. Compress three
    # equal-weight bits to parity and a carry, then pairwise ripple at the end.
    cols = [[gate(a, x, y) for x, y in pairs]]
    while max(map(len, cols)) > 2:
        next_cols = [[] for _ in range(len(cols)+1)]
        for j, xs in enumerate(cols):
            for k in range(0, len(xs)-2, 3):
                x, y, z = xs[k:k+3]
                next_cols[j].append(walk(x, y, z))
                next_cols[j+1].append(walk(gate(a, x, y), gate(a, walk(x, y), z)))
            next_cols[j] += xs[len(xs)//3*3:]
        cols = next_cols
    carry = ID
    bits = []
    for xs in cols:
        x, y = (xs+[ID, ID])[:2]
        bits.append(walk(x, y, carry))
        carry = walk(gate(a, x, y), gate(a, walk(x, y), carry))
    return bits + [carry]


def check():
    active = closed_caps()
    cases = 0
    for width in (1, 2, 3, 4):
        for pairs in product(tuple(product((ID, M), repeat=2)), repeat=width):
            answers = [read(a, pairs) for a in [M, *active[:3], M]]
            combined = [walk(*answers_at_bit) for answers_at_bit in zip(*answers, strict=True)]
            assert sum((v == M) << i for i, v in enumerate(combined)) == pairs.count((M, M))
            cases += 1
    for width in (8, 16, 64, 128):
        for k in range(width+1):
            pairs = [(M, M)]*k + [(M, ID)]*(width-k)
            bits = read(active[0], pairs)
            assert sum((v == M) << i for i, v in enumerate(bits)) == k
            cases += 1
    print("9 peripheral solutions, 36 conjunction tests, supplied sum cases", cases)


if __name__ == "__main__":
    assert __debug__
    check()
