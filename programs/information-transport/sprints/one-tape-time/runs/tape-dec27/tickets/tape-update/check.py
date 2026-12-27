"""Finite controls for motion.md, without constructing or deciding MCSP instances."""

from fractions import Fraction
from itertools import product
from math import comb


def ceil_log(x):
    assert x > 0
    return (x - 1).bit_length()


def budget(n, s):
    """Check the displayed margins on large integer parameters, using no table."""
    ell = s.bit_length() - 1
    h = ceil_log(ell)
    r = 1 << ceil_log(1024 * s * h)
    w = 1 << (3 * h)
    u = ell - 6 * h
    payload = (s * (ell - 10 * h) // w) * w
    d = payload // r
    k = s * h // (64 * ell)
    assert s >= n * n and d > 1 and r % w == 0 and u > 0
    assert ceil_log(2 * (payload + r)) <= n and ceil_log(2 * k * r) <= n
    # Shared negations, common prefixes, high indicators, low indicators,
    # all subset ORs, selected subrows, masking, and the output OR.
    gates = (
        8 * n + 4 + 6 * (d + 1 + k) + 4 * (w + r // w)
        + ((w + u - 1) // u) * (1 << u)
        + payload // w * (((w + u - 1) // u) - 1)
        + 2 * (payload // w)
    )
    assert gates <= s
    count_bits = (
        1 + ceil_log(s + 1) + 5 * s + (s + 1) * ceil_log(s + n + 2)
    )
    assert count_bits <= payload + r // 64
    # Specific check with 256 work symbols and 2^12 control states.
    radius = payload // (128 * 8)
    record_bits = (
        ceil_log(radius) + ceil_log(k + 1)
        + k * (16 + ceil_log(k * r + 1))
    )
    assert record_bits <= r // 32
    view_bits = 12 + 8 * (4 * radius + 1)
    loss = (7 * r // 8) * ((d + 3) // 4) - d - view_bits - ceil_log(k)
    assert loss >= payload // 16
    return ell, h, d


def pause_test():
    """A stationary crossing, after a whole one-bit row was read inside."""
    def trace(outside, row, second):
        # Inside reads row, advances, tests second, and crosses without
        # advancing in a fixed state. Outside tests second and halts.
        if row == second == outside:
            return ("right", "test", 1, second)
        return None

    records = {
        (outside, row, second): trace(outside, row, second)
        for outside, row, second in product(range(2), repeat=3)
        if trace(outside, row, second) is not None
    }
    assert len(records) == 2
    for keep_symbol in [True, False]:
        failures = 0
        for (o1, x1, _), t1 in records.items():
            for (_, x2, _), t2 in records.items():
                match = (t1 == t2) if keep_symbol else (t1[:-1] == t2[:-1])
                if match:
                    failures += not any((o1, x2, z) in records for z in (0, 1))
        assert failures == (0 if keep_symbol else 2)
    return len(records)


def charge_test():
    """Check the averaging and disjoint sum with maximally shared later moves."""
    checked = 0
    for width in range(1, 5):
        for k in range(1, 5):
            for costs in product(range(width + 1), repeat=k):
                for final in range(k * width + 1):
                    total = sum(costs) + final
                    if 2 * total >= k * width:
                        continue
                    hits = 0
                    for i, cost in enumerate(costs):
                        later = sum(costs[i:]) + final
                        # The largest attainable minimum of width nonnegative
                        # crossing counts whose sum is at most later.
                        worst_minimum = later // width
                        hits += cost < width and worst_minimum <= k
                    assert 2 * hits > k
                    checked += 1
    return checked


def adaptive_test():
    """One of four indices can hit. Choose the permitted one from the history."""
    for k in range(1, 8):
        counts = [0] * (k + 1)
        for choices in product(range(4), repeat=k):
            state = hits = 0
            for j in choices:
                hits += int(j == state)
                state = (3 * state + j + 1) % 4
            counts[hits] += 1
        assert counts == [comb(k, i) * 3 ** (k - i) for i in range(k + 1)]
        moment = sum(num * 3 ** i for i, num in enumerate(counts))
        assert Fraction(moment, 4 ** k) == Fraction(3, 2) ** k
        prob = Fraction(sum(counts[(k + 1) // 2:]), 4 ** k)
        assert prob ** 2 <= Fraction(3, 4) ** k
        # A separate choice of starting view per future destroys the bound.
        assert 3 ** k > Fraction(3, 2) ** k


if __name__ == "__main__":
    print("stationary crossing: accepted records", pause_test())
    print("fast movement budgets checked", charge_test())
    adaptive_test()
    print("adaptive histories through 7 rounds: exact moment, upper tail passed")
    scale = 1 << 18
    n0 = (1 << (scale // 2)) + 1
    for name, n, s in [
        ("quadratic", n0, n0 * n0),
        ("fourth root", 4 * scale, 1 << scale),
        ("square root", 2 * scale, 1 << scale),
    ]:
        print(name, "margins passed at (L, H, d) =", budget(n, s))
