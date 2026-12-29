"""Small exact checks of the probability factors and signed comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, perm


def bank(b, x, a, c):
    return F(perm(b+x, a)*perm(b-x, c), perm(2*b, a+c))


def statuses():
    tests = 0
    for b in range(1, 5):
        for u in range(2*b+1):
            for t in range(2*b+1):
                freq = Counter(tuple(i in s for i in range(t))
                               for s in combinations(range(2*b), u))
                for pattern in product((0, 1), repeat=t):
                    a = sum(pattern)
                    p = F(freq[pattern], comb(2*b, u))
                    assert p == bank(b, u-b, a, t-a)
                    tests += 1
    print(tests, "bank patterns")


def mates():
    tests = 0
    for large in range(1, 7):
        for small in range(large+1):
            assignments = list(permutations(range(large), small))
            for t in range(small+1):
                prefix = tuple(range(t))
                for f in range(large-t+1):
                    forbid = set(range(t, t+f))
                    got = sum(z[:t] == prefix and forbid.isdisjoint(z)
                              for z in assignments)
                    want = F(perm(large-t-f, small-t), perm(large-t, small-t))
                    assert F(got, len(assignments)) == want/perm(large, t)
                    tests += 1
    print(tests, "partial injection patterns")


def pairings(xs, k):
    if not xs:
        yield {}
        return
    for i in range(1, len(xs)):
        for m in (k, k-1, -k, 1-k):
            for rest in pairings(xs[1:i]+xs[i+1:], k):
                yield {xs[0]: m, xs[i]: -m, **rest}


def moments():
    # Start before truncation. Keep multiplicity when the same assignment
    # arises from multiple perfect pairings.
    h, k = 8, 3
    law = [tuple(z[i] for i in range(h)) for z in pairings(list(range(h)), k)]
    tests = 0
    for s in (0, k, k-1, -k, 1-k):
        part = [z for z in law if not s or z[0] == s]
        assert len(part)*(4 if s else 1) == len(law)
        for m in (1, 2, 4, 8):
            for i in range(0, h, m):
                shifts = [sum(z[i:i+m])-(s if i == 0 else 0) for z in part]
                assert F(sum(shifts), len(part)) == F(-s*(m-(i == 0)), h-1)
                assert sum(x*x for x in shifts) <= len(part)*k*k*(m+1)
                tests += 1
    print(len(law), "paired samples,", tests, "conditional moment checks")


def charges(g, k, large):
    for pos in combinations(range(g), k if large else 1):
        other = [i for i in range(g) if i not in pos]
        for neg in combinations(other, k+1 if large else 1):
            yield tuple(k if i in pos else 1-k if i in neg else 0 for i in range(g))


def toy(k):
    # A single row with the pin at its east end. Four sites per group, one
    # leaf per site. The observation in group zero requires one unmatched
    # slot of the chosen sign at site zero, an active and an inactive
    # forward slot at the parent, and a specified match of the active slot
    # back into a prescribed reverse slot there. Also observe a distant
    # bank and optionally a negative unmatched slot in group one.
    g, h = 2*k+4, 4
    j = g*h
    b, wide = 8*k*k, 16*k**5
    def branch(z, sign):
        end = F(max(0, sign*z[0]), 2*b)
        x = z[0]+z[1]
        return end*bank(2*b, x, 1, 1)*F(1, 2*(4*b+x))

    def remote(x):
        return bank(wide, x, k*k, 1)

    grouped = []
    for large in (False, True):
        records = Counter()
        for z in charges(g, k, large):
            assert sum(z) == 1
            records[z[0], z[1], sum(z[:g//2])] += 1
        grouped.append(records)
    dense = list(pairings(list(range(h)), k))
    for sign, second in product((1, -1), (False, True)):
        observed = [branch(z, sign) for z in dense]
        q = sum(observed)/len(dense)*remote(0)
        if second:
            q *= sum(F(max(0, -z[0]), 2*b) for z in dense)/len(dense)
        values = []
        for freq in grouped:
            val = F(0)
            for (s, y, x), count in freq.items():
                w = branch((s, 0), sign)/h
                if second:
                    w *= F(max(0, -y), 2*b*h)
                val += count*w*remote(x)
            values.append(val/sum(freq.values()))
        p, r = values
        normalized = j*(k*p-r)/q
        assert abs(normalized) < 8
        if not second:
            # With the remote count held at baseline the two single-site
            # terms cancel exactly for positive and leave one copy for negative.
            s = k if sign > 0 else 1-k
            m = k if sign > 0 else k+1
            baseline = branch((s, 0), sign)*remote(0)
            assert (k-m)*baseline == (0 if sign > 0 else -baseline)
            assert abs(j*p-baseline)*k < baseline
            assert abs(j*r-m*baseline)*k < m*baseline
        print(k, sign, "two" if second else "one", round(float(normalized), 7))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    statuses()
    mates()
    moments()
    print("k, first sign, observed groups, J(kP-R)/Q")
    for k in (2, 3, 4):
        toy(k)
