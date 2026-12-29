"""Finite identity checks for synthetic bit arrays only. No list procedure."""
from itertools import combinations, product


def columns():
    checked = 0
    for t in range(1, 10):
        for bits in product(range(2), repeat=t):
            odd = [sum(bits[i] for i in range(t) if mask >> i & 1) % 2
                   for mask in range(1 << t) if mask.bit_count() % 2]
            for reply in set(bits):
                assert sum(1 if b == reply else -1 for b in odd) == (
                    0 if len(set(bits)) > 1 else 1 << (t - 1)
                )
                checked += 1
    print("legal columns", checked)


def arrays():
    checked, collisions = 0, 0
    for h in range(1, 4):
        q = 1 << h
        for t in range(1, 5):
            for symbols in product(range(q), repeat=t):
                same = 0
                for a in range(q):
                    same += len({(a & v).bit_count() % 2 for v in symbols}) == 1
                assert same * (1 << (t - 1)) >= q
                collisions += len(set(symbols)) < t
                checked += 1
    print("symbol arrays", checked, "including repeats", collisions)


def blocks():
    # An odd XOR need not belong to the original set of words.
    assert (4 ^ 5 ^ 6) == 7
    tested = 0
    for size in (1, 3, 5, 7):
        for words in combinations(range(1, 9), size):
            for mask in range(1 << size):
                if mask.bit_count() % 2 == 0:
                    continue
                # A distinct slot per word, bit 4 is a marker.
                merged = 0
                for i, word in enumerate(words):
                    if mask >> i & 1:
                        merged ^= (16 | word) << (5 * i)
                assert merged != 0
                for i, word in enumerate(words):
                    block = (merged >> (5 * i)) & 31
                    assert block == (16 | word if mask >> i & 1 else 0)
                tested += 1
    print("odd marked sums", tested)


def sizes():
    checked = 0
    for m in list(range(2, 200)) + [255, 256, 1023, 1024, 100000]:
        for R in range(1, min(m, 3 * m.bit_length()) + 1):
            B = 1 << (R * R - 1).bit_length()
            inv = 1 << (R - 1)
            h = 1
            while True:
                k = B * ((m + h) // h)
                q = 1 << h
                if q >= 64 * k * inv ** 2:
                    break
                h += 1
            assert q < 256 * k * inv ** 2
            assert 2 * B >= R * (R - 1)
            assert (k - 1) * 64 * inv ** 2 <= q
            assert m + 1 <= k * h // B < m + 1 + h
            checked += 1
    print("width and cap pairs", checked)


if __name__ == "__main__":
    assert __debug__
    columns()
    arrays()
    blocks()
    sizes()
