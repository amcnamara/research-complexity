"""Integer controls for exact score thresholds and small-advantage example."""

from itertools import product


def thresholds():
    checks = 0
    for h in range(6):
        H = 1 << h
        for e in range((H + 1) // 2):
            w = H - 2 * e
            for v in range(18):
                for f in (0, 1):
                    errors = 0
                    for z in range(H):
                        rank, rem = divmod(w * v + z, H)
                        y = int(rem + w * f >= H - e)
                        assert rank <= (w * v + H - 1) // H
                        errors += int(y != f)
                        for t in range(19):
                            assert (rank >= t) == (w * v + z >= t * H)
                            assert (2 * rank + y >= 2 * t + 1) == (w * (v + f) + z >= t * H + H - e)
                            checks += 1
                    assert errors == e
    return checks


def tiny():
    tests = 0
    for n in range(1, 4):
        words = list(product((0, 1), repeat=n))
        below = [[all(a <= b for a, b in zip(y, x)) for y in words] for x in words]
        for table in product((0, 1), repeat=len(words)):
            if any(ok and table[j] > table[i]
                   for i, row in enumerate(below) for j, ok in enumerate(row)):
                continue
            for i, x in enumerate(words):
                wins = 0
                for pairs in product(range(4), repeat=n):
                    guess = tuple(p >> 1 for p in pairs)
                    witness = table[words.index(guess)] and all(x[j] or (p & 1) for j, p in enumerate(pairs))
                    # Default accepted on exactly 2^(n+1)-1 of 2^(n+2) words.
                    count = 1 << (n + 2) if witness else (1 << (n + 1)) - 1
                    for p in reversed(pairs):
                        if p == 0:
                            count = 0
                        elif p == 3:
                            count = 1 << (n + 2)
                    wins += count
                assert (2 * wins - (1 << (3 * n + 2))) * (2 * table[i] - 1) >= 1 << (n + 1)
                tests += 1
    return tests


if __name__ == "__main__":
    print("threshold pairs", thresholds())
    print("increasing table and word pairs", tiny())
