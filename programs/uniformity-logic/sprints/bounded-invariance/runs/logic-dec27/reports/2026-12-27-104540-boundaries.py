"""Finite controls for the hour-five adjacent-label deduction. Standard library only."""
from collections import Counter
from itertools import permutations, product
from math import factorial
from random import Random


def direct(table, word, limit):
    tape = "<" + word + ">"
    end = len(tape) - 1
    seen = set()
    q = a = b = 0
    while q >= 0:
        if (q, a, b) in seen:
            return False
        seen.add((q, a, b))
        q, u, v = table[q, tape[a], tape[b]]
        a, b = min(end, a + u), min(end, b + v)
        if abs(a - b) > limit:
            return False
    return q == -1


def reveal(table, state, letter, pos, end, limit):
    """Run until halt or first demand for the next shared symbol."""
    if isinstance(state, bool):
        return state
    q, a, b, suffix = state
    lo = min(a, b)
    live = suffix + letter
    assert max(a, b) == pos == lo + len(live) - 1
    seen = set()
    while q >= 0:
        if max(a, b) > pos:
            return q, a, b, live[min(a, b) - lo:]
        if (q, a, b) in seen:
            return False
        seen.add((q, a, b))
        q, u, v = table[q, live[a - lo], live[b - lo]]
        a, b = min(end, a + u), min(end, b + v)
        if abs(a - b) > limit:
            return False
    return q == -1


def paired(table, m, limit):
    """Histogram of Hamming distances from passing words to failing words."""
    seed = (0, 0, 0, "")
    counts = Counter({(seed, seed, 0): 1})
    for pos, alphabet in enumerate(["<"] + ["01"] * m + [">"]):
        following = Counter()
        for (left, right, h), weight in counts.items():
            for x, y in product(alphabet, repeat=2):
                l = reveal(table, left, x, pos, m + 1, limit)
                r = reveal(table, right, y, pos, m + 1, limit)
                following[l, r, h + (x != y)] += weight
        counts = following
    assert sum(counts.values()) == 4**m
    assert all(type(x) is type(y) is bool for x, y, _ in counts)
    size = counts[True, True, 0]
    return size, [counts[True, False, i] for i in range(m + 1)]


def machines():
    rng = Random(52027)
    for j in range(36):
        table = {}
        for q, a, b in product(range(4), "<01>", "<01>"):
            dest = rng.randrange(-2, 4)
            if q == 0 and a == b == "<":
                dest = 1
            table[q, a, b] = dest, rng.randrange(2), rng.randrange(2)
        # Explicitly include a stationary loop, terminal excess, order
        # reversal, early acceptance, clipping, and acceptance at EOF.
        if j < 6:
            table[0, "<", "<"] = [(0, 0, 0), (-1, 0, 1), (1, 1, 0),
                                   (-1, 0, 0), (1, 0, 1), (1, 1, 1)][j]
            for a, b in product("<01>", repeat=2):
                if j == 2:
                    table[1, a, b] = (2, 0, 1)
                    table[2, a, b] = (3, 0, 1)
                    table[3, a, b] = (-1 if a != b else -2, 0, 0)
                if j == 4:
                    table[1, a, b] = (-1 if b == ">" else 1, 0, 1)
                if j == 5:
                    table[1, a, b] = (-1 if a == ">" else 1, 1, 1)
        yield table


def test_windows():
    cases = nonzero = 0
    for table in machines():
        for m in range(7):
            words = ["".join(w) for w in product("01", repeat=m)]
            for cap in sorted({0, 1, (m + 1).bit_length(), m + 1}):
                good = {w for w in words if direct(table, w, cap)}
                hist = [0] * (m + 1)
                for w in good:
                    for z in set(words) - good:
                        hist[sum(a != b for a, b in zip(w, z))] += 1
                assert paired(table, m, cap) == (len(good), hist)
                cases += 1
                nonzero += sum(hist) > 0
    assert nonzero
    print("window comparisons and mixed cases", cases, nonzero)


def orientations(labels):
    return sum((a < b) << j for j, (a, b) in enumerate(zip(labels[::2], labels[1::2])))


def test_paths():
    visits = checks = parity = 0
    for m in range(4):
        n = 2 * (m + 1)
        transitions = [Counter() for _ in range(n - 1)]
        for p in permutations(range(n)):
            x = orientations(p)
            for j, counter in enumerate(transitions):
                y = orientations(tuple(j + (a == j) if a in (j, j + 1) else a for a in p))
                counter[x, y] += 1
                visits += 1
        for truth in range(1 << (1 << m)):
            good = {w for w in range(1 << m) if (truth >> w) & 1}
            enabled = {2 * w + 1 for w in good}
            boundary = sum((w ^ (1 << i)) not in good for w in good for i in range(m))
            expected = (len(good) + boundary) * (factorial(2 * m) // 2**m)
            for counter in transitions:
                actual = sum(v for (x, y), v in counter.items() if x in enabled and y not in enabled)
                assert actual == expected
                checks += 1
            encoded = {(w << 1) + w.bit_count() % 2 for w in good}
            assert len(encoded) == len(good)
            assert all((w ^ (1 << i)) not in encoded for w in encoded for i in range(m + 1))
            parity += 1
    print("label exchanges, table/rank checks, parity tables", visits, checks, parity)


if __name__ == "__main__":
    test_windows()
    test_paths()
