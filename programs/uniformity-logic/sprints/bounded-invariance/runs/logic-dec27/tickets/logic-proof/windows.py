"""Endpoint and spacing checks for intervals.md and prefix.md."""
from math import isqrt


def cap(i, m):
    return (i + 2) ** (1 << m)


def slot(level):
    return (1 << (1 << level)) - 2


def prefix_counts():
    # Use levels only. The unary lengths themselves are doubly exponential.
    # For every threshold t, let requests at levels >= t be bad. Count all
    # false approvals available even without the optional truncation test.
    largest = 512
    eligible = [[] for _ in range(largest+1)]
    deadlines = 0
    for s in range(1, largest+1):
        k = 1
        while s % (4**k) == 0:
            r = s - 4**k * (isqrt(s) // 2**k)
            assert 0 <= r < s
            eligible[s].append(r)
            # Largest integer c guaranteed by the spacing argument.
            c = 2**(k-1) // 2
            assert r + c * (1 + isqrt(r)) <= s
            deadlines += 1
            k += 1
    # Charge every stream separately even when they approve at the same level.
    multiple = 0
    for t in range(1, largest+1):
        errors = 0
        for s in range(t, largest+1):
            wrong = sum(r < t for r in eligible[s])
            multiple += int(wrong >= 2)
            errors += wrong
            assert errors <= isqrt(s)
    assert multiple > 0
    # Verify the forward choice m = D(D+3)Y. Here Y = ceil sqrt(H+1).
    for H in range(largest+1):
        for D in range(1, 65):
            N = (D+3) * (isqrt(H)+1)
            assert N > 1 + isqrt(H + D*N)
    print(f"{largest} prefix thresholds, {multiple} simultaneous error cases, "
          f"{deadlines} spacing checks and {64*(largest+1)} forward levels.")


def main():
    intervals = 0
    attained = 0
    # Every small start, plus exact hits and off-by-one cases much farther out.
    starts = set(range(80))
    starts.update(slot(s) + d for s in range(1, 8) for d in (-1, 0, 1))
    for R in range(1, 6):
        slots = [slot(s) for s in range(0, 16, R)]
        for i in starts:
            for m in range(8):
                bound = cap(i, m) - 2
                assert bound < slot(16)
                hits = [j for j in slots if i <= j <= bound]
                assert len(hits) <= 1 + m // R
                if i in slots:
                    assert len(hits) == 1 + m // R
                    attained += 1
                if m == 0:
                    assert i == bound
                intervals += 1

    # Worst consecutive deadlines for (1) under a chosen scale D.
    # At each step take r+3 exactly equal to the growth cap, with j=r.
    packets = 0
    for D in range(1, 5):
        for count in range(1, 1 + 12 // D):
            m = D * count
            for i in range(11):
                u = i
                hits = []
                for _ in range(count):
                    r = cap(u, D) - 3
                    assert u <= r
                    hits.append(r)
                    u = r + 1
                assert len(set(hits)) == count
                assert max(hits) + 3 == cap(i, m)
                assert max(hits) + 2 > cap(i, m-1)
                packets += 1

    # A nonmonotone allowance with isolated cheap levels still suffices.
    for D in range(1, 129):
        m = 1
        while m < 2 * D:
            m *= 2
        allowance = 1 if m & (m-1) == 0 else m
        assert D * (allowance + 1) <= m
        m = 16 * D**2
        assert D * (2 + isqrt(m)) <= m
    print(f"{intervals} windows, {attained} sharp counts at scheduled starts, "
          f"{packets} deadline tests, 128 allowance pairs.")
    prefix_counts()


if __name__ == "__main__":
    main()
