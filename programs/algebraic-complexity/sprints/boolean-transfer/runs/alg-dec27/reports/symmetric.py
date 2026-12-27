"""Finite checks of symmetric.md. Python 3, no search over circuits."""
from math import comb
from random import Random


def elementary(bits, q):
    """Evaluate the displayed circuit and count physical binary ANDs."""
    n = len(bits)
    gates = 0

    def mul(a, b):
        nonlocal gates
        gates += 1
        return a & b

    def compress(word):
        pool, high = list(word), []
        while len(pool) >= 3:
            a, b, c = pool.pop(), pool.pop(), pool.pop()
            high.append(a ^ mul(a ^ b, a ^ c))
            pool.append(a ^ b ^ c)
        if len(pool) == 2:
            a, b = pool
            return a ^ b, high + [mul(a, b)]
        return pool[0], high

    def low(word):
        # The input length here is odd and at least three.
        _, high = compress(word)
        out = high.pop()
        for bit in high:
            out = mul(out, bit)
        return out

    def evaluate(word, gap):
        m = len(word)
        if gap == 1:
            if m % 2:
                return low(word)
            p = 0
            for bit in word:
                p ^= bit
            return p if m == 2 else mul(p, low(word[:-1]))
        p, high = compress(word)
        result = evaluate(high, gap // 2)
        return mul(p, result) if m % 2 else result

    answer = evaluate(bits, q)
    assert gates == n - 2
    return answer


def truth_check(limit=16):
    count = 0
    for n in range(2, limit + 1):
        for q in (1, 2, 4, 8):
            if n < 2 * q:
                continue
            for x in range(1 << n):
                bits = [(x >> i) & 1 for i in range(n)]
                assert elementary(bits, q) == comb(x.bit_count(), n - q) % 2
                count += 1
    return count


def transform(table, n):
    # Evaluation from coefficients, or its inverse.
    for i in range(n):
        step = 1 << i
        for a in range(0, 1 << n, step * 2):
            for j in range(a, a + step):
                table[j + step] ^= table[j]


def coefficient(blocks, extra, rng, mode):
    n = extra + sum(m for m, q in blocks)
    top = extra + sum(m - q for m, q in blocks)
    fixed = (1 << extra) - 1
    deleted, target, masklist = fixed, (1 << n) - 1, []
    pos = extra
    for m, q in blocks:
        ids = list(range(pos, pos + m))
        rng.shuffle(ids)
        target ^= 1 << ids[0]
        deleted |= sum(1 << i for i in ids[:m - 2 * q + 1])
        masklist.append((((1 << m) - 1) << pos, m - q))
        pos += m
    assert 2 * top - deleted.bit_count() == target.bit_count()
    coeff = []
    for s in range(1 << n):
        if s.bit_count() < top:
            coeff.append((0, 1, rng.randrange(2))[mode])
        else:
            coeff.append(int(s & fixed == fixed and all(
                (s & mask).bit_count() == size for mask, size in masklist)))
    transform(coeff, n)
    diff = coeff.copy()
    for i in range(n):
        if deleted >> i & 1:
            diff = [a ^ diff[x ^ (1 << i)] for x, a in enumerate(diff)]
    # Sum over the subcube indexed by target to isolate its coefficient.
    value = sum(coeff[x] & diff[x] for x in range(1 << n) if x & ~target == 0)
    expected = all(comb(2 * q - 1, q - 1) % 2 for _, q in blocks)
    assert value % 2 == expected
    return int(expected)


def checks():
    rng = Random(2712)
    cases = [(((m, q),), 0) for m in range(2, 13) for q in range(1, m // 2 + 1)]
    cases.extend([(((4, 2), (5, 2)), 1), (((3, 1), (6, 3)), 2),
                  (((8, 4), (2, 1)), 1), (((3, 1), (4, 2), (4, 2)), 0)])
    tests = [coefficient(blocks, extra, rng, mode)
             for blocks, extra in cases for mode in (0, 1, 2, 2, 2)]
    for q in range(1, 257):
        assert comb(2 * q - 1, q - 1) % 2 == (q & (q - 1) == 0)
    print("surviving coefficients, cancellations", sum(tests), len(tests) - sum(tests))
    print("truth values and gate counts", truth_check())


if __name__ == "__main__":
    checks()
