"""Small structural checks for duality.md and scores.md."""
from itertools import combinations, product
from math import ceil, exp, log2

from replay import dim, parity, pick, sums, total


def vector(bits):
    return sum(b << i for i, b in enumerate(bits))


def orthogonal_lists():
    # All row-reduced systems [I|C] at rank four, d = 2, and all
    # disjoint roles of the two designated columns and the target.
    matrices = roles = pairs = hits = 0
    unit = [1, 2, 4, 8]
    odd = [i for i in range(16) if parity(i)]
    for c in product(odd, repeat=4):
        if any(parity(a & b) for a, b in combinations(c, 2)):
            continue
        matrices += 1
        cols = unit + list(c)
        for f in combinations(range(8), 2):
            for u in range(8):
                fixed = [cols[i] for i in f]
                t = cols[u]
                if dim(fixed + [t]) != 3:
                    continue
                roles += 1
                a = [cols[i] for i in range(8) if i not in (*f, u)]
                witnesses = []
                for x in range(32):
                    if x.bit_count() != 2:
                        continue
                    pairs += 1
                    left, right = pick(a, x), pick(a, 31 ^ x)
                    pos = dim(left + fixed) == 4 and t in sums(left)
                    neg = dim(right) == 3 and t not in sums(right) and all(
                        v in sums(right) for v in fixed)
                    assert pos == neg
                    if pos:
                        hits += 1
                        w, = [z for z in range(32) if z & x == z
                              and total(pick(a, z)) == t]
                        witnesses.append(w)
                assert all(parity(x & y) for x in witnesses for y in witnesses)
    print("orthogonal rank four: matrices, roles, pairs, true", matrices,
          roles, pairs, hits)


def augment(cols, r, basis):
    # Tiny quotient enumeration. The first block representative u is
    # supported outside a basis, the second equals u plus a relation.
    width = 2 * r
    s = width + 1
    assert len(cols) == width and dim(pick(cols, basis)) == r == basis.bit_count()
    words = range(1 << width)
    relations = [w for w in words if not total(pick(cols, w))]
    reps = [(z << (2*width)) | ((u ^ w) << width) | u
            for u in words if not u & basis for w in relations for z in (0, 1)]
    assert len(reps) == 1 << s
    bottom = []
    while len(bottom) < s:
        # Avoid a unit whose orthogonal complement is alternating.
        odd = [z for z in reps if parity(z)]
        chosen = next(z for z in odd if len(reps) == 2 or
                      any(not parity(z & y) for y in odd))
        reps = [z for z in reps if not parity(z & chosen)]
        bottom.append(chosen)
        assert len(reps) == 1 << (s - len(bottom))
    new = [a | (vector((z >> j) & 1 for z in bottom) << r)
           for j, a in enumerate(cols + cols + [0])]
    new.extend(1 << (r+i) for i in range(s))
    rows = [vector((a >> i) & 1 for a in new) for i in range(r+s)]
    assert all(not parity(x & y) for x in rows for y in rows)
    assert len(new) == 2 * (r+s)
    return new


def one_law(m, g, matrix):
    h = 2*m
    d = g+1
    q = 4*m + g
    r = h+d
    t = (1 << m)-1
    theta = 1 << h
    extra = [1 << (h+1+i) for i in range(g)]
    pairs = []
    for i, row in enumerate(matrix):
        pairs.extend([1 << i, (1 << i) | (row << m)])
    for j in range(m):
        pairs.extend([1 << (m+j), (1 << (m+j)) | theta])
    cols = pairs + extra + [t | theta] + extra + [t]
    basis = sum(1 << (2*i) for i in range(h)) | (((1 << d)-1) << q)
    assert dim(pick(cols, basis)) == r
    larger = augment(cols, r, basis)
    tpos = 2*r-1
    high = ((1 << (2*r+1))-1) << (4*r+1)
    variables = ((1 << q)-1) | (((1 << (4*r+2))-1) << (2*r))
    witnesses = []
    n = 1 << m
    for a, b in product(range(n), repeat=2):
        y = total(pick(matrix, a))
        z = parity(y & b)
        bits = a | (b << m)
        x = sum(1 << (2*i+((bits >> i) & 1)) for i in range(h))
        if z:
            x |= ((1 << g)-1) << (4*m)
        assert dim(pick(cols, x)) == h + g*z
        assert (t in sums(pick(cols, x))) == (not z)
        if z:
            assert all(u in sums(pick(cols, x)) for u in cols[q:-1])
            # A row functional vanishes on the independent hyperplane.
            beta, = [p for p in range(1 << r) if parity(p & t)
                     and all(not parity(p & u) for u in pick(cols, x))]
            w = vector(parity(p & beta) for p in larger) ^ (1 << tpos)
            positive = variables ^ (x | high)
        else:
            assert dim(pick(cols, x) + cols[q:-1]) == r
            # Copy the original target expression and correct by pivots.
            w, = [u for u in range(1 << q) if u & x == u
                  and total(pick(cols, u)) == t]
            residual = total(pick(larger, w)) ^ larger[tpos]
            assert residual % (1 << r) == 0
            w |= (residual >> r) << (4*r+1)
            positive = x | high
        assert positive.bit_count() == 3*h + 2*d + 1
        assert w & positive == w
        assert total(pick(larger, w)) == larger[tpos]
        witnesses.append(w)
    assert all(parity(u & v) for u in witnesses for v in witnesses)
    return len(witnesses)


