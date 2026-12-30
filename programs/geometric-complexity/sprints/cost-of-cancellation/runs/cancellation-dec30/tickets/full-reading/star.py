"""Verify the six-price matching identity, including all winning labels."""
from collections import Counter
from itertools import product

from checks import WORDS, dot


def folded(k, a, b):
    # Each decision records all allowed choices for replay at ties.
    offset, history = 0, []
    for level in range(k, 0, -1):
        c = 2**level - 1
        gain = a + c * b
        history.append((c, gain))
        z = max(0, gain)
        a -= 2 * z
        offset += c * z
    labels = {0}
    for c, gain in reversed(history):
        left = labels if gain <= 0 else set()
        right = {c - j for j in labels} if gain >= 0 else set()
        labels = left | right
    return offset, labels


def replay(k, a, b, w):
    t = 2**k
    price = [i * a + i * i * b for i in range(t + 1)]
    base, regular = folded(k, a, b)
    assert base == max(price[:-1])
    assert regular == {i for i in range(t) if price[i] == base}
    gain = price[t] - base
    shift = max(0, gain)
    reduced = (w[0] - shift, w[1], w[2], w[3] - shift)
    value = base + shift + max(sum(max(0, v) for v in reduced[::2]),
                               sum(max(0, v) for v in reduced[1::2]))
    recovered = set()
    for x in WORDS:
        if dot(x, reduced) + base + shift != value:
            continue
        busy = x[0] or x[3]
        if busy or gain <= 0:
            recovered.update((j, x) for j in regular)
        if not busy and gain >= 0:
            recovered.add((t, x))
    # Direct incidence check in the star plus the square.
    scores = {(j, x): cost + dot(w, x) for j, cost in enumerate(price)
              for x in WORDS if j != t or not (x[0] or x[3])}
    assert len(scores) == 7 * t + 3
    assert max(scores.values()) == value
    assert {pair for pair, score in scores.items() if score == value} == recovered
    return len(recovered)


if __name__ == "__main__":
    hist = Counter()
    fibers = 0
    for k in range(1, 6):
        t = 2**k
        assert (32 * t + 4 - 1).bit_length() == k + 6
        for j in range(t + 1):
            assert replay(k, 2 * j, -1, (0,) * 4) == (3 if j == t else 7)
            fibers += 1
        for a, b in product(range(-2, 3), repeat=2):
            for word in product(range(-1, 2), repeat=4):
                hist[replay(k, a, b, word)] += 1
        assert replay(k, 0, 0, (0,) * 4) == 7 * t + 3
    print("Fiber probes, six-price grid, tied prices, largest tie:",
          fibers, hist.total(), hist.total() - hist[1], max(hist))
