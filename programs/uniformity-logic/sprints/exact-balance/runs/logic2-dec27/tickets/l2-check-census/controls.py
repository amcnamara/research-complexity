"""Arithmetic and fixed word populations only. No table execution or path search."""

from itertools import product


def band(r, a):
    # Start with the smallest power of two covering the length including blank.
    scale = 1
    while scale < r + 1:
        scale *= 2
    h = 2**a
    d, q = 4, 1
    while d*h < 4*scale:
        d *= 2
    while 4*q*scale < d*h:
        q *= 2
    assert d*h == 4*q*scale and scale < 2*(r+1)
    return d, q


def last(budget, prelude, d):
    """Largest original tick visible. Return -1 when even tick zero is absent."""
    free = budget - prelude
    if free < 0:
        return -1
    short, residue = divmod(prelude, d-1)
    if free <= short:
        return free
    # The first gap at bottom costs d-residue, later gaps cost d.
    return short + (free-short+residue)//d


def capacities(k, ell, g, d):
    # Walk from the last bin entry backwards by multiplying deadlines by four.
    space = ell - (2*k+2)
    if space < 0:
        return {}
    j, odd = divmod(space, 2)
    out = {}
    budget = 1 + odd
    while j >= 0:
        out[j] = last(budget, g*(j+1), d)
        budget *= 4
        j -= 1
    return out


def boundaries():
    # Two illustrative unequal description lengths, no compiled table assumed.
    k1, k2 = 101, 102
    bins = cells = even = odd = 0
    missed = [0, 0, 0]
    for r, a in product(range(81), range(17)):
        d, q = band(r, a)
        b = d.bit_length()-1
        assert d == 1 << b
        assert b == 2 + max(0, r.bit_length()-a)
        assert q == 2**max(0, a-r.bit_length())
        if a <= r:
            assert d <= 8*(r+1) and q <= 2**r
        s = 2*r+a+b
        ell = s+2*k1+2
        short = capacities(k1, ell, 3*q, d)
        long = capacities(k2, s+2*k2+2, 8*q, d)
        assert short.keys() == long.keys() == set(range(s//2+1))
        for j in short:
            # A comparison of last visible ticks checks the full initial
            # segments, including all times far beyond the target deadline.
            if j < r:
                assert short[j] == long[j] == (1 << (a+2*(r-j)))
            elif j > r:
                assert short[j] == long[j] == -1
            else:
                assert short[j] == 1 << a and long[j] == -1
            cells += 1
        bins += 1
        odd += s % 2
        even += 1 - s % 2
        # Tick zero on every word, one extra tick, and loss of the residue.
        wrong = capacities(k2, ell, 8*q, d)
        active = lambda c: sum(2**j for j in c if c[j] >= 0)
        missed[0] += active(short)-active(wrong) != 2**r
        p = 3*q*(r+1)
        missed[1] += last(2**(a+b)-1, p, d) < 2**a
        n = p//(d-1)
        missed[2] += n+(2**(a+b)-p-n)//d < 2**a
    assert min(missed) > 0
    print("aligned bins, even, odd, cells", bins, even, odd, cells)
    print("unequal length ignored, late halt, lost residue", *missed)


def preparation(bits, g, d):
    # Trace just the two preparation heads. Distinct markers preserve the
    # first symbol, including the initial blank of an empty word.
    tape = list(bits) + ["_"]
    h = credit = phase = ticks = 0

    def pulse():
        nonlocal credit, phase, ticks
        ticks += 1
        phase += 1
        if phase == d-1:
            credit += 1
            phase = 0

    tape[0] = "!" + tape[0]
    while True:
        for _ in range(g-1):
            pulse()
        if tape[h].endswith("_"):
            break
        h += 1
    while not tape[h].startswith("!"):
        pulse()
        h -= 1
        assert h >= 0
    tape[h] = tape[h][1:]
    pulse()
    assert h == 0 and tape == list(bits)+["_"]
    assert ticks == g*(len(bits)+1)
    assert credit*(d-1)+phase == ticks
    return ticks, credit, phase


def pulses():
    traces = ticks = 0
    for j in range(7):
        for bits in product("01", repeat=j):
            for g, d in product((3, 4, 8, 12, 24), (4, 5, 8, 16, 32)):
                p, credit, residue = preparation(bits, g, d)
                assert last(p-1, p, d) == -1
                elapsed = p
                for t in range(credit+4):
                    assert last(elapsed, p, d) == t
                    assert last(elapsed-1, p, d) == t-1
                    if credit:
                        credit -= 1
                        elapsed += 1
                    else:
                        elapsed += d-residue
                        residue = 0
                    ticks += 1
                traces += 1
    print("preparation traces and charged tick boundaries", traces, ticks)


def populations():
    # Supplied bags of event times. Some combine time zero with later
    # events and thus test a broader algebraic relation than a legal halt.
    count = duplicates = 0
    for r, a in product(range(6), range(5)):
        d, q = band(r, a)
        h = 2**a
        s = 2*r+a+d.bit_length()-1
        first = capacities(13, 28+s, 3*q, d)
        second = capacities(14, 30+s, 8*q, d)
        bags = ((), (0,), (h, h), (h+1,), (0, h, h+1), (h+1, h, h))
        for shift in range(len(bags)):
            words = [(j, bags[(v+j+shift) % len(bags)])
                     for j in first for v in range(2**j)]

            def votes(cut):
                return sum(bool(times) and min(times) <= cut[j] for j, times in words)

            answer = sum(j == r and any(t <= h for t in times) for j, times in words)
            assert votes(first)-votes(second) == answer
            histories = sum(t <= h for j, times in words if j == r for t in times)
            duplicates += answer != histories
            count += 1
    assert duplicates
    print("word populations and failures if counting repetitions", count, duplicates)


def drift():
    # Raw worst-case clipped errors at each length, even before any
    # asymptotic guarantee. Work with cancelled powers and integer ratios.
    rows = empty = bands = 0
    for k in (9, 10, 19, 50, 127):
        for ell in range(2*k+2, 2*k+223):
            rem = ell-2*k-2
            js = [j for j in range(rem//2+1) if (k+1)*2**(rem-2*j) > ell]
            if not js:
                empty += 1
                continue
            assert js == list(range(len(js)))
            # All errors have the same sign and full magnitude.
            full = sum(2**j for j in js)
            assert ell * full**2 * 4**k < (k+1)*2**ell
            rows += 1
    for n in range(4, 16):
        for k, offset in product((9, 9+n), (-1, 0, 1)):
            ell = (1 << (1 << n)) + offset
            # Select the least remaining exponent with the correct parity.
            c = (ell//(k+1)).bit_length()
            c += (ell-c) % 2
            h = 1 << c
            m, odd = divmod(ell-2*k-2-c, 2)
            assert not odd and ell < (k+1)*h <= 4*ell
            assert ell * 4**k <= 4 * 9**k * h
            for i in (0, 1, 2, 5, 17):
                j = m-i
                assert 2*(j+1) <= (k+1)*h <= 16*(j+1)
                bands += 1
    print("full-error bins, exact bins, ratio comparisons", rows, empty, bands)


if __name__ == "__main__":
    pulses()
    boundaries()
    populations()
    drift()
