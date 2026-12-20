"""Finite controls for the two-mask seed bound. Standard library only."""

from fractions import Fraction as F
from itertools import product

labels = range(4)
q = F(2, 3)


def check_count():
    # Renumber each first-erased site so the first report is 0.
    # Upper bound the good set by ignoring reveal-output restrictions.
    trials = 0
    for r in range(3):
        for new in range(r + 1):
            common = r - new
            branches = list(product((1, 2, 3), repeat=new))
            outputs = list(product(labels, repeat=common))
            for rule in product(outputs, repeat=len(branches)):
                total = F(0)
                for x in product((1, 2, 3), repeat=r):
                    second = rule[branches.index(x[:new])]
                    if all(a != b for a, b in zip(x[new:], second, strict=True)):
                        total += F(3, 2) ** sum(b != 0 for b in second)
                assert total == 3**r
                trials += 1
    return trials


def check_mode():
    # True symbol is 0. The erased marginal may even put its mode on 0.
    cases = 0
    for counts in product(range(13), repeat=4):
        if sum(counts) != 12:
            continue
        p = [F(k, 12) for k in counts]
        mode = max(labels, key=p.__getitem__)
        valid_mode = mode or 1
        d = q**2 * sum(p[i] * p[j] for i, j in product(labels, repeat=2) if i != j)
        for reveal in labels:
            law = [q * p[i] + (1 - q) * (i == reveal) for i in labels]
            law[valid_mode] += law[0]
            law[0] = 0
            assert sum(law) == 1
            assert law[valid_mode] >= q * p[mode]
            # Cancel log_2(3) from both sides of the cross entropy estimate.
            assert 1 - 2 * law[valid_mode] <= -F(1, 3) + 3 * d
            cases += 1
    return cases


if __name__ == "__main__":
    print(f"{check_count()} second-mask rules and {check_mode()} mode cases passed.")
