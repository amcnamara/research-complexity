"""Finite checks of the two tail bounds. Use Python 3.10+ from this directory."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from bisect import bisect_left
from circuits import DAG


def disjoin(c, vals):
    v = c.zero
    for w in vals:
        v = c.add("|", v, w)
    return v


def count(c, values):
    t = [c.one]
    for v in values:
        old = t + [c.zero]
        t = [c.one] + [c.add("|", old[j], c.add("&", old[j-1], v))
                       for j in range(1, len(old))]
    return t


def decode(c, cuts, p):
    """Use the true wire entering each NOT as a bit of the transcript."""
    w = 1 << p
    assert len(cuts) == 2*w
    active = [c.one]
    for level in range(p):
        stride = w >> level
        midpoints = [c.add("&", a, cuts[(2*i+1)*stride])
                     for i, a in enumerate(active)]
        g = disjoin(c, midpoints)
        neg = c.add("~", g)
        active = [c.add("&", a, b) for a in active for b in (neg, g)]
    c.out = disjoin(c, [c.add("&", a, cuts[2*i+1]) for i, a in enumerate(active)])
    assert c.neg() == p
    return c


def score(w, blocks):
    """All abstract score positions, or a real OR of W three-bit majorities."""
    if not blocks:
        c = DAG(2*w+1)
        return c, [c.one, *range(c.n)]
    c = DAG(3*w)
    guards, clips = [], []
    for x in range(0, c.n, 3):
        guards.append(x)
        clips += [c.add("|", x, c.add("&", x+1, x+2)),
                  c.add("&", x, c.add("|", x+1, x+2))]
    v, u = count(c, guards), count(c, clips)
    return c, [gate for k in range(w+1) for gate in (v[k], c.add("&", v[k], u[k+1]))]


def omit(t, d, bit):
    return 2*(t//2 - int(t//2 >= d)) + (bit if t in (2*d-1, 2*d) else t % 2)


def trial(p, d, bit, blocks=False):
    w = 1 << p
    c, old = score(w, blocks)
    new = [omit(t, d, bit) for t in range(2*w + 2)]
    assert new == sorted(new) and new[0] == 0 and new[-1] == 2*w-1
    return decode(c, [old[bisect_left(new, j)] for j in range(2*w)], p)


def number(bits):
    n = 0
    for b in bits:
        n = 2*n+b
    return n


def replay(c, x, t, d, b):
    y, transcript = c.run(x)
    assert 2*number(transcript) + y == omit(t, d, b)


def dags():
    abstract = actual = 0
    for p in range(1, 6):
        w = 1 << p
        for d, b in product(range(1, w+1), range(2)):
            c = trial(p, d, b)
            for t in range(2*w + 2):
                replay(c, [int(j < t) for j in range(c.n)], t, d, b)
                abstract += 1
            if p <= 2:
                c = trial(p, d, b, True)
                for x in product(range(2), repeat=c.n):
                    y = int(any(sum(x[i:i+3]) >= 2 for i in range(0, c.n, 3)))
                    replay(c, x, 2*sum(x[::3])+y, d, b)
                    actual += 1
    return abstract, actual


def law(w, j, a, b):
    """The probabilities of the three possible omissions, then a common fair bit."""
    assert a <= F(1, 2) and b <= F(1, 2) and F(1, 3) <= a+b <= 1
    choices = [(j, a), (j+1, 1-a-b), (j+2, b)]
    assert all(1 <= d <= w and mass <= F(2, 3) for d, mass in choices if mass)
    return [(d, c, mass/2) for d, mass in choices if mass for c in (0, 1)]


def laws():
    trials = positions = sharp = 0
    for p in range(1, 6):
        w = 1 << p
        for j, ia, ib in product(range(w), range(7), range(7)):
            if (j == 0 and ia) or (j == w-1 and ib) or ia+ib < 4:
                continue
            a, b = F(ia, 12), F(ib, 12)
            rows = law(w, j, a, b)
            trials += 1
            hist = [set() for _ in range(w+1)]
            tails = [Counter() for _ in range(w)]
            for t in range(2*w+2):
                votes = [(omit(t, d, c), m) for d, c, m in rows]
                assert sum(m for v, m in votes if v%2 == t%2) >= F(2, 3)
                k = t//2
                for i in range(1, w):
                    if i == k:
                        hist[i].add(sum(m for v, m in votes if v//2 < i))
                    else:
                        assert all((v//2 < i) == (k < i) for v, _ in votes)
                        hist[i].add(int(k < i))
                if ia+ib == 4:
                    weights = Counter()
                    for v, m in votes:
                        weights[v//2] += m
                    r, mass = weights.most_common(1)[0]
                    assert mass >= F(2, 3)
                    for label, delta in [('left', -1), ('right', 1)]:
                        tails[r][label] = max(tails[r][label], weights[r+delta])
                positions += 1
            for i in range(1, w):
                expected = {0, 1}
                if i == j:
                    expected.add(a)
                if i == j+1:
                    expected.add(1-b)
                assert hist[i] == expected
            if ia+ib == 4:
                assert tails[j]['left'] == a and tails[j]['right'] == b
                assert all(sum(u.values()) == 0 for k, u in enumerate(tails) if k != j)
                sharp += 1
    return trials, positions, sharp


def thresholds():
    # Extreme odd cuts with exactly e allowed errors, in units of 1/m.
    good = ties = 0
    for m in range(3, 151, 3):
        e = m//3
        for l, r in product(range(e+1), repeat=2):
            if l+r > e:
                continue
            yes = (m-e)-l
            no = e+r
            if l+r == e:
                assert yes == no
                ties += 1
            else:
                assert yes > no
                good += 1
    return good, ties


def and_family():
    pairs = 0
    for n in range(2, 14):
        half = n//2
        assert sum([half-1, n-half-1, 0]) == n-2
        assert max(half-1, n-half-1) == (n+1)//2 - 1
        for x in product(range(2), repeat=n):
            rows = [all(x[:half]), all(x[half:]), False]
            assert sum(y == all(x) for y in rows) >= 2
            pairs += 1
    return pairs


if __name__ == "__main__":
    print("DAG evaluations (abstract and raw)", dags())
    print("laws, score positions, tight tail splits", laws())
    print("strict empirical gaps, equality ties", thresholds())
    print("AND inputs", and_family())
