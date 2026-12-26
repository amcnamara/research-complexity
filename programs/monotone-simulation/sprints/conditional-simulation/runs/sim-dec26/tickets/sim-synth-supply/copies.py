"""Finite checks for copies.md. These test local wire identities and probability laws."""
from collections import Counter
from itertools import permutations, product
from math import comb


def cross_pairs():
    count = 0
    for n in (1, 2, 3):
        for flags in range(1 << (n*n)):
            for a, b in product(range(2), repeat=2):
                # A pair of parts has n active rows, two omission rows and n columns.
                compatible = 0
                for row, col in product(range(n+2), range(n)):
                    if row == n:
                        compatible += 1-a
                    elif row == n+1:
                        compatible += 1-b
                    else:
                        compatible += (flags >> (n*row+col)) & 1
                assert compatible == flags.bit_count() + (2-a-b)*n
                assert (compatible > 0) == (not (a and b) or flags != 0)
                count += 1
    return count


def coupling():
    trials = 0
    # Jointly realize a live slot, a random prefix and the visible zero signs.
    # The high-flag row does not require the live index to be in that prefix.
    for n in range(1, 8):
        for h in range(n+1):
            zero, one = Counter(), Counter()
            for order in permutations(range(n)):
                live = 1 << order[0]
                prefix = sum(1 << i for i in order[:h])
                zero[prefix] += 1
                one[live] += 1
                assert h == 0 or prefix & live
                for visible in (0, live):
                    all_zeros = ((1 << n)-1) ^ visible
                    pulled = all_zeros & ~(live if h else 0)
                    actual = all_zeros & ~prefix
                    assert actual & ~pulled == 0
                    trials += 1
            assert len(zero) == comb(n, h) and len(set(zero.values())) == 1
            assert len(one) == n and len(set(one.values())) == 1
    return trials


def exception_expansion():
    checks = 0
    # Try every Boolean assignment table on the three exceptional inputs.
    # On the other inputs the test is an increasing AND.
    for table in range(256):
        for positive in (0, 1):
            extended = []
            for word in range(8):
                hit = any(positive and (table >> guess) & 1 and guess & ~word == 0
                          for guess in range(8))
                extended.append(hit)
                assert not (positive and (table >> word) & 1) or hit
                if hit:
                    assert any((table >> sub) & 1 for sub in range(8) if sub & ~word == 0)
                checks += 1
            for i, j in product(range(8), repeat=2):
                if i & ~j == 0:
                    assert extended[i] <= extended[j]
    return checks


def late():
    checks = 0
    for m in range(1, 24):
        for h in range(m+1):
            a = m+2
            for active in range(m+1):
                x = a + active - h
                for keep in range(a, x+1):
                    for gap in range(m-h, 2*m+1):
                        extra = a+gap-keep
                        assert 0 <= extra <= gap and (keep-a)+extra == gap
                        checks += 1
    return checks


if __name__ == "__main__":
    print("cross, prefix, expansion, fills",
          cross_pairs(), coupling(), exception_expansion(), late())
