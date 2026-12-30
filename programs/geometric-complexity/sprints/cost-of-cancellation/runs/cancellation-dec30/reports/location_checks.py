"""Small exact checks for separated locations. No asymptotic or rank test."""
from itertools import combinations, product


def check_slots():
    total = 0
    for g in range(1, 4):
        words = list(product(range(2), repeat=g))
        for mask in product(range(2), repeat=4):
            for slot in range(2):
                for word in words:
                    y = (word[0], word[-1])
                    z = tuple(y[j] * mask[2 * slot + j] for j in range(2))
                    allowed = []
                    for candidate in product(range(2), repeat=2):
                        if any(c > a for a, c in zip(y, candidate)):
                            continue
                        cost = sum(y[j] - candidate[j] if mask[2 * slot + j]
                                   else candidate[j] for j in range(2))
                        if cost == 0:
                            allowed.append(candidate)
                    assert allowed == [z]
                    for menu in product(words, repeat=2):
                        price = -1
                        for i, row in enumerate(menu):
                            bits = [row[j]*word[j]*(i == slot) for j in range(g)]
                            price += sum(bits) - 2 * sum(a*b for a, b in combinations(bits, 2))
                        common = sum(a*b for a, b in zip(word, menu[slot]))
                        assert -price == (1 - common)**2
                        total += 1
    return total


def check_thresholds():
    total = 0
    theta = 4
    for y, label, dy, dz in product(range(-20, 21), (0, 1), range(-3, 4), range(-3, 4)):
        marked = abs(y + dy) > 3 * theta
        if abs(y) >= 4 * theta:
            assert marked
        if marked:
            assert (abs(label*y + dz) > theta) == label
        total += 1
    return total


def check_rows():
    total = 0
    for k in range(1, 5):
        for sampled in product(range(-3, 4), repeat=k):
            if max(map(abs, sampled)) < 2:
                continue
            sums = [sum(a*b for a, b in zip(sampled, bits))
                    for bits in product((0, 1), repeat=k)]
            assert 2 * sum(abs(s) >= 1 for s in sums) >= len(sums)
            total += 1
    return total


if __name__ == "__main__":
    print("menus", check_slots(), "thresholds", check_thresholds(), "sampled rows", check_rows())
