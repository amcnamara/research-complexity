"""Finite controls for the sparse promise, the list change and all score gates."""
from itertools import combinations
from math import comb


def sub(x, r):
    for positions in combinations([1 << i for i in range(x.bit_length()) if x >> i & 1], r):
        yield sum(positions)


def main():
    m, k, p, cap, D = 16, 6, 6, 3, 1
    U, T = (1 << m) - 1, (1 << k) - 1
    t, B, half = p + cap, cap + D, cap // 2

    def deficit(x):
        return (T & ~x).bit_count()

    def seed(x):
        return not deficit(x)

    # Unpromised answers all accept. Compute the exact extension by positive closure.
    A = [x.bit_count() == p and (seed(x) or deficit(x) > B) for x in range(U + 1)]
    for j in range(m):
        for x in range(U + 1):
            if x >> j & 1:
                A[x] |= A[x ^ (1 << j)]
    for g in (1, 2, 3):
        y = next(x for x in sub(U, p + g) if deficit(x) == B)
        e = (y & T) & -(y & T)
        z = (y ^ e) | ((U ^ (y | T)) & -(U ^ (y | T)))
        assert deficit(z) == B + 1
        alternatives = [x for x in sub(y & ~e, p) if deficit(x) > B]
        assert len(alternatives) == comb(p + g - 1, g - 1)
        print("gap, independent alternatives", g, len(alternatives))
    # Every mask of size cap is legal. For every feasible pair a mask can
    # also be chosen disjoint from T. Check both properties on the whole slice.
    count = 0
    for x in sub(U, t):
        if seed(x):
            w = next(sub(x & ~T, cap))
            assert not w & T and A[x ^ w]
            count += 1
    print("served winners", count)
    for g in (0, 1, 2):
        bad, repaired, edges, tests = 0, 0, 0, 0
        for x in sub(U, t + g):
            if deficit(x) != 1:
                continue
            edges += 1
            for w in sub(x, cap):
                tests += 1
                residual = x ^ w
                assert deficit(residual) == 1 + (w & T).bit_count()
                if A[residual]:
                    bad += 1
                    repaired += (w & T).bit_count() <= half
        print("gap, boundary edges, tests, wrong terms, after trim", g, edges, tests, bad, repaired)
        assert bad == edges * sum(comb(k - 1, loss) * comb(t + g - k + 1, cap - loss)
                                  for loss in range(cap + 1) if 1 + loss + g > B)
        assert not repaired

    # Score from arbitrary internal boundary decisions, off-boundary errors allowed.
    width, z = 4, 3
    score = []
    for x in range(U + 1):
        block, local = divmod(x.bit_count(), width)
        # A full monotone boundary test within this block. Allow premature
        # acceptance of false words at the top and delayed acceptance at its foot.
        b = local == width - 1 or (local > 0 and seed(x))
        score.append(2 * block + b)
    for x, s in enumerate(score):
        for j in range(m):
            y = x | (1 << j)
            assert s - seed(x) <= score[y] - seed(y)
    total = 0
    for x, s in enumerate(score):
        j = x.bit_count() // z
        base = s - seed(x)
        for i in range(2 * (m // width + 1) + m // z + 2):
            odd = even = False
            for l in range(m // z + 1):
                odd |= (j >= l and s + l >= i + 1)
                clip = j > l or (j == l and base + l >= i)
                even |= s + l >= i and clip
            assert odd == (2 * (base + j) + seed(x) >= 2 * i + 1)
            assert even == (2 * (base + j) + seed(x) >= 2 * i)
            total += 2
    print("odd and even comparisons", total)


if __name__ == "__main__":
    main()
