"""Exhaust the four-site binary label test using exact integer arithmetic."""
from itertools import combinations, product
from collections import defaultdict


def form(n, pairs):
    masks = [0]*n
    for i, j in pairs:
        masks[i] |= 1 << j
        masks[j] |= 1 << i
    polar = [sum(((row & z).bit_count() % 2) << i for i, row in enumerate(masks))
             for z in range(1 << n)]
    sign = [(-1)**sum(((z >> i) & (z >> j) & 1) for i, j in pairs)
            for z in range(1 << n)]
    return polar, sign


def intervals(z):
    bits = []
    while z:
        start = z & -z
        item = (z ^ (z + start)) & z
        assert item and (item & z) == item
        bits.append(item)
        z ^= item
    return bits


def test_rule(labels, polar, reset):
    for d, value in enumerate(labels):
        if d and value == 0:
            chunks = [1 << i for i in range(d.bit_length()) if d >> i & 1] if reset else intervals(d)
            if all((polar[d] & r).bit_count() % 2 == 0 for r in chunks):
                return False
    return True


def expand(labels, sign, reset):
    terms = defaultdict(int)
    powers = [0 if reset else (x & (x >> 1)).bit_count() for x in range(len(labels))]
    for i, j in combinations(range(len(labels)), 2):
        if labels[i] != labels[j]:
            continue
        p = powers[i]+powers[j]
        terms[i & j, i ^ j, p % 2] += sign[i]*sign[j]*2**(p//2)
    return all(value == 0 for value in terms.values())


def binary(n):
    edges = list(combinations(range(n), 2))
    count = 0
    valid = [0, 0]
    for mask in range(1 << len(edges)):
        polar, sign = form(n, [edge for i, edge in enumerate(edges) if mask >> i & 1])
        for h in product(range(4), repeat=n):
            labels = [0]
            for t in h:
                labels += [a ^ t for a in labels]
            for reset in (False, True):
                claim = test_rule(labels, polar, reset)
                assert claim == expand(labels, sign, reset)
                valid[int(reset)] += claim
                count += 1
    print("coefficient checks", count, "full and reset successes", valid)
    assert valid[1] > valid[0]


# A transfer-free check of the alternating runs. Group by parity of
# the power of sqrt(2), summing the exact real and radical coefficients.
def moment(n):
    count = 0
    for d in range(1, 1 << n):
        for marked in range(1 << n):
            if marked & ~d:
                continue
            pair = [0, 0]
            z = d
            while True:
                edges = d & (d >> 1)
                e = (edges & ~(z ^ (z >> 1))).bit_count()
                pair[e % 2] += (-1)**((z & marked).bit_count())*2**(e//2)
                if not z:
                    break
                z = (z-1) & d
            odd = any((r & marked).bit_count() % 2 for r in intervals(d))
            assert (pair == [0, 0]) == odd
            assert odd or pair[0]**2 + 2*pair[1]**2 > 0
            count += 1
    print("path moments", count)


if __name__ == "__main__":
    binary(4)
    moment(9)
