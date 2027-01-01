"""Author checks of the concentrating term and its pure-row correction."""
from itertools import combinations, product


def word_loss(mask, word, s, t):
    h = (mask & word).bit_count() + s - t
    return h * (h - 1) // 2


def correction(a, b, word, s, t, k):
    paid = 0
    for i in range(k):
        sign = ((a >> i) & 1) - ((b >> i) & 1)
        if not sign:
            continue
        v = (word >> i) & 1
        mode = 1 + sign * (s - t) * v
        assert mode >= 0
        paid += mode
        for j in range(k):
            if j == i:
                continue
            term = 1 + sign * v * (((b if j < i else a) & word) >> j & 1)
            assert term >= 0
            paid += term
    return paid


def check(r):
    k = 3*r
    masks = [sum(1 << i for i in support)
             for support in combinations(range(k), r)]
    words = range(1 << k) if r == 2 else (0, 171, 511)
    entries = contacts = 0
    for a, b, word, s, t in product(masks, range(1 << k), words, range(2), range(2)):
        loss = word_loss(a, word, s, t)
        base = word_loss(b, word, s, t)
        extra = correction(a, b, word, s, t, k)
        assert base >= 0 and base + extra == loss + k*(a ^ b).bit_count()
        if a == b:
            assert extra == 0
            contacts += 1
        entries += 1
    print("mask size", r, "paired entries", entries, "contacts", contacts)


if __name__ == "__main__":
    check(2)
    check(3)
