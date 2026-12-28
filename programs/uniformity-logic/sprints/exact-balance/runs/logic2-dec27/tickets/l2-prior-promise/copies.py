"""Direct public address maps only. No simulation of a source machine."""
from collections import Counter


def address(i, length):
    # A mix of short and long copies, affine maps, heavy fibres and a permutation.
    n = 1 << (max(1, length).bit_length() - 1)
    if i == 1:
        return length
    if i == 2:
        return 5 * length * length
    if i % 4 == 0:
        return length // i
    if i % 4 == 1:
        return 2 * n - 1 - length % 4
    if i % 4 == 2:
        return length * i
    return n + (i * length % n)


def choose(k, b, verify=False):
    n = 1 << k
    low = 1 << (k // 2)
    top = range(7 * n // 4, 2 * n)
    short = {address(i, length)
             for i in range(1, k + 1) for length in range(low)}
    eligible = [r for r in top if r not in short]
    assert k * low <= n // 8 and len(eligible) >= n // 8
    loads = Counter()
    for i in range(1, k + 1):
        for length in range(low, 2 * b * n + 1):
            r = address(i, length)
            if r in top:
                loads[r] += 1
    chosen = min(eligible, key=lambda r: (loads[r], r))
    assert 3 * (chosen - n) >= 2 * n
    assert 1 <= loads[chosen] <= 8 * k * (2 * b + 1)
    if verify:
        early = late = 0
        for i in range(1, k + 4):
            for length in range(b * (chosen + 1) + 1):
                if address(i, length) != chosen:
                    continue
                if i > k:
                    assert length <= b * (1 << i)
                    late += 1
                else:
                    assert low <= length <= 2 * b * n and n <= 2 * length**2
                    early += 1
        assert early <= loads[chosen]
        print(k, b, chosen, len(eligible), loads[chosen], early, late)


def inequalities():
    for k in range(16, 513):
        n = 1 << k
        low = 1 << (k // 2)
        assert k * low <= n // 8 and n <= 2 * low**2
        for b in (1, 7, 64):
            assert k * (2 * b * n + 1) <= 8 * k * (2 * b + 1) * (n // 8)
    print(497 * 3, "packing and cutoff budgets")


if __name__ == "__main__":
    inequalities()
    print("k b chosen survivors load early late")
    for k in (16, 17):
        choose(k, 1, verify=True)
