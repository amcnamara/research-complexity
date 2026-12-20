"""Exact local certificate for the common rule in dc-patterns.md."""

from fractions import Fraction
from itertools import product


def check():
    # Masks 1..7 are precisely the seven retained questions.
    worst = [0] * 5
    count = 0
    for bits in product((0, 1), repeat=7):
        answer = (0,) + bits + tuple(1 - v for v in reversed(bits)) + (1,)
        labels = (1, 2, 4, 8)
        singles = [answer[i] for i in labels]
        s = sum(singles)
        degrees = [sum(answer[i | j] for j in labels if j != i) for i in labels]
        w = [4 * a + d - s for a, d in zip(singles, degrees)]
        assert sum(w) == 6
        loss = sum(max(0, -v) for v in w)
        assert loss <= s
        worst[s] = max(worst[s], loss)
        rule = [Fraction(max(0, v), 6 + loss) for v in w]
        assert min(rule) >= 0 and sum(rule) == 1
        for event in range(16):
            excess = sum(6 * k - v for i, k, v in zip(labels, rule, w) if event & i)
            assert excess <= s
            count += 1
    assert count == 2048 and worst == [0, 1, 2, 3, 0]
    print(f"{count} exact pattern/event bounds, maximum negative masses {worst}")


if __name__ == "__main__":
    check()
