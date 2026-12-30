"""Check (29), its support count and the two extra sampling estimates exactly."""

from fractions import Fraction
from fibers import spaces, dot


def order_delta(e, bucket, i):
    left = (1 << i) - 1
    right = ~((2 << i) - 1)
    return ((e >> i) & 1) * (2 * dot(e, bucket & right) - 2 * dot(e, bucket & left))


def check_buckets(n):
    assignments = points = 0
    for w in spaces(n):
        a = n - (len(w).bit_length() - 1)
        for mask in range(1 << n):
            buckets = (mask, ((1 << n) - 1) ^ mask)
            counts = [0] * n
            for e in w:
                for bucket in buckets:
                    score = 0
                    for i in range(n):
                        if not (bucket >> i) & 1:
                            continue
                        d = order_delta(e, bucket, i)
                        assert bool(d) == (bool((e >> i) & 1) and not dot(bucket, e))
                        counts[i] += bool(d)
                        score += d
                    assert score == 0
                points += 1
            assert all(4*c >= len(w) for c in counts if c)
            assert counts.count(0) <= a + len(buckets)
            assignments += 1
    print("subspace and bucket tests", assignments, "ordered changes", points)


def check_tails():
    # exp(9/1000) < 1000/991 by the power series.
    margin = Fraction(1000, 991)
    assert (4**9) * Fraction(253, 400)**44 * margin**792 < 1
    assert 2 * Fraction(151, 200)**4 * margin**8 < 1
    assert 9*128 > 1000
    print("both tail inequalities verified")


if __name__ == "__main__":
    check_buckets(5)
    check_tails()
