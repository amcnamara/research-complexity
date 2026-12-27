"""Binary matrix pencils. Use integers to store vectors and F_2[x] coefficients."""
from itertools import combinations, permutations, product


def rank(rows):
    pivots = {}
    for v in rows:
        while v:
            j = v.bit_length()
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)


def gcd(f, g):
    while g:
        while f.bit_length() >= g.bit_length():
            f ^= g << (f.bit_length() - g.bit_length())
        f, g = g, f
    return f


# Determinants of minors of E + x D, where D occupies only the last two by two.
D_MASK = 0xCC00
MINORS = []
for size in range(4, 0, -1):
    minors = []
    for rows, cols in product(combinations(range(4), size), repeat=2):
        terms = []
        for perm in permutations(cols):
            mask = sum(1 << (4*i+j) for i, j in zip(rows, perm))
            terms.append((mask, 1 << (mask & D_MASK).bit_count()))
        minors.append(terms)
    MINORS.append(minors)


def invertible_dimension(weight):
    # gcd of maximal minors. Remove the power of x at 0.
    for minors in MINORS:
        g = 0
        for terms in minors:
            det = 0
            for mask, power in terms:
                if mask & weight == mask:
                    det ^= power
            g = gcd(g, det)
            if g == 1:
                return 0
        if g:
            return g.bit_length() - (g & -g).bit_length()
    return 0


def check_pencils():
    counts = [0, 0, 0]
    for w in range(1 << 16):
        e = [(w & ~D_MASK) >> i & 15 for i in range(0, 16, 4)]
        d = [(w & D_MASK) >> i & 15 for i in range(0, 16, 4)]
        rd = rank(d)
        k = rank(e+d) - rd
        l = rank([a | b << 4 for a, b in zip(e, d)]) - rd
        # Rank after removing the rows and columns paired by D.
        pure = rank([b | a << 4 for a, b in zip(e, d)] + [b << 4 for b in d]) - 2*rd
        m = invertible_dimension(w)
        assert rank(e) <= k+l <= rank(e)+pure-m
        counts[m] += 1
    assert sum(counts) == 65536 and min(counts) > 0
    print("4 by 4 weights by invertible dimension", counts)


def check_erasure():
    tests = 0
    for n in range(1, 6):
        # Each edge carries one copy of X or Y. Include transposed paths.
        edges = [(i, i, 0) for i in range(n)] + [(i, i+1, 1) for i in range(n-1)]
        rectangular = [(i, i+t, t) for i in range(n-1) for t in range(2)]
        for block in [edges, [(i, j, 1-t) for i, j, t in edges],
                      rectangular, [(j, i, t) for i, j, t in rectangular]]:
            for x, y in product(range(16), repeat=2):
                rows = [0]*(2*n)
                for i, j, t in block:
                    for r in range(2):
                        rows[2*i+r] |= (((x, y)[t] >> (2*r)) & 3) << (2*j)
                erased = sum(t == 0 for _, _, t in block)*rank([x & 3, x >> 2])
                assert rank(rows) >= erased
                tests += 1
    print("singular block erasures", tests)


if __name__ == "__main__":
    check_pencils()
    check_erasure()
