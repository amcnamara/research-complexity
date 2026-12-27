"""Finite models for proof.md. All first failures and grant times are supplied.
No transducers or proof systems are searched. Run with python3 -B guards.py.
"""
from itertools import product


def query(i, times, allowance, first, reveal):
    """Stages up to revelation of first error, with -1 for silent guards."""
    for r in range(reveal + 1):
        if r == reveal:
            return i < first, r
        count = sum(0 <= t <= r for t in times[i:r+1])
        if count > allowance:
            return True, r
    raise AssertionError("first error failed to stop the schedule")


def schedules():
    checked = 0
    # Every silence/early/late pattern, including false positives on bad inputs.
    for times in product((-1, 1, 7), repeat=6):
        for first in range(7):
            errors = sum(t != -1 for t in times[first:])
            for i in range(8):
                result, _ = query(i, times, errors, first, 9)
                assert result == (i < first)
                checked += 1
    # One mistaken length keeps approving. A repeat must count just once.
    assert query(2, (-1, -1, 1), 1, 2, 12) == (False, 12)
    assert query(2, (-1, -1, 1), 0, 2, 12) == (True, 2)
    # At good descriptions, take approvals only at 2, 4, 16, 256, ...
    # Grant times are length + 2. Check every bound through 16 for h=1.
    times = [j+2 if j in (2, 4, 16, 256) else -1 for j in range(257)]
    for i in range(17):
        result, r = query(i, times, 1, 999, 300)
        assert result and r == sorted(t for t in times[i:] if t >= 0)[1]
    return checked


def log_guard():
    changes = 0
    for t in range(1, 15):
        first_rejection = 2**t - 1
        changed = 0
        for i in range(2**t + 5):
            # Floor of log2(i+1), calculated without rounding.
            approved = (i+1).bit_length() - 1 < t
            j = i if i < t else max(i, first_rejection)
            assert j >= i
            assert ((j+1).bit_length() - 1 < t) == (i < t)
            assert (j != i) == (approved and i >= t)
            if j != i:
                # Its predecessor still approves. Monotonicity gives minimality.
                assert j.bit_length() - 1 < t
                changed += 1
        assert changed == 2**t - 1 - t
        changes += changed
    return changes


if __name__ == "__main__":
    print(f"{schedules()} bad-slice queries, 17 sparse good queries, "
          f"{log_guard()} necessary changes to the logarithmic test.")
