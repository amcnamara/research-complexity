"""Check sign margins on abstract binary columns, and integer bounds only."""
from itertools import combinations_with_replacement


def margins():
    checked = 0
    for d in (1, 2, 3):
        # The extra independent bit is toggled with every low mask.
        for t in (1, 3, 5, 7):
            for symbols in combinations_with_replacement(range(1 << d), t):
                odd_words = [0]
                for v in symbols[1:]:
                    odd_words += [w ^ v ^ symbols[0] for w in odd_words]
                odd_words = [w ^ symbols[0] for w in odd_words]
                totals = [0] * len(odd_words)
                unanimous = 0
                for a in range(1 << d):
                    bits = {(a & v).bit_count() % 2 for v in symbols}
                    if len(bits) == 1:
                        unanimous += 2
                    for extra in (0, 1):
                        y = next(iter(bits)) if len(bits) == 1 else extra
                        assert y in bits
                        for i, word in enumerate(odd_words):
                            totals[i] += 1 if (a & word).bit_count() % 2 == y else -1
                assert set(totals) == {unanimous}
                checked += 1
    print("independent-bit symbol collections", checked)


def dyadic():
    checks = 0
    for R in range(1, 40):
        inv = 1 << (R - 1)
        for k in (1, 2, 3, 4, 127, 1000, 5 ** 8):
            q = 1 << (256 * k * R * R * inv * inv - 1).bit_length()
            for j in range(1, R + 1):
                denom = 1 << j
                pairs = q * denom ** 2
                target = q * denom // (4 * R * inv)
                assert target <= q
                assert target ** 2 >= 2 * (pairs + 1) * k
                checks += 1
    print("dyadic thresholds", checks)


if __name__ == "__main__":
    assert __debug__
    margins()
    dyadic()
