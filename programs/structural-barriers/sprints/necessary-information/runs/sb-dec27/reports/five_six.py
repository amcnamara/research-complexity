"""Exact arithmetic and finite tests for the five/six threshold."""
from fractions import Fraction as F

from six_values import check as check_channel


def budgets():
    # A rational enclosure for sqrt(5.01) on the adverse side of each bound.
    mean = F(501, 100)
    root = F(22384, 10000)
    assert root ** 2 > mean
    assert (1 - 1 / mean) / 10 < F(8005, 100000)
    flag = 1 - F(8005, 100000) / F(29, 100) ** 2
    assert flag >= F(1, 21)
    safe = F(13, 40)
    assert root * F(29, 100) < 2 * safe
    threshold = safe - F(1, 1000)
    margin = threshold - F(2, 1000)
    score = (7 * margin - 1) / 6
    assert score == F(209, 1000)
    estimates = F(1, 10**5)
    drift = mean * F(1, 10**12) * 1000**2
    err = (estimates + drift) * 21
    assert err < F(316, 10**6)
    sel = ((root - 1) / 6 + (score + F(4, 3)) * err) / score
    assert sel < F(99, 100)
    # With six values even the limiting perfect-estimate test at margin
    # 1/3 has no surplus in this inequality.
    assert (1 + 6 * F(2, 9)) ** 2 < 6
    assert 2 * mean / 10**6 / F(4, 1000) ** 2 < 1
    assert 1 - 2 * (F(334, 1000) + mean / 10**5) - F(4, 1000) - root / 1000 > safe
    assert max(1 - F(3417, 5120), F(103787, 312500)) < F(333, 1000)
    assert root * F(4, 1000) < F(1, 100)
    distance = F(1, 2 * 10**10 + 1) / F(4, 1000) ** 2
    loss = estimates * 2 + drift + F(4, 10**6) + distance
    assert loss < F(1, 10**4)
    assert F(1, 4200) - F(1, 10**4) > F(1, 10**4)
    print("flag probability >=", flag, "conditional selection <=", sel)


def basis():
    # Each row mask of a binary map supplies one output component.
    # All maps on a two-slot, four-label domain and all eight omitted
    # coordinates. Test every proposed restriction for one output bit.
    per_slot = 4
    dim = 2 * per_slot
    words = range(1 << dim)
    dual = [((1 << per_slot) - 1) << (i // per_slot * per_slot) ^ (1 << i)
            for i in range(dim)]

    def apply(mask, x):
        return (x & mask).bit_count() % 2

    def image(x):
        return sum(apply(m, x) << i for i, m in enumerate(dual))

    assert all(image(image(x)) == x for x in words)
    assert all(image(1 << i) == mask for i, mask in enumerate(dual))
    comparisons = 0
    for i, cut in enumerate(dual):
        visible = [v for j, v in enumerate(dual) if i != j]
        space = {x for x in words if not apply(cut, x)}
        spans = {0}
        for v in visible:
            spans |= {x ^ v for x in spans}
        assert spans == space and len(space) == 1 << (dim - 1)
        proposals = {tuple(apply(m, v) for v in visible):
                     tuple(apply(m, x) for x in sorted(space)) for m in words}
        assert len(proposals) == len(space)
        for m in words:
            masked = tuple(apply(m, v) for v in visible)
            actual = tuple(apply(m, x) for x in sorted(space))
            for proposed, values in proposals.items():
                assert (masked == proposed) == (actual == values)
                comparisons += 1
    # For odd cardinality the all-ones vector is killed.
    for size in (1, 3, 5, 7):
        ones = (1 << size) - 1
        assert all(not apply(ones ^ (1 << i), ones) for i in range(size))
    print(comparisons, "proposal checks, plus four odd-size controls")


if __name__ == "__main__":
    budgets()
    basis()
    check_channel()
