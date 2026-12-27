"""Finite cost checks for the clocks and the two oracle barriers.
Only integer schedules, dependencies and advertised oracle column sizes.
"""


def clocks():
    points = corrections = 0
    for h in range(1, 9):
        m = 1
        for t in range(1, 501):
            while m**h < t+1:
                m += 1
            assert (m-1)**h < t+1 <= m**h
            # Test first hits at zero, around the true bound and the
            # oversized deadline, and no hit at all.
            for hit in {0, t-1, t, t+1, m**h-1, m**h, None}:
                ask = hit is not None and hit < m**h
                got = False
                if ask:
                    for i in range(t+1):
                        assert i <= hit
                        if i == hit:
                            got = True
                            break
                    corrections += not got
                assert got == (hit is not None and hit <= t)
                points += 1
    print("clock probes and corrected positives", points, corrections)


def logarithm(t):
    assert t >= 1
    return t.bit_length()**2


def barriers():
    # Work with exponents of two instead of materializing large tables.
    stages = 0
    for d in range(1, 81):
        for i in range(65):
            j = d+1
            while (1 << j)-i-2 <= d*(j+1):
                j += 1
            r, n = 1 << j, 1 << (j+1)
            assert r+2 <= n
            assert r-i-2 > d*(j+1)  # fresh word after n^d direct reads
            assert logarithm(r) > d*(j+1)  # no indirect read can cross r
            stages += 1
    # Reject an off-by-one choice explicitly. With j+1=d, bare padding
    # length equals the budget, so the strict length proof would be lost.
    assert logarithm(1 << 7) == 8*8
    for r in range(2, 101):
        for t in range(1, r):
            assert t < (1 << logarithm(t))
            assert logarithm(t) <= logarithm(r)
    # Without the padded service, strict freshness works exponentially.
    for i in range(65):
        r = 2*(i+3)
        assert r-i-2 > (2*r)//4
    print("separation stage bounds and raw columns", stages, 65)


if __name__ == "__main__":
    clocks()
    barriers()
