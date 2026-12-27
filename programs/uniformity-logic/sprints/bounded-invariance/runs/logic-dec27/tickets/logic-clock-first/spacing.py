"""Check the local timing and first-bound formulas on finite instances."""
from itertools import product


def width(t):
    return (t+1).bit_length()


def slot(u, precision, c=8):
    j = 1
    while min(j, precision(j)) < 4*width(u)+c:
        j += 1
    bits = min(j, precision(j))
    delta = 1 << (j-1-bits//2)
    value = (1 << (j-1)) + (u+1)*delta - 1
    return value, j, bits, delta


def decode(s, precision, c=8):
    j = width(s)
    b = min(j, precision(j))
    if b < 2:
        return None
    q, rem = divmod(s+1-(1 << (j-1)), 1 << (j-1-b//2))
    if rem or not q:
        return None
    required = 4*width(q-1)+c
    if b < required or any(min(i, precision(i)) >= required for i in range(1, j)):
        return None
    return q-1


def check_slots():
    tests = 0
    for h in (lambda j: j, lambda j: j//3, lambda j: j if j & (j-1) == 0 else 0,
              lambda j: 2*j if j % 11 == 3 else j//7):
        prev = -1
        times = list(range(1025)) + [2**p-i for p in range(12, 33) for i in (2, 1, 0)]
        for u in times:
            s, j, b, delta = slot(u, h)
            seed, residue = divmod(s-7, 14)
            assert seed >= 2 and 0 <= residue < 14 and seed*14+7+residue == s
            assert j == width(s) and s >= prev+delta
            assert decode(s, h) == u
            assert decode(s-1, h) is None and decode(s+1, h) is None
            loss = (s+1) >> b
            assert prev < s-loss <= s
            for q in {s, s-loss, s-loss//2}:
                for n in {max(0, u-1), u, u+1}:
                    assert (slot(n, h)[0] >= q) == (n >= u)
            tests += 1
            prev = s
    return tests


def round_index(t, keep):
    length = width(t)
    low = max(0, length-1-keep)
    return ((t+1) >> low << low)-1


def check_rounding():
    tests = 0
    for t in range(4097):
        for h in range(width(t)+2):
            q = round_index(t, h)
            assert width(t) == width(q)
            assert 0 <= t-q <= (t+1) >> min(h, width(t))
            tests += 1
    # A missing guard bit can make a proposed lower endpoint too small.
    t = 10
    short = ((t+1) >> 2 << 2)-1
    assert t-short == 3 > (t+1) >> 2
    assert t-round_index(t, 2) == 1
    return tests


def correction():
    tests = 0
    overshoots = 0
    for bits in product((False, True), repeat=8):
        t = next((i for i, v in enumerate(bits) if v), None)
        for q in (range(t+1) if t is not None else [None]):
            last = -1
            for n in range(10):
                yes = t is not None and n >= t
                pre = q is not None and n >= q
                scan = bits.index(True) if pre else None
                assert (pre and scan <= n) == yes
                overshoots += int(pre and not yes)
                # Illustrative dominating polynomial for the delayed target.
                first = ((1 << t)+2)**2 if t is not None else None
                mapped = first+n-t if yes else n
                assert mapped > last and ((first is not None and first <= mapped) == yes)
                last = mapped
                tests += 1
    return tests, overshoots


if __name__ == "__main__":
    print("slots", check_slots(), "roundings", check_rounding())
    print("cutoff checks and premature positives", correction())
