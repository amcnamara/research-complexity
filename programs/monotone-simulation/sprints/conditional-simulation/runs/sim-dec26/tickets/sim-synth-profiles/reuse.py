"""Adversarial answers satisfying only one-weight success and upper rejection."""
from math import comb, isqrt


def ceil_sqrt_log(n):
    return 1 + isqrt((n-1).bit_length()-1)


def test_counts():
    yes = no = spill = 0
    for n in range(1, 21):
        for m in range(1, n+1):
            for start in range(n+1):
                for gap in range(7):
                    for k in range(m+1):
                        for outside in range(n-m+1):
                            if not start <= outside+k <= start+gap:
                                continue
                            # Minimal acceptance on true words. A witness
                            # at the exact count, zero everywhere else.
                            live = [i for i in range(m+1) if outside+i >= start]
                            assert k in live
                            yes += 1
                            # Maximal acceptance permitted on a false word.
                            # Every count below k-gap might lie.
                            assert not any(k > i+gap for i in live)
                            no += 1
                            if outside+k == start+gap and outside < start:
                                assert k-(start-outside-1) == gap+1
                                spill += 1
    print("true, false, tight cut", yes, no, spill)


def test_lengths():
    count = diff = 0
    for L in range(14, 257):
        for n in (2**L-1, 2**L, 2**L+1):
            v = isqrt(n//8)
            Q = comb(v, 2)
            assert Q*Q >= n
            assert ceil_sqrt_log(Q**2) >= ceil_sqrt_log(n)
            # A shorter band announced at the old graph length alone
            # need not have the desired number of weights.
            diff += ceil_sqrt_log(Q) < ceil_sqrt_log(n)
            count += 1
    print("lengths, narrower old width", count, diff)


if __name__ == "__main__":
    test_counts()
    test_lengths()
