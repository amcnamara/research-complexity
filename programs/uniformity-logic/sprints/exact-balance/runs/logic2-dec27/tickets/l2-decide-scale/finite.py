"""Small signed-reply examples, two-table loss, address margins and boundary tests.

Only Boolean arrays and integer lengths are used. No machine is interpreted.
"""

from itertools import product


def signed():
    # Four rows of four cells. The first reply depends on a signed raw probe.
    # The second tests a disjunction chosen by the first reply, the third
    # depends only on the two earlier replies. The budgets are 1, 1 and 0.
    width, rows = 4, 4
    cells = width*rows
    full = (1 << cells)-1
    stable = comparisons = 0

    def bit(x, i):
        return (x >> i) & 1

    for sign, cell in product((0, 1), (1, 5, 15)):
        def replies(x):
            first = bit(x, 0) == sign
            second = (bit(x, cell) or bit(x, 7)) if first else not bit(x, 3)
            return first, bool(second), not (first and second)

        # First fix coordinate 0 at the required sign. For the second
        # reply keep one positive probe. Then a positive third reply is
        # impossible on every remaining completion.
        locked = (1 << cell) | 1
        low = (1 << cell) | sign
        assert replies(low) == (True, True, False)
        for x in range(full+1):
            if x & locked == low:
                assert replies(x) == replies(low)
                stable += 1
        if sign == 0:
            # Discarding negative probes invalidates the very first reply.
            assert replies(full) != replies(low)
        for p in [0] + [1 << i for i in range(cells)]:
            high = low | (full & ~(locked | p))
            assert replies(high) == replies(low) and high & p == low & p
            count = lambda x: sum(bool(x & (15 << (width*i))) for i in range(rows))
            assert count(low) <= 2 and count(high) == rows
            comparisons += 1
        # If the direct probes may use up the whole row, there need
        # not be a free positive left there.
        p = 15 << 8
        assert not (low & p)
        assert (low | (full & ~(locked | p))) & p == 0
    return stable, comparisons


def windows():
    # Two pairs with genuine monotone counts on each world. Vary the
    # starting difference in either direction to model arbitrary earlier bins.
    checked = 0
    for base, delta, small in product((0, 3), (0, 1, 3), (0, 1, 2)):
        left = (base, base, base+small, base+small)
        right = (delta, delta, delta+4, delta+4)
        for h in product(range(-1, 6), repeat=4):
            l1 = sum(abs(a-b) for a, b in zip(h, left))
            l2 = sum(abs(a-b) for a, b in zip(h, right))
            assert l1+l2 >= 2*(4-small)
            assert max(l1, l2) >= 4-small
            checked += 1
    return checked


def old_suffix():
    # Making just the new full addresses longer than the prior cutoff fails.
    w = "0100"
    header = "0" + "1"*len(w) + "0" + w
    prior = {header}   # previous positive with an empty suffix
    cutoff = len(header)
    assert len(header+"101") > cutoff and header in prior
    assert len(w) <= cutoff
    for r in range(cutoff+1, cutoff+40):
        assert 2*r+2 > cutoff


def margins():
    # Check only exponents. Never allocate the padded or unary objects.
    def charge(m):
        return (m+2)*(4+(m+1).bit_length())

    checked = 0
    for p, t, k in product((2, 6, 18), (1, 2, 4), (21, 513)):
        h0, c1 = 17, 8
        for power in range(8, 4097, 8):
            r = 1 << power
            length = (2*p*t+1)*(r+1)
            a = (c1*(r+length+1)-1).bit_length()
            h = p*(2*k+2*r+a+2)+h0
            # If b(floor((r-1)/2)) > t*h then 2*M+2 <= r-1,
            # so F < 2^(r-1). A spare bit bounds F+T.
            if charge((r-1)//2) > t*h and length > max(t*h, r-1)+1:
                assert 2*r+2+length <= 1 << min(t*h, power+32)
                assert (1 << a) < 2*c1*(r+length+1)
                assert h >= 2*p*r
                checked += 1
                break
        else:
            raise AssertionError((p, t, k))
    return checked


if __name__ == "__main__":
    print("Stable assignments, paired completions", signed())
    print("Two-table loss cases", windows())
    old_suffix()
    print("Old suffix counterexample verified")
    print("Integer margin examples", margins())
