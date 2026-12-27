"""Logical block checks for delay.md. Only standard library modules."""
import re


def counter(d, c, s, a, max_u):
    """Simulate the real delayed channel, including the read at a stop."""
    assert d >= 4 and 2 * d <= s < a and a % d == 0
    assert s // d + 2 <= a // d
    history = []
    stops = []
    mask = (1 << c) - 1
    zeros = True
    carry = 0
    stage = None
    saw_s = False
    for t in range(a + max_u + 1):
        new, phase, old = history[t - d] if t >= d else (t == 0, False, 0)
        if new:
            if carry:
                return stops
            was_zero, zeros = zeros, True
            stage = -1 if t >= a else int(t != 0 and not saw_s)
            carry = stage
        if t == s:
            phase = saw_s = True
        if t > a and phase and was_zero:
            stops.append(t - a)
        # A candidate end at t uses only the flags from history[t-d].
        value = old + carry
        digit = value & mask
        carry = value >> c
        zeros = zeros and digit == 0
        history.append((new, phase, digit))
    return stops


def test_lengths():
    cases = 0
    for d in range(4, 17):
        for c in (1, 2):
            bound = d << (c * d)
            for s in range(2 * d, min(bound + d, 32 * d)):
                a = (s // d + 3) * d
                assert counter(d, c, s, a, s + 2 * d) == ([s] if s < bound else [])
                cases += 1
    print("delay lengths", cases)


def stats(word):
    """Longest 1 run, its multiplicity, longest 0 run and twice max score."""
    double = word * 2
    one = [len(m[1]) for m in re.finditer(r'(?<=0)(1+)', double)
           if m.start() <= len(word)]
    zero = [len(m[1]) for m in re.finditer(r'(?<=1)(0+)', double)
            if m.start() <= len(word)]
    scores = [len(m[1]) + 2 * len(m[2]) for m in
              re.finditer(r'(?<=0)(?=(1+)0101(0+))', double)
              if m.start() <= len(word)]
    return max(one), one.count(max(one)), max(zero), max(scores, default=0)


def plant():
    d, s, a, q = 4, 16, 80, 120
    n = s + a
    launch = "110" + "10" * 5 + "010"
    work = "1" + "0" * (a - 3) + "10"
    output = work + launch
    marker = "1" * q + "010"
    gap = "10" * 100
    p0 = n + len(gap)
    h = p0 + 2 * d
    old = (launch + work + gap + "1" * (2 * d - 3) + "010"
           + output[:n - d + 1] + gap + marker)
    r = len(old)
    tape = old + output
    headers = {s, h, r}
    assert len(launch) == s and len(output) == n
    assert old[-3:] == "010" and old[:n] == launch + work
    assert h < r and counter(d, 2, s, a, s + 2 * d) == [s]
    assert old[p0:h] == "11111010"
    assert old[h:h + a - d] == "1" + "0" * (a - d - 1)
    for t in range(n + 1):
        p = p0 + 2 * t if t < d else h + t - d
        assert t <= p <= r + t
        if t >= d:
            assert tape[p] == tape[r + t - d]
        assert (p in headers) == (t == d)
        if t < n:
            assert (t in headers) == (t == s)
            assert (r + t in headers) == (t == 0)
            if t < d:
                assert p + 1 not in headers
    # Orient both circles after the same run and its three following bits.
    after = output + old[n:]
    before_stats, after_stats = stats(old), stats(after)
    assert before_stats[:3] == (q, 1, 77) and before_stats[3] <= 2 * (q - 16)
    assert after_stats == (q, 1, 77, 274)
    assert after < old
    print("span", r, "header", h, "twice scores", before_stats[3], after_stats[3])


if __name__ == "__main__":
    test_lengths()
    plant()
