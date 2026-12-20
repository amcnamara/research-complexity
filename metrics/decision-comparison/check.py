"""Exact local checks for the finite report comparison. Standard library only."""

from fractions import Fraction as F
from itertools import product


def tv(p, q):
    return sum(abs(x - y) for x, y in zip(p, q, strict=True)) / 2


def residuals(k):
    """Check every subset and the centered error before taking expectations."""
    uniform = F(1, k)
    ratios = []
    for bits in product((0, 1), repeat=k):
        s = sum(bits)
        rule = [F(b, s) if s else uniform for b in bits]
        centered = [b - r - (s - 1) * uniform for b, r in zip(bits, rule, strict=True)]
        assert sum(rule) == 1 and sum(centered) == 0
        error = sum(max(F(0), x) for x in centered)
        assert error == F(max(0, s - 1) * (k - s), k)
        if s:
            ratios.append(error / s)
    return max(ratios)


def exclusion(k):
    """A reveals or is blank. B names a state other than the true one."""
    reveal = F(1, k - 1)
    blank = 1 - reveal
    for bits in product((0, 1), repeat=k):
        # Simulate the event "B's report belongs to this subset" from A.
        on_blank = min(F(1), max(F(0), F(sum(bits) - 1, k - 2)))
        assert 0 <= on_blank <= 1
        for state in range(k):
            target = F(sum(bits) - bits[state], k - 1)
            on_reveal = (target - blank * on_blank) / reveal
            assert 0 <= on_reveal <= 1
            assert reveal * on_reveal + blank * on_blank == target
    # Under a uniform prior any blank rule names the true state with
    # probability 1/k. A uniform blank rule attains this in every state.
    for state in range(k):
        target = [F(i != state, k - 1) for i in range(k)]
        simulated = [reveal * x + blank / k for x in target]
        assert tv(target, simulated) == blank / k
    return blank / k


if __name__ == "__main__":
    for k, expected in [(3, (F(1, 6), F(1, 6))), (4, (F(1, 6), F(1, 4)))]:
        bounds = exclusion(k), residuals(k)
        assert bounds == expected
        print(f"{k} reports: {bounds[0]} <= D_{k} <= {bounds[1]}")
