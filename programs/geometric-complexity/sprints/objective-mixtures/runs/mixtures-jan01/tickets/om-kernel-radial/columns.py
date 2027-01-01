"""Two layers of actual six-label masks for (81)-(84) in columns.md."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations


def indicators():
    # Seven frequent and two infrequent labels in the marked set.
    first, last = Counter(), Counter()
    count1 = count2 = 0
    for a in combinations(range(18), 6):
        hits = sum(t < 9 for t in a)
        if hits not in (1, 2):
            continue
        weight = 1 + int(0 in a) + int(1 in a)
        count2 += weight
        for e in combinations(a, 2):
            last[e] += weight
        if hits == 2 and sum(t < 7 for t in a) == 2:
            count1 += 1
            first.update(combinations(a, 2))
    return first, last, count1, count2


def tests():
    a, b, n, m = indicators()
    c = 10**80
    e = list(combinations(range(18), 2))
    w = {p: F(c*a[p]+b[p], c*n+m) for p in e}
    j = (7, 8)
    assert a[j] == 0 and 0 < b[j] == min(b.values())
    assert w[j] == min(w.values())
    first = {p: w[p]-w[j] for p in e}
    x, y = max(e, key=first.get)
    q = a[x, y]
    A = first[x, y]
    assert q > 0 and A > 0
    rem = {p: q*first[p]-A*a[p] for p in e}
    B = max(map(abs, rem.values()))
    q2 = B*(c*n+m)
    assert q2.denominator == 1 and A > 10**60 * B > 0
    last = {p: int(rem[p]*(c*n+m)) for p in e}
    for p in e:
        assert first[p] == A*a[p]/q + B*last[p]/(q*q2)

    def singles(t):
        return [F(sum(t[p] for p in e if i in p), 5) for i in range(18)]

    def marked(t):
        return (F(sum(t[p] for p in e), 15)-sum(singles(t)[:9])
                + sum(t[p] for p in e if p[1] < 9))
    all_ones = {p: 1 for p in e}
    v = marked(all_ones)
    output = []
    for digits in (a, last):
        assert v > 0
        output.append(singles(digits))
    rare = []
    for idx, d in enumerate(({p: A*a[p]/q for p in e}, first)):
        shifted = {p: d[p]-marked(d)/v for p in e}
        mass = F(sum(shifted.values()), 15)
        assert mass > 0
        means = [p/mass for p in singles(shifted)]
        assert sum(means[:9]) <= 2 and all(p >= 0 for p in means)
        assert sum(4*p <= 1 for p in means) == 2
        low = sorted(range(18), key=lambda t: (means[t], t))[:4]
        prefix = sorted(range(18),
                        key=lambda t: tuple(r[t] for r in output[:idx+1])+(t,))[:4]
        assert low == prefix and len(set(range(9))-set(prefix)) <= 8
        rare.append(low)
    assert rare == [[7, 8, 0, 1], [7, 8, 2, 3]]
    return n, m, rare


if __name__ == "__main__":
    print("layer totals, prefix positions", tests())
