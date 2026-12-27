"""Finite checks of sparse.md. Run with python3 -B adverse.py from any directory.

The output alphabet models six observations, including time of termination.
There is no search over actual proof systems.
"""
from itertools import permutations, product
from math import factorial, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[6]))
from control import encode  # launch path construction


def words(n):
    return map("".join, product("01", repeat=n))


# Tiny syntax: true, false, X, X or (not Y), incomplete code, late true.
# These are observed outputs at a clock boundary, not actual machine programs.
TRUE, FALSE, ATOM, DISJ, BROKEN, LATE = (
    ("00", 0), ("01", 0), ("10", 0), ("11", 0), ("1", 0), ("00", 1)
)
OBS = (TRUE, FALSE, ATOM, DISJ, BROKEN, LATE)


def q(n):
    return 2 * (n + 1)


def need(n):
    return n + 1 + q(n)


def changed(z, budget, observe):
    """Only the branch where the baseline can possibly be changed."""
    if not z or z[0] != "1" or "1" in z[1 + budget:]:
        return False
    m = -1
    while need(m + 1) <= budget:
        m += 1
    if m < 0 or "1" in z[1 + need(m):]:
        return False
    first = z[1:m+2]
    if "1" not in first:
        return False
    x = first[:first.rindex("1")]
    y = z[m+2:1 + need(m)]
    out, delay = observe(x)
    if q(len(x)) + delay > q(len(x)) or len(out) != 2:
        return "1" not in y
    count = {"00": 0, "01": 0, "10": 1, "11": 2}[out]
    if "1" in y[count:]:
        return False
    return {"00": False, "01": True, "10": y[0] == "0", "11": y[:2] == "01"}[out]


def read_pairs(path):
    return "".join("1" if i < j else "0" for i, j in zip(path[::2], path[1::2]))


def tables():
    # Each non-true observation happens to have ONE legal assignment block.
    # Check exact multiplicities, including proof strings ending in ones.
    cases = hits = 0
    for values in product(OBS, repeat=3):
        table = dict(zip(("", "0", "1"), values))
        for n in (0, 1):
            expected = sum(v != TRUE for x, v in table.items() if len(x) <= n)
            for k in (1, 2, 3):
                ell = 1 + need(n)**k
                b = need(n)
                assert b**k == ell - 1 and (b+1)**k > ell - 1
                found = 0
                for u in words(b):
                    z = "1" + u + "0" * (ell - 1 - b)
                    cases += 1
                    if not changed(z, b, table.__getitem__):
                        continue
                    found += 1
                    path = encode(tuple(map(int, z)))
                    assert read_pairs(path) == z
                    swap = (2, 1) + path[2:]
                    assert read_pairs(swap) == "0" + z[1:]
                    assert not changed(read_pairs(swap), b, table.__getitem__)
                    if k > 1:
                        assert not changed(z[:-1] + "1", b, table.__getitem__)
                assert found == expected
                hits += found
    return cases, hits


def main():
    cases, hits = tables()
    # For the empty proof and k=1, all 8! labellings, one accepting word.
    total = sum(changed(read_pairs(p), 3, lambda _: BROKEN)
                for p in permutations(range(1, 9)))
    assert total * 16 == factorial(8)
    # A timeout with a true partial output must still be caught on the short input.
    late = lambda x: LATE if not x else TRUE
    assert changed("1100000", 6, late)
    assert not changed("1100001", 6, late)  # nonzero unused assignment
    assert not changed("1000000", 6, late)  # missing last one
    assert not changed("11000001", 7, late)  # nonzero spare bit
    # A nonzero second bit is essential. Reverse order and all zeros both fail.
    assert changed("1101", 3, lambda _: DISJ)
    assert not changed("1110", 3, lambda _: DISJ)
    assert not changed("1100", 3, lambda _: DISJ)
    # Isolated capacities. The very first spike overshoots a query at zero.
    spikes = lambda ell: ell - 1 if ell >= 8 and ell & (ell - 1) == 0 else 0
    at_one = lambda x: DISJ if x == "1" else TRUE
    found = [any(changed("1" + u + "0" * (ell-1-spikes(ell)), spikes(ell), at_one)
                 for u in words(spikes(ell))) for ell in range(1, 13)]
    assert [i for i, hit in enumerate(found, 1) if hit] == [8]
    assert not any(found[:4]) and any(found[:9]) and not found[8]
    assert spikes(8) >= need(1)
    assert next(ell for ell in range(1, 13) if spikes(ell) >= need(0)) == 8
    assert at_one("") == TRUE and at_one("1") != TRUE
    # No exhaustive search at the late threshold. Check inverse lengths and swaps.
    for t in (0, 1, 13, 101):
        ell = 1 + need(t)**2
        assert isqrt(ell - 2) < need(t) == isqrt(ell - 1)
        for bad in (BROKEN, FALSE, ATOM, DISJ, LATE):
            observe = lambda x: bad if x == "0" * t else TRUE
            for m in (t, t+1):
                b = need(m)
                z = "1" + "0"*t + "1" + "0"*(m-t) + ("01" if bad == DISJ else "00")
                z += "0" * (1 + b*b - len(z))
                assert changed(z, b, observe)
                assert not changed(z, b, lambda _: TRUE)
                assert not changed(z[:-1] + "1", b, observe)
    print(f"{cases} eligible words, {hits} witnesses and swaps, "
          f"{total}/{factorial(8)} labellings. Padding, spikes and late errors passed.")


if __name__ == "__main__":
    main()
