"""Finite challenges for neg-check-growing. Run without -O. Standard library only."""

from itertools import product
from math import exp, fsum, log, log1p


def budgets(p, d, cs, ct):
    t = ct * ((1 << p) - 1) + 1
    a = cs * ((1 << (p + d)) - 1)
    return t, a, 1 + a // t


def arithmetic():
    checked = excluded = 0
    for p, d, cs, ct in product(range(33), range(1, 33), (1, 3), (1, 3)):
        t, a, b = budgets(p, d, cs, ct)
        q = (1 << p) - 1
        assert t * (b - 1) <= a < t * b
        assert b <= 1 + 3 * (1 << d)
        assert (b == 1) == (cs == 1 and ct == 3 and p > 0 and d == 1)
        excluded += b == 1
        if cs == ct == 1:
            assert b == 1 << d
        if cs == ct == 3:
            assert b > 1 << d
        if ct == 1:
            assert t == q + 1
        else:
            for m in (1, 17, 1 << 200):
                for h in (9, 12):  # pinned proof and this check
                    v = h * t * (t * m + 1)
                    size = h * t * v
                    errors = size // 3 + v
                    assert size == h**2 * t**2 * (t * m + 1)
                    assert t * (size - 2 * errors) - q * size == (h // 3 - 2) * t * v
                    assert (t - 1) * (size - 2 * errors) <= q * size
        checked += 1
    return checked, excluded


def scale(w0, theta, cs, ct, policy, upper):
    """Evaluate the two envelopes for a rounded log length in W = ln ln N.

    No huge integer lengths are instantiated. In the upper envelope we add
    exp(-W) to the ideal next W, an overestimate for rounding. Starting W
    is real. Budget choices can react to the current envelope separately.
    """
    alpha = 1 - 1 / 512
    beta = 1 - 1 / 1024
    w, stop = w0, exp(w0) / w0**2
    jumps = []
    while w < stop:
        i = len(jumps)
        hot = (policy == 1 or (policy == 2 and i % 2 == 0)
               or (policy == 3 and int(w * 1000) % 11 < 3))
        if hot:
            p, d = int(w**2), int(4 * w)
        elif policy == 3:
            p, d = 2, (2 if (cs, ct) == (1, 3) else 1)
        else:
            p, d = 0, 1
        b = budgets(p, d, cs, ct)[2]
        assert b >= 2
        r = theta * log(b)
        ideal = w + log(alpha) + r - log1p(r / w)
        nxt = ideal + (exp(-w) if upper else 0)
        assert w + r / 2 <= nxt <= w + r
        assert nxt - w + log(nxt / w) <= log(beta) + r + 1e-10
        jumps.append(r)
        w = nxt
    total = fsum(jumps)
    assert total <= 2 * (w - w0) + 1e-7
    assert w - total <= len(jumps) * log(beta) + 3 * log(w0) + 1e-7
    return len(jumps)


def schedules():
    sizes = [scale(*args) for args in product((9, 11), (1, 1/32), (1, 3),
                                             (1, 3), range(4), (False, True))]
    # Dropping the denominator can violate the claimed one-step control.
    w = r = 20
    uncorrected = w + log(1 - 1 / 512) + r
    assert uncorrected - w + log(uncorrected / w) > r
    return len(sizes), sum(sizes), max(sizes)


def clip(value, weight, lo, hi):
    return int(weight > hi or (weight >= lo and value))


def bands():
    count = 0
    for m in range(1, 5):
        for lo in range(m + 1):
            for b in range(2, m + 2):
                for width in range(1, (m + 1 - lo) // b + 1):
                    for x, value in product(range(1 << m), (0, 1)):
                        w = x.bit_count()
                        if width == 1:
                            for bit in range(m):
                                # Check on the actual layer only.
                                if w == lo:
                                    mask = 1 << bit
                                    assert ((x & ~mask).bit_count() >= lo) == (not (x & mask))
                        parent = clip(value, w, lo, lo + b * width - 1)
                        r = min(b - 1, max(0, (w - lo) // width))
                        for j in range(b):
                            start = lo + j * width
                            child = clip(value, w, start, start + width - 1)
                            assert (2 * r + parent >= 2 * j + 1) == child
                            if j:
                                assert (r >= j) == (w >= start)
                            count += 1
    return count


def score_cuts():
    count = 0
    for b, t in product(range(2, 6), range(1, 5)):
        for scores in product(range(2 * b), repeat=t):
            target = 2 * sum(x // 2 for x in scores) + int(any(x % 2 for x in scores))
            # From each local list, use all even cuts or all odd cuts.
            even = [sum(x >= j for j in range(2, 2*b, 2)) for x in scores]
            odd = [sum(x >= j for j in range(1, 2*b, 2)) for x in scores]
            best = max(sum(even) - even[i] + odd[i] for i in range(t))
            assert sum(even) == target // 2 and best == (target + 1) // 2
            count += 1
    return count


def table_checks():
    positions = 0
    for width in range(190):
        parity = [i % 2 for i in range(2 * width + 2)]
        rows = []
        for phase in range(3):
            pairs = ((1, 0), (0, 0), (1, 1))
            rows.append([0] + [v for i in range(width) for v in pairs[(i+phase) % 3]] + [1])
        for i, correct in enumerate(parity):
            assert sum(row[i] == correct for row in rows) >= 2
        for mode, row in enumerate([parity, *rows]):
            falls = [i for i in range(1, len(row)) if row[i-1] > row[i]]
            bound = (width + 2) // 3 if mode else width
            assert len(falls) <= bound and all(i % 2 == 0 for i in falls)
            # Binary choices using one comparison per depth. Duplicate
            # the terminal sentinel to fill the unused leaf positions.
            depth = bound.bit_length()
            starts = [0] + falls + [len(row)] * ((1 << depth) - len(falls))
            for score in range(len(row)):
                idx = 0
                for j in reversed(range(depth)):
                    probe = idx + (1 << j)
                    if score >= starts[probe]:
                        idx = probe
                right = starts[idx+1] if idx+1 < len(starts) else len(row)
                assert starts[idx] <= score < right
                gate = next((i for i in range(starts[idx], right) if row[i]), len(row))
                assert (score >= gate) == row[score]
                positions += 1
    return positions


def last_block():
    """A score test can really use all t blocks, even with monotone draw outputs."""
    trials = 0
    for p, ct in product(range(7), (1, 3)):
        q = (1 << p) - 1
        t = ct * q + 1
        # h(a,b) = a AND b. For each of ct draws give q blocks to its
        # rank, one point for each first bit set. The final block is unused.
        # Outputs are F, or the three bits (1,F,0), for F = OR over h.
        ranks = [0] * ct
        for i in range(t):
            threshold = sum(ranks) + (1 if ct == 1 else 2)
            bad = []
            for a, b in product(range(2), repeat=2):
                new = [z + a * (j * q <= i < (j + 1) * q) for j, z in enumerate(ranks)]
                assert max(new) <= q
                y = (a & b) + int(ct == 3)
                if a & b:
                    assert sum(new) + y >= threshold
                elif sum(new) + y >= threshold:
                    bad.append(new)
            assert len(bad) == int(i < t-1)
            if bad:
                ranks = bad[0]
            trials += 1
        assert sum(ranks) == q * ct
    return trials


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("budget choices, excluded:", arithmetic())
    print("schedules, steps, longest:", schedules())
    print("clip checks:", bands())
    print("score tuples:", score_cuts())
    print("table positions:", table_checks())
    print("forced-prefix blocks:", last_block())
