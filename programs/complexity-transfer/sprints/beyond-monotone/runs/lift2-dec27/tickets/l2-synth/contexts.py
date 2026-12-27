"""Deterministic finite replays for contexts.md, using the standard library."""

from itertools import product


def valid(pred, a, b):
    # Words store inputs to negations. A lost one requires a direct gain.
    gain = b & ~a
    return all(
        not ((a & ~b) >> i & 1) or incoming & gain
        for i, incoming in enumerate(pred)
    )


def check_words(pred, words):
    """Implement the monotone terms on every input weight and every marked bit."""
    k = len(pred)
    assert len(set(words)) == len(words)
    assert all(valid(pred, a, b) for i, a in enumerate(words) for b in words[i + 1:])
    full = (1 << k) - 1
    n = len(words) - 1
    for weight, target in enumerate(words):
        actual = 0
        for i, incoming in enumerate(pred):
            assert incoming < 1 << i
            bit = any(
                (word >> i) & 1 and weight >= t and not (incoming & ~word & actual)
                for t, word in enumerate(words)
            )
            actual |= int(bit) << i
        assert actual == target
        for bit in range(2):
            if 0 <= weight - bit < n:
                out = any(
                    weight - bit >= t and not (full & ~word & actual)
                    for t, word in enumerate(words)
                )
                assert out == (bit == 0)
    # Test every omitted set, charging only realized contexts.
    thresholds = []
    for i, p in enumerate(pred):
        for c in set(w & p for w in words):
            first = next(
                (t for t, w in enumerate(words) if (w >> i) & 1 and not (p & ~w & c)),
                len(words)
            )
            thresholds.append((i, first))
    for omitted in range(1 << k):
        starts = [0] * (len(words) + 1)
        for i, first in thresholds:
            if not (omitted >> i & 1):
                starts[first] += 1
        score = 0
        codes = set()
        for t, word in enumerate(words):
            score += starts[t]
            codes.add((word & omitted, score))
        assert len(codes) == len(words)
        assert len(words) <= (1 << omitted.bit_count()) * (sum(starts) + 1)


def exhaustive():
    profiles = families = simultaneous = 0
    maxima = {}
    for k in range(5):
        # Lexicographic with gate zero first.
        words = [sum(b << j for j, b in enumerate(bits)) for bits in product(range(2), repeat=k)]
        for pred in product(*(range(1 << i) for i in range(k))):
            profiles += 1
            best = []
            # For each subset check all ordered pairs by the first selected word
            # and the previously checked suffix.
            forbidden = [
                sum(1 << j for j, b in enumerate(words) if j > i and not valid(pred, a, b))
                for i, a in enumerate(words)
            ]
            passed = bytearray(1 << len(words))
            passed[0] = 1
            for choice in range(1, len(passed)):
                first = choice & -choice
                i = first.bit_length() - 1
                if passed[choice ^ first] and not (choice & forbidden[i]):
                    passed[choice] = 1
                    families += 1
                    if choice.bit_count() > len(best):
                        best = [w for j, w in enumerate(words) if choice >> j & 1]
            check_words(pred, best)
            simultaneous += sum((a ^ b).bit_count() > 1 for a, b in zip(best, best[1:]))
            d = max((mask.bit_count() for mask in pred), default=0)
            assert len(best) <= (1 << d) * (k - d + 1)
            maxima[k, d] = max(maxima.get((k, d), 0), len(best))
            if pred == (0, 0, 1, 6):
                assert len(best) == 9
    for (k, d), size in maxima.items():
        assert size == (1 << d) * (k - d + 1)
    print("graphs, valid nonempty families, simultaneous steps on examples:",
          profiles, families, simultaneous)


def examples():
    counts = 0
    for k in range(9):
        for d in range(k + 1):
            pred = tuple((1 << min(i, d)) - 1 for i in range(k))
            words = [
                sum(b << i for i, b in enumerate(bits)) | (((1 << j) - 1) << d)
                for bits in product(range(2), repeat=d) for j in range(k - d + 1)
            ]
            check_words(pred, words)
            counts += 1
    print("complete prefix and parallel suffix examples:", counts)

    def word(s):
        return int(s[::-1], 2)

    serial = (0, 1, 2)
    a, b, c = map(word, ("001", "010", "100"))
    assert valid(serial, a, b) and valid(serial, b, c) and not valid(serial, a, c)
    for k in range(2, 11):
        pred = (0,) + tuple(1 << i for i in range(k - 1))
        words = [0, 1 << (k - 1)]
        for i in reversed(range(k - 1)):
            tail = ((1 << k) - 1) ^ ((1 << (i + 2)) - 1)
            words.extend((tail | (1 << i), tail | (3 << i)))
        assert len(words) == 2 * k
        check_words(pred, words)
    print("serial graphs with two through ten gates attain twice the gate count")

    fork = (0, 0, 1, 6)
    check_words(fork, list(map(word, (
        "0000", "0001", "0010", "0011", "0110", "1100", "1101", "1110", "1111"))))
    print("adjacent-only test fails, four-gate example attains nine words")


if __name__ == "__main__":
    exhaustive()
    examples()
