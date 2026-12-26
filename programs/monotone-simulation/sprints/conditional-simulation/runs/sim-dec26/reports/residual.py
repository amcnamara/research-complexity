"""Arithmetic and Boolean controls for the K3 rank calculation, no circuit search."""
from itertools import product


def majority(x, y, z):
    return (x and y) or (z and (x or y))


def rule(bits):
    if len(bits) == 1:
        return bits[0]
    first = len(bits) // 2
    return majority(rule(bits[:first]), rule(bits[first:-1]), bits[-1])


def check_decoder(caps):
    checked = 0
    for ranks in product(*(range(cap + 1) for cap in caps)):
        for bits in product((0, 1), repeat=len(caps)):
            expected = rule(bits)
            # The even cuts in each block give its rank as a count.
            counts = [sum(r >= k for k in range(1, cap + 1))
                      for r, cap in zip(ranks, caps)]
            total = sum(counts)
            for target in range(sum(caps) + 1):
                recovered = [
                    any(2 * r + bit >= 2 * a + 1 and total - count >= target - a
                        for a in range(cap + 1))
                    for cap, r, bit, count in zip(caps, ranks, bits, counts)
                ]
                if target == total:
                    assert recovered == list(bits)
                if target > total:
                    assert not any(recovered)
                assert (total > target or rule(recovered)) == (
                    2 * sum(ranks) + expected >= 2 * target + 1)
                checked += 1
    return checked


def check_slots():
    checked = 0
    for j in range(1, 10):
        copies = 2 * (2**j - 1)
        for d in range(1, j + 1):
            t = 2**(d - 1)
            for u in range(t + 3):
                boundary = 2*t + copies*(t-u)
                for v in {0, 1, 2*t-1, 2*t, max(0, boundary-1), max(0, boundary)}:
                    fits = copies*u + v + 1 <= 2**(j+d)
                    assert fits == (u <= t and v < boundary)
                    checked += 1
    return checked


if __name__ == "__main__":
    print("odd cuts", sum(check_decoder(caps) for caps in
                          [(0, 0, 0), (1, 1, 3), (2, 2, 1), (1,) * 6 + (2,)]))
    print("integer budgets", check_slots())
