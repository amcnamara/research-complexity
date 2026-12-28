"""Finite checks for the exterior choice of before or after, independent of MCSP."""
from itertools import product
from math import log2


def entropy(p):
    assert 0 <= p <= 1
    if p == 0 or p == 1:
        return 0.0
    return -p * log2(p) - (1 - p) * log2(1 - p)


def source_types():
    # Four disjoint classes on the capped part: neither, before, after, both.
    # The first class must be charged to the exceptional set.
    tests = 0
    for bad, before, after, both in product(range(9), repeat=4):
        mass = bad + before + after + both
        if not mass:
            continue
        assert 2 * (both + max(before, after)) >= mass - bad
        # A noisy report of a valid sign. Use before when both are valid.
        for rate in range(17):
            p = rate / 32
            good = (1 - p) * (before + after) + both
            assert good >= (1 - p) * (mass - bad)
            tests += 1
    return tests


def channels():
    # Four equiprobable seeds, the first two in branch 0, the rest in branch 1.
    # A report can depend even on which seed within a branch was used.
    # Optimize the decision separately for both possible report values.
    count = equal = 0
    for raw in product(range(17), repeat=4):
        probs = [x / 16 for x in raw]
        info = entropy(sum(probs) / 4) - sum(map(entropy, probs)) / 4
        hit = 0
        for value in (0, 1):
            weights = [p if value else 1 - p for p in probs]
            hit += max(sum(weights[:2]), sum(weights[2:])) / 4
        assert info + 1e-12 >= 1 - entropy(1 - hit)
        a, b, c, d = raw
        if a == b and c == d and a + c == 16 and a <= 8:
            assert abs(info - (1 - entropy(a / 16))) < 1e-12
            assert hit == 1 - a / 16
            equal += 1
        count += 1
    return count, equal


def losses():
    # Test integer margins at both ends and for a range of atypical small sizes.
    count = 0
    for z in [*range(1, 1025), 2**16, 2**32, 2**80]:
        for width in (32 * z, 32 * z + z // 3, 33 * z):
            assert 3 * width * 512 <= (1 << 16) * z
            for i in (1, 3, 10, 100):
                for copies in (1, 2, 15, 1000):
                    # Assuming H <= Z/32, check the finite-cover union exponent.
                    assert 132 * i * copies * z * 160 + 4096 * i * copies * (5 - 16) * z <= -100 * i * copies * z * 160
                    count += 1
    return count


if __name__ == "__main__":
    print("coverage and error cases", source_types())
    print("channels and symmetric equalities", channels())
    print("rate margins", losses())
