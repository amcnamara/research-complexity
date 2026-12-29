"""Finite structural checks on the incidence rows of one fixed K(4,4)."""

from itertools import combinations


ROWS = tuple(sum(1 << (4 * i + j) for j in range(4)) for i in range(4)) + tuple(
    sum(1 << (4 * i + j) for i in range(4)) for j in range(4)
)
CAP = 6
LIMIT = 4


def mask(indices):
    return sum(1 << i for i in indices)


def parity(word):
    return word.bit_count() % 2


def sums():
    small = []
    for count in range(1, LIMIT + 1):
        for part in combinations(range(8), count):
            support = 0
            for index in part:
                support ^= ROWS[index]
            assert support.bit_count() >= 4
            if count > 1:
                assert support.bit_count() > 4
            if support.bit_count() <= CAP:
                assert 2 * count <= LIMIT
                small.append((support, int(0 in part)))
    return small


def check(demand):
    # Row zero is the output. The other seven rows force its sum to zero.
    full = sum(all(parity(word & row) == (demand if i == 0 else 0)
                   for i, row in enumerate(ROWS)) for word in range(1 << 16))
    assert full == (0 if demand else 512)
    rules = sums()
    previous = {}
    domains = extensions = patterns = 0
    for size in range(CAP + 1):
        current = {}
        for part in combinations(range(16), size):
            domain = mask(part)
            constraints = [(a, demand * b) for a, b in rules if a & domain == a]
            words = set()
            word = domain
            while True:
                if all(parity(word & lhs) == rhs for lhs, rhs in constraints):
                    words.add(word)
                if not word:
                    break
                word = (word - 1) & domain
            assert words
            for i in part:
                parent = domain ^ (1 << i)
                assert {a & parent for a in words} == previous[parent]
                extensions += 1
            if domain in ROWS:
                assert len(words) == 8
                if domain == ROWS[0]:
                    pairs = {(parity(a & 3), parity(a & 12)) for a in words}
                    assert pairs == {(0, demand), (1, 1 ^ demand)}
                    for a in words:
                        # A singleton extra tuple can condition the entire row.
                        assert parity(a) == demand
            current[domain] = words
            domains += 1
            patterns += len(words)
        previous = current
    return domains, extensions, patterns, full


def ports():
    # Two unrestricted values, or one forced value at the external wire.
    cases = 0
    for available in ((0,), (1,), (0, 1)):
        chosen = int(1 in available)
        even = {(a, a ^ y, y) for a in (0, 1) for y in available}
        extra = (0, 1 ^ chosen, chosen)
        assert extra not in even
        for permission in (0, 1):
            active = even | ({extra} if permission else set())
            assert {y for a, b, y in active if a == b} == {
                y for y in available if y <= permission}
            for position in (0, 1):
                assert {t[position] for t in active} == {0, 1}
            cases += 1
    return cases


if __name__ == "__main__":
    print("domains, immediate projections, local patterns, total assignments")
    for target in (0, 1):
        print(target, check(target))
    print("permission cases", ports())
