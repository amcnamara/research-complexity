"""Small synthetic controls for the membership-probe comparison."""

from collections import Counter
from itertools import product

S, L, T, X, Y = 0, 12, 9, 15, 14
FLAGS = list(product(range(2), repeat=4))


def table(flags):
    a, b, c, d = flags
    succ = (L, L, Y + a, T - c)
    pred = (0, L - 8*d, 1 + 8*b, T)
    return succ, pred


def printout(flags):
    # Width four, locality two, ordered names 1,2 in S and 3,4 in P.
    bits = "11110"
    for names, vector in zip(("001010", "011100"), table(flags)):
        for k in range(4):
            bits += "10" + names + "".join(f"{w:04b}"[k] for w in vector)
    assert len(bits) == 101
    return bits


def evaluate(bits, offset, u):
    output = ""
    for i in range(4):
        start = 5 + 12*(4*offset + i)
        row = bits[start:start+12]
        assert row[:2] == "10"
        key = "".join(f"{u:04b}"[int(row[j:j+3], 2)-1] for j in (2, 5))
        output += row[8+int(key, 2)]
    return int(output, 2)


def audit():
    printed = [printout(flags) for flags in FLAGS]
    columns = list(zip(*printed))
    varying = [j for j, c in enumerate(columns) if len(set(c)) > 1]
    assert len(varying) == 4
    for flags, bits in zip(FLAGS, printed):
        a, b, c, d = flags
        want = {(S, L)}
        if not (c or d):
            want.add((L, T))
        if a or b:
            want.add((T, X if a else Y))
        succ = [evaluate(bits, 0, u) for u in range(16)]
        pred = [evaluate(bits, 1, u) for u in range(16)]
        assert pred[S] == S
        edges = {(u, v) for u, v in enumerate(succ) if pred[v] == u}
        assert edges == want
        # For each whole proposal at each word at most one switch matters.
        for j in range(2):
            for u in range(16):
                seen = set()
                for k in range(4):
                    flipped = tuple(v ^ (i == k) for i, v in enumerate(flags))
                    if evaluate(printout(flipped), j, u) != evaluate(bits, j, u):
                        seen.add(k)
                assert len(seen) <= 1
        if sum(flags) <= 1:
            eligible = ({u for u, _ in edges} ^ {v for _, v in edges}) - {S}
            assert len(eligible) == 1
            t, = eligible
            assert t >= 8 and (t >= 12) == bool(sum(flags))
    print("switch settings", len(FLAGS), "varying printed positions (zero based)", varying)


def counts():
    # Witness columns 0..7 have tag one, 8..15 tag zero.
    # Four whole-proposal groups of q cells in the first half.
    for q in (1, 2):
        good = []
        for mark in range(16):
            flags = tuple(int(mark in range(i*q, (i+1)*q)) for i in range(4))
            assert sum(flags) <= 1
            good.append((sum(flags) > 0) == (mark < 8))
        assert sum(good) == 8 + 4*q
        print("q", q, "correct tables of three rows", sum(good)**3, "of", 16**3)


def cross_checks():
    # Three rows, four locations per row. On each requested row a
    # deterministic one-cell test may query ANY row and tag both replies.
    worlds = list(product(range(4), repeat=3))
    def trials(i):
        for j, a, miss, hit in product(range(3), range(4), range(2), range(2)):
            mask = sum(1 << pos for pos, w in enumerate(worlds)
                       if (hit if w[j] == a else miss) == (w[i] >= 2))
            yield mask, i != j

    hist = Counter()
    for suite in product(*(trials(i) for i in range(3))):
        masks = [m for m, _ in suite]
        assert all(a.bit_count() <= 48 for a in masks)
        assert all((masks[i] & masks[i-1]).bit_count() <= 36 for i in range(3))
        total = (masks[0] & masks[1] & masks[2]).bit_count()
        assert total <= 27
        hist[sum(cross for _, cross in suite), total] += 1
    print("one-probe triples", sum(hist.values()), "maxima by cross-row count",
          [max(r for c, r in hist if c == k) for k in range(4)])


if __name__ == "__main__":
    assert __debug__
    audit()
    counts()
    cross_checks()
