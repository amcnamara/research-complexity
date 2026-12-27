"""Arithmetic controls for the two padded clocks. No long run is enumerated."""

from math import isqrt


def check_spacing(truncate):
    cases = drops = 0
    used = set()
    last_width = 0
    for k in range(64, 513):
        # One example of b(k) with slow enough growth to truncate some d(k).
        d = (k & -k).bit_length()
        if truncate:
            d = min(d, isqrt(k.bit_length()))
        j = (k*k + d - 1) // d
        drops += int(j < last_width)
        last_width = j
        assert j > k and (j-1)*d < k*k <= j*d
        length = k*k + k + 1
        prefix = 2*k + 3 + (k+2)**10 + length + 2
        offset = (k+2)**10 + length + 2*k + j + 7
        assert offset < 1 << j
        for x in [*range(4), *range(2**k-4, 2**k)]:
            t = (1 << j) + (1 << k) + x
            row = t ^ (1 << (t.bit_length()-1))
            assert row == (1 << k) + x
            assert (j, row) not in used
            used.add((j, row))
            u, r = divmod(t - offset, 4)
            assert 0 <= u < 1 << j
            marks = 2*u.bit_count() + r
            delay = 4*u - 2*u.bit_count()
            assert prefix + marks + 1 + delay + j + 1 == t
            assert max(length+1, marks+1, k+2, j+1) <= (j+1)**2
            cases += 1
    assert drops > 0
    print("truncated", truncate, "padded times", cases, "decreases", drops)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run with Python assertions enabled")
    check_spacing(False)
    check_spacing(True)
