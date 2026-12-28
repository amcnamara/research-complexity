"""Small exhaustive consistency checks for the two size interfaces."""

from itertools import product


def polynomial_check(d, modulus, n, points):
    """Compare complete binary images in two polynomial bases."""
    q = 1 << d
    assert q // 2 < len(points) <= q and len(set(points)) == len(points)

    def mul(x, y):
        # Polynomial basis with the given irreducible modulus.
        z = 0
        for _ in range(d):
            if y & 1:
                z ^= x
            y >>= 1
            x <<= 1
            if x & q:
                x ^= modulus
        return z

    field = range(q)
    table = [[mul(x,y) for y in field] for x in field]
    assert all(set(table[x]) == set(field) for x in range(1, q))
    subspace = []
    for j in range(d):
        values = []
        for x in field:
            value = 1
            for a in range(1 << j):
                value = table[value][x ^ a]
            values.append(value)
        assert all(values[x ^ y] == values[x] ^ values[y]
                   for x, y in product(field, repeat=2))
        subspace.append(values)

    def horner(coefficients, x):
        out = 0
        for a in reversed(coefficients):
            out = table[x][out] ^ a
        return out

    def split(coefficients, base):
        if len(coefficients) == 1:
            return coefficients, 0
        half = len(coefficients)//2
        j = half.bit_length()-1
        outputs = []
        updates = 0
        for child in [base, base ^ half]:
            c = subspace[j][child]
            assert all(subspace[j][x] == c for x in range(child, child + half))
            terms = [u ^ table[c][v] for u, v in
                     zip(coefficients[:half], coefficients[half:])]
            values, more = split(terms, child)
            outputs += values
            updates += half + more
        return outputs, updates

    ordinary, fast = set(), set()
    changes = 0
    for a in product(field, repeat=n):
        ordinary_word = tuple(horner(a, x) for x in points)
        all_values, updates = split(list(a) + [0]*(q-n), 0)
        assert updates == q*d
        fast_word = tuple(all_values[x] for x in points)
        ordinary.add(ordinary_word)
        fast.add(fast_word)
        changes += ordinary_word != fast_word
    assert ordinary == fast and len(fast) == q**n and changes > 0
    print("field, dimension, length, common words, changed labels, updates",
          q, n, len(points), len(fast), changes, q*d)


def comparison():
    # The correct producer prefix ends at the first differing input bit.
    # Later producers and the cut output at a mismatch are arbitrary.
    tests = 0
    lower = 0
    for j in range(6):
        words = list(product([0, 1], repeat=j))
        for upper, actual in product(words, repeat=2):
            end = next((i+1 for i in range(j) if upper[i] != actual[i]), j)
            for suffix in product([0, 1], repeat=j-end):
                cut = actual[:end] + suffix
                for out in [0, 1]:
                    guard = out
                    for a, b in reversed(list(zip(upper, cut))):
                        guard = (guard & b) if a else (guard | b)
                    assert guard == (actual > upper or (actual == upper and out))
                    tests += 1
                    if actual <= upper:
                        simple = out and all(b for a,b in zip(upper, cut) if a)
                        assert simple == guard
                        lower += 1
    print("sweep comparisons, weakly lower comparisons", tests, lower)


if __name__ == "__main__":
    polynomial_check(3, 0b1011, 3, [6, 3, 1, 0, 5])
    polynomial_check(3, 0b1011, 4, list(range(8)))
    polynomial_check(4, 0b10011, 3, [13, 2, 1, 4, 6, 12, 15, 7, 9, 0, 8])
    comparison()