def sorting():
    # Both signs are monotone comparator outputs, with two gates per pair.
    def merge(seq, descending):
        n = len(seq)
        if n == 1:
            return seq, 0
        first, second = [], []
        for x, y in zip(seq[:n//2], seq[n//2:]):
            first.append(x | y if descending else x & y)
            second.append(x & y if descending else x | y)
        a, c = merge(first, descending)
        b, e = merge(second, descending)
        return a+b, c+e+n

    def order(seq, descending):
        n = len(seq)
        if n == 1:
            return seq, 0
        a, c = order(seq[:n//2], True)
        b, e = order(seq[n//2:], False)
        word, gates = merge(a+b, descending)
        return word, gates+c+e

    count = 0
    for j in range(5):
        n = 1 << j
        for word in product((0, 1), repeat=n):
            output, gates = order(word, True)
            assert list(output) == sorted(word, reverse=True)
            assert gates == n*j*(j+1)//2
            count += 1
    assert (3/4)**32 + 32*4*exp(-20) < 1/1024
    assert 9/32-1/1024-1/128 > 17/64 > 1/4+1/1024+1/128
    print("sorting tables including gate counts", count)


def rectangles():
    # The real-comparison bound uses disjoint rectangles on both
    # projections. Check all prefixes of an eight-element order.
    n = 8
    levels = [[] for _ in range(n.bit_length())]
    for length in range(n + 1):
        start = 0
        for j in reversed(range(len(levels))):
            if (length >> j) & 1:
                assert start % (1 << j) == 0
                levels[j].append((start, length))
                start += 1 << j
        assert start == length
    for j, level in enumerate(levels):
        assert len({p for _, p in level}) == len(level)
        for a, _ in level:
            assert all(a == b or abs(a-b) >= 1 << j for b, _ in level)
    # All rectangles of a full-rank 3-by-3 crossing term, with
    # additional signs depending on each side separately.
    all_sets = [pick(list(range(n)), x) for x in range(1 << n)]
    sign = [[(-1)**(parity(i & j) ^ (i == 3) ^ (j == 5))
             for j in range(n)] for i in range(n)]
    for rows in all_sets:
        totals = [sum(sign[i][j] for i in rows) for j in range(n)]
        for cols in all_sets:
            value = sum(totals[j] for j in cols)
            assert value**2 <= n * len(rows) * len(cols)
    print("rectangle bounds", len(all_sets)**2)


def prices():
    from prefixes import budget
    for lg in (32, 64, 128, 256):
        n = 1 << lg
        g = ceil(log2(lg))
        d = g+1
        m = 2*16*(d+8)*n**2 + 1
        j = (m-1).bit_length()
        w = m*n**3 + (1 << j)*j*(j+1)//2
        size = budget(n, g, 32*(1 << d)*(w+1))
        print("weak test: log P, ceiling log price, log cap",
              lg, (size-1).bit_length(), 8*lg)
        if lg >= 128:
            assert size <= n**8


if __name__ == "__main__":
    orthogonal_lists()
    for m, g, rows in [(1, 1, [1]), (2, 1, [1, 3]), (2, 2, [3, 2])]:
        print("orthogonal lifts: m, g, paired words", m, g, one_law(m, g, rows))
    sorting()
    rectangles()
    prices()
