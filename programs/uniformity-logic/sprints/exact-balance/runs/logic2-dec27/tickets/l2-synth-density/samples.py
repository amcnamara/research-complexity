"""Check the density threshold, one shared vector and the converse schedule."""
from collections import Counter
from fractions import Fraction
from itertools import product


def retained(sample, k):
    return {t for t, count in Counter(sample).items()
            if (k + 1) * count > len(sample)}


def thresholds():
    votes = cases = 0
    for k in range(1, 6):
        patterns = list(range(k + 2))
        for counts in product(range(5), repeat=len(patterns)):
            if not sum(counts):
                continue
            sample = [t for t, c in enumerate(counts) for _ in range(c)]
            kept = retained(sample, k)
            assert len(kept) <= k
            for t, count in enumerate(counts):
                if (k + 1) * count > len(sample):
                    assert t in kept
            cases += 1
        assert len(retained(list(range(k)), k)) == k
        assert not retained(list(range(k + 1)), k)
        for a in range(1, 12):
            for gap in (2, 5, 17):
                lower = Fraction(1, k + 1)
                alpha = lower + (Fraction(1, k) - lower) / gap
                beta = (alpha + lower) / 2
                upper = (1 - lower) * a // (beta - lower) + 1
                for m in range(40):
                    first, last = a*(m+1), upper*(m+1)
                    # Worst removal if even the entire discarded prefix was good.
                    total = (beta.numerator * last + beta.denominator - 1) // beta.denominator
                    assert (k + 1)*(total - first) > last - first
                    votes += 1
    return cases, votes


def cycles():
    checks = 0
    for k in range(1, 6):
        for order in product(range(k), repeat=5):
            # 'order' gives an arbitrary correct index at each common bound.
            good = 0
            for h in range(1, 5*k+1):
                block, test = divmod(h-1, k)
                bound = (block+1)*k
                assert h <= bound <= h+k-1
                good += test == order[block]
                assert good >= h // k
            checks += 1
        if k > 1:
            # With a separate list per h, every chosen index can be wrong.
            assert all((h-1) % k != h % k for h in range(1, 5*k+1))
    return checks


def continuations():
    # A false vector agrees through all earlier lengths, even for long windows.
    trials = 0
    for n in (1, 2, 4, 7):
        for m in range(n, 11):
            first = (1 << n) - 1
            zero = bytes((1 << (m + 1)) - 1)
            one = zero[:first] + b'\1' + zero[first+1:]
            assert zero[:first] == one[:first] and zero != one
            if m > n:
                assert {zero[:len(prev)], one[:len(prev)]} == {prev, alternate}
            assert retained([zero, one]*5, 2) == {zero, one}
            prev, alternate = zero, one
            trials += 1
    # A superset fails validity. A proper subset may be valid but incomplete.
    choices = (set(), {1}, {1, 2}, {1, 2, 3}, {1, 4})
    for truth in choices:
        valid = [c for c in choices if c <= truth]
        assert max(valid, key=len) == truth == set().union(*valid)
    return trials


def losses():
    # Verify the factor of two and rounding with exact integer powers.
    trials = 0
    for d in range(1, 8):
        p = 2*d
        for ell in range(20, 61):
            for b in range(1, 6):
                for a0 in range(1, 9):
                    a = a0 + (ell - a0) % 2
                    r = (ell-2-a)//2 - b
                    if r < 2:
                        continue
                    q = (1 << (ell-2*b-1)) * (1 << (ell*(p-1))) // 4
                    w = 1 << r
                    assert (q*w//8)**2 == 1 << (2*p*ell + ell - 6*b - a - 14)
                    trials += 1
    return trials


if __name__ == "__main__":
    print("multiplicities, density windows", thresholds())
    print("common lists", cycles(), "prefix continuations", continuations())
    print("paired losses", losses())
