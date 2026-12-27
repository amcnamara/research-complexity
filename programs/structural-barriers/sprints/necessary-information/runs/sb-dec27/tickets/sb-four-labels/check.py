"""Finite replays for the normalized columns and the four-exclusion example."""

from itertools import combinations, permutations, product

L = tuple(range(4))
STAR = 4
Y = (*L, STAR)


def columns():
    words = tuple(product((0, 1), repeat=4))
    tests = tuple(c for c in words if c[0] == 0 and any(c))
    assert len(tests) == 7
    entries = 0
    for col in words:
        offset = col[0]
        normalized = tuple(bit ^ offset for bit in col)
        chosen = normalized if any(normalized) else tests[0]
        assert chosen in tests
        possible = set()
        for test in tests:
            for post in product((0, 1), repeat=2):
                if all(post[test[i]] == col[i] for i in L):
                    possible.add(test)
        assert possible == ({chosen} if any(normalized) else set(tests))
        for i in L:
            answer = (chosen[i] ^ offset) if any(normalized) else offset
            assert answer == col[i]
            entries += 1
    print(f"{len(words)} columns, {len(tests)} tests, {entries} entries")


def value(y, z):
    return int(y == z)


def label(x, y):
    return x if y == STAR else y


def example():
    # A list cannot repeat a question. For fixed questions each row is independent.
    def triangular(seq):
        return all(any(x != z and all(x == w for w in seq[i + 1:]) for x in L)
                   for i, z in enumerate(seq))

    length = max(n for n in range(5) if any(map(triangular, permutations(L, n))))
    assert length == 2
    allowed = [{i for i in L if value(i, z) == value(STAR, z)} for z in L]
    for n in range(5):
        for sub in combinations(allowed, n):
            assert len(set(L).intersection(*sub)) == 4 - n
    for h, k in combinations(L, 2):
        diff = {z for z in L if value(h, z) != value(k, z)}
        assert diff == {h, k}
        assert allowed[h] & allowed[k] == set(L) - diff

    # In this example the four used tests identify four distinct questions.
    # The binary chain can send the lifted answer directly in one bit.
    signs = [value(0, z) for z in L]
    tests = [tuple(value(i, z) ^ signs[z] for i in L) for z in L]
    assert len(set(tests)) == 4
    order = sorted(tests)
    at = {test: z for z, test in enumerate(tests)}
    checks = 0
    for x, y in product(L, Y):
        report = tuple(value(y, at[test]) for test in order)
        for z in L:
            if x == z:
                continue
            bit = tests[z][label(x, y)]
            assert bit ^ signs[z] == value(y, z)
            assert report[order.index(tests[z])] == value(y, z)
            checks += 1
    print(f"triangular length {length}, minimal conflict size 4, {checks} legal triples")

    # Count forced distinct reports in each supplier cell. This is a lower bound
    # against arbitrary readers. Matching upper witnesses are global encoders.
    for p, required in enumerate((5, 5, 4)):
        bound = len(Y)
        count = 0
        for first in product(range(2**p), repeat=4):
            count += 1
            worst = 0
            for a in set(first):
                seen = [z for z in L if any(first[x] == a and x != z for x in L)]
                rows = {tuple(value(y, z) for z in seen) for y in Y}
                worst = max(worst, len(rows))
            bound = min(bound, worst)
        assert bound == required
        for x, y, z in product(L, Y, L):
            if x != z:
                a = x if p == 2 else 0
                msg = label(a, y) if p == 2 else y
                assert a < 2**p and msg < required and int(msg == z) == value(y, z)
        print(f"p={p}, {count} first maps, {bound} reports, {(bound-1).bit_length()} bits")


if __name__ == "__main__":
    columns()
    example()
