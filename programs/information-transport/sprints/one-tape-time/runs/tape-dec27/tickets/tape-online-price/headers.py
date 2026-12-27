"""Finite checks for the metadata and order of the template queries.
Only positions, bit addresses and length totals are modeled.
"""
from collections import Counter
from fractions import Fraction


def toy():
    # Small artificial widths, two larger scales share each helper length.
    below = {7: 6, 8: 6, 9: 7, 10: 7, 11: 8, 12: 8}
    width = {6: 18, 7: 22, 8: 26}
    addresses = set()
    for h, t in below.items():
        for i in range(1 << h):
            d = 1 + width[t]
            assert d < 1 << (t-1)
            first = ("1" + "1"*h + "0" + format(i, f"0{h}b")).ljust(d, "0")
            second = "0"*d
            key = t, first, second
            assert key not in addresses
            addresses.add(key)
            stop = first.index("0", 1)
            height = stop-1
            bits = first[stop+1:stop+1+height]
            assert len(first) == d and first[0] == "1"
            assert (height, int(bits, 2)) == (h, i)
    return len(addresses)


def trace(h, counter):
    # Abstract frames record the current length parameter, never data.
    # No recursive preparation starts with an open buffer.
    below = {7: 6, 8: 6, 9: 7, 10: 7, 11: 8, 12: 8}
    assert not counter["pending"]
    counter["positions"] += 1 << h
    if h not in below:
        counter["base"] += 1
        return
    t = below[h]
    for _ in range(1 << h):
        trace(t, counter)
        assert not counter["pending"]
        counter["pending"] = 1 << t
        counter["appends"] += counter["pending"]
        counter["submits"] += 1
        counter["pending"] = 0


def parameters():
    cases = 0
    for nu in map(Fraction, ("1/16", "1/3", "1/2", "2/3", "3/4", "9/10")):
        k = -(-4 // nu)
        # Endpoints, repeated helper lengths and several recursion depths.
        for top in [1025, 1026, 2047, 2048, 2049, 65537, 1 << 32, 1 << 256]:
            h = top
            while h > 1024:
                t = k * (h-1).bit_length()
                b_exp = int(nu*t) - 2*(t-1).bit_length()
                assert 0 < t < h and t <= k*h.bit_length()
                assert b_exp >= 0 and (1 << b_exp) >= 2*h + 1
                assert (1 << b_exp) + 1 < (1 << (t-1))
                cases += 1
                h = t
    return cases


if __name__ == "__main__":
    print("toy addresses:", toy())
    counter = Counter()
    trace(10, counter)
    assert counter["submits"] == (1 << 10) * ((1 << 7) + 1)
    assert counter["appends"] == (1 << 10) * (1 << 7) * ((1 << 6) + 1)
    assert counter["base"] == 1 << 17
    print("toy positions and costs:", dict(counter))
    print("parameter transitions:", parameters())
