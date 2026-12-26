"""Finite controls for agreement.md and editions.md. Python standard library."""
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, log, pi


def partitions(items, size):
    """Unlabelled balanced partitions by choosing a cell through the least item."""
    from itertools import combinations
    if not items:
        yield ()
        return
    for rest in combinations(items[1:], size-1):
        cell = (items[0],)+rest
        for others in partitions(tuple(i for i in items if i not in cell), size):
            yield (cell,)+others


def small():
    # Red and blue are the two differences after cancelling common marks.
    for n, d, k in [(8, 4, 2), (12, 6, 3), (12, 4, 2)]:
        counts = [0]*k
        total = 0
        for part in partitions(tuple(range(n)), n//d):
            total += 1
            for t in range(1, k+1):
                red = [sum(i < t for i in c) for c in part]
                blue = [sum(t <= i < 2*t for i in c) for c in part]
                x = sum(b for r, b in zip(red, blue) if r)
                gap = sum(max(0, r-b) for r, b in zip(red, blue))
                assert gap >= t-x
                counts[t-1] += int(gap == 0)
        assert Q(counts[0], total) == Q(n//d-1, n-1)
        assert all(Q(h, total) <= Q(t, d)**t for t, h in enumerate(counts, 1))
        print(f"n={n}, d={d}, k={k}: {total} partitions, exact collisions {counts}")


def tails():
    # Monotonicity in the number of touched sites makes the bound worst
    # when each red site falls in a different cell.
    cases = 0
    for k in [10, 20, 40, 80]:
        for d, m in [(2*k, 1), (2*k, 2), (2*k, k//2), (3*k, 3)]:
            n = d*m
            for t in range(1, k+1):
                size, good = n-t, t*(m-1)
                mu = Q(good*t, size)
                assert mu <= Q(t*t, 2*k)
                masses = [comb(good, j)*comb(size-good, t-j) for j in range(t+1)]
                den = comb(size, t)
                assert sum(masses) == den
                assert sum(j*w for j, w in enumerate(masses)) == mu*den
                assert sum((j-mu)**2*w for j, w in enumerate(masses)) <= mu*den
                for eps in (Q(0), Q(1, 3*k), Q(1, 2*k), Q(1, 20)):
                    if t <= 4*eps*k and eps >= Q(1, 2*k):
                        continue
                    threshold = t-int(2*eps*k)
                    assert threshold-mu >= Q(t, 4)
                    assert Q(sum(masses[threshold:]), den) <= Q(8, k)
                    cases += 1
    print("Rational hypergeometric tests:", cases)


def controls():
    # One hidden exchange and the midpoint on each union, in units of
    # marks. The other sites appear identically under both hypotheses.
    for left, right in product([0, 1], repeat=2):
        ans = Q(left+right, 2)
        assert max(abs(ans-left), abs(ans-right)) <= Q(1, 2)
    # The order of taking min and factoring a constant on p. 17.
    c = log(pi*exp(1)/2)/2
    for k in (2, 4, 8, 16, 20):
        diff = 0
        for s in range(k+1):
            before = min(-c-log(s)/2, 0) if s else 0
            after = -c-log(max(1, s))/2
            diff += (before-after)*comb(k, s)/2**k
        assert abs(diff-c/2**k) < 1e-15
    # Sparse binary row with inclusion probability 1/k. One orientation.
    cases = 0
    for k in (2, 3, 4, 5, 6):
        for h in range(1, k+1):
            numerator = 0
            for bits in product(range(2), repeat=k+h):
                if sum(bits[:h]) == 1 and not any(bits[h:]):
                    numerator += (k-1)**bits.count(0)
            chance = Q(numerator, k**(k+h))
            assert chance == Q(h, k)*Q(k-1, k)**(k+h-1)
            assert chance >= Q(h, 16*k)
            cases += 1
    print(f"Hidden pair and min controls passed. Sparse row comparisons: {cases}")


if __name__ == "__main__":
    small()
    tails()
    controls()
