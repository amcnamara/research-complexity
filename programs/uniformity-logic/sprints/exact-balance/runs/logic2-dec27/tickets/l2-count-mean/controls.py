"""Exact finite controls for the signed interpolation and arithmetic patch arguments.

The graph test uses coloured oriented cycles. Marks make rare collisions visible.
It does not encode the machine, the port alphabet, or the asymptotic family.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod


def falling(x, a):
    return prod(x - i for i in range(a))


def pattern(balls):
    # Name the surviving centres first. All other names, including centres no
    # longer queried, have order of first appearance in the retained tuple.
    names = {ball[1][0]: i for i, ball in enumerate(balls)}
    return tuple(tuple((names.setdefault(v, len(names)), color)
                       for v, color in ball) for ball in balls)


def positions(centres, size):
    return tuple(tuple((x // size, (x + i) % size) for i in (-1, 0, 1))
                 for x in centres)


def signed(k, n=10, size=13):
    # Use only placements in which the copies are numbered by first use.
    # There are (m)_b assignments to copies. Ordinary cycle vertices are
    # marked red at coordinate zero. This is a polynomial count of injections.
    table = Counter()
    for b in range(1, k + 1):
        weight = falling(F(n, size), b) / falling(n, k)
        for centres in permutations(range(b * size), k):
            if tuple(dict.fromkeys(x // size for x in centres)) != tuple(range(b)):
                continue
            balls = tuple(tuple((v, int(v[1] == 0)) for v in ball)
                          for ball in positions(centres, size))
            table[pattern(balls)] += weight
    return table


def base(k, n=10):
    placements = Counter()
    for centres in permutations(range(n), k):
        balls = tuple(tuple((v, 0) for v in ball)
                      for ball in positions(centres, n))
        placements[pattern(balls)] += 1
    table = Counter()
    for balls, count in placements.items():
        a = len({v for ball in balls for v, _ in ball})
        prob = F(count, falling(n, k) * 2**a)
        for colors in product((0, 1), repeat=a):
            event = tuple(tuple((v, colors[v]) for v, _ in ball) for ball in balls)
            table[event] += prob
    return table


def check_projection(table, smaller, k, i, n):
    # Preserve all orbits fixing the k centre names, even after deleting one
    # answer. Its centre can survive as a noncentre in another named ball.
    actual = Counter()
    for event, mass in table.items():
        retained = event[:i] + event[i+1:]
        shape = pattern(retained)
        surviving = {v: w for old, new in zip(retained, shape)
                      for (v, _), (w, _) in zip(old, new)}
        actual[shape, surviving.get(i)] += mass
    expected = Counter()
    for shape, mass in smaller.items():
        a = len({v for ball in shape for v, _ in ball})
        for w in range(k-1, a):
            expected[shape, w] = mass * F(1, n-k+1)
        expected[shape, None] = mass * F(n-a, n-k+1)
    assert actual == expected


def check_cycles():
    n, t = 10, 13
    q = [{(): F(1)}] + [signed(k, n, t) for k in range(1, 4)]
    p = [{(): F(1)}] + [base(k, n) for k in range(1, 4)]
    assert sum(m for e, m in q[1].items() if e[0][1][1]) == F(1, t)
    both_red = sum(m for e, m in q[2].items() if all(a[1][1] for a in e))
    assert both_red == falling(F(n, t), 2) / falling(n, 2) < 0
    bad = [(k, e) for k in range(1, 4) for e in q[k] if q[k][e] < 0]
    eps = min(p[k][e] / (p[k][e] - q[k][e]) for k, e in bad) / 2
    assert 0 < eps < 1
    mixed = []
    for u, v in zip(p, q):
        assert v.keys() <= u.keys()
        mixed.append({e: (1 - eps) * u[e] + eps * v[e] for e in u})
        assert min(mixed[-1].values()) > 0
    assert all(sum(m for e, m in table.items() if not e[0][1][1]) > F(1, 2)
               for table in mixed[1:])
    for seq in (p, q, mixed):
        for k in range(1, 4):
            assert sum(seq[k].values()) == 1
            for i in range(k):
                check_projection(seq[k], seq[k-1], k, i, n)
    print("signed and base patterns", list(map(len, q[1:])), list(map(len, p[1:])))
    print("negative entries", len(bad), "red pair", both_red, "mixture", eps)


def row(x, b, w):
    return [(i*x + b).__floor__() for i in range(w + 1)]


def shifted_intercept(old, new, b, a, w):
    # Move the lower and upper endpoints, staying in the half-open interval.
    # The second row of a division pair contributes bounds on the FIRST b.
    lo, hi = F(0), F(1)
    for d, z in [(1, 0)] + ([] if a is None else [(3, a)]):
        for i, f in enumerate(row(old/d, (b+z)/d, w)):
            lo = max(lo, d*f - z - i*new)
            hi = min(hi, d*(f+1) - z - i*new)
    assert lo < hi
    chosen = min(max(lo, b), hi - min((hi-lo)/2, F(1, 200)))
    assert lo <= chosen < hi and abs(chosen - b) < F(1, 50)
    return chosen


def check_carries():
    w = 11
    cases = pairs = shifts = left_hits = 0
    for theta in range(1, 122):
        # All slopes have denominator containing 127 when reduced. At this
        # width no threshold collision occurs. Pick a small rational motion.
        x = 1 + F(5*theta, 127)
        for sign in (-1, 1):
            y = x + F(sign, 10**10)
            b = F(theta % 13, 13)
            xs, ys, bs, cs, actions = [x], [y], [b], [], []
            for j in range(24):
                p, q = (2, 1) if x < 3 else (1, 3)
                assert (x < 3) == (y < 3)
                a = -(2*b - F(1, 2)).__floor__() if p == 2 else j % 3
                actions.append((p, q, a))
                x, y = p*x/q, p*y/q
                b = (p*b + a - (F(1, 2) if p == 2 else 0))/q
                xs.append(x)
                ys.append(y)
                bs.append(b)
            for j in range(len(xs)):
                if j and actions[j-1][1] == 3:
                    cs.append((cs[-1] + actions[j-1][2])/3)
                else:
                    a = actions[j][2] if j < len(actions) and actions[j][1] == 3 else None
                    cs.append(shifted_intercept(xs[j], ys[j], bs[j], a, w))
            for j, (p, q, a) in enumerate(actions):
                f = row(ys[j], cs[j], w)
                g = row(ys[j+1], cs[j+1], w)
                assert f == row(xs[j], bs[j], w)
                assert g == row(xs[j+1], bs[j+1], w)
                err = p*cs[j] - q*cs[j+1] + a
                assert (err == 0 if q == 3 else 0 < err < 1)
                C = [p*u - q*v + a for u, v in zip(f, g)]
                assert all(-1 <= val <= 2 for val in C)
                for i in range(w):
                    d, d1 = f[i+1] - f[i], g[i+1] - g[i]
                    assert 1 <= d <= 6 and 1 <= d1 <= 6
                    assert p*d - q*d1 == C[i+1] - C[i]
                for col in (-43, -1, 3, 35):
                    x0, x1 = col*ys[j] + cs[j], col*ys[j+1] + cs[j+1]
                    new_a = p*x0.__floor__() - q*x1.__floor__() + a
                    assert p*(x0 % 1) - q*(x1 % 1) + new_a == err
                    shifts += 1
                cases += 1
                pairs += q == 3
                left_hits += bs[j] == 0
    print("carry rows", cases, "divisions", pairs, "zero intercepts", left_hits,
          "translated origins", shifts)


def check_heights():
    # Candidate charges to a fixed bad target at height b, from all intact
    # right strips tied to height zero. A cut before or at b blocks the charge.
    maximum = {}
    for name, period in [('distinct', None), ('alternating', 2)]:
        charges = []
        for b in range(1, 13):
            for cut in ((None,) if period else (None, 12, 13)):
                bases = [i for i in range(b) if
                         (i == 0 if period is None else i % period == 0)
                         and (cut is None or i + 12 < cut)]
                if cut == 12:
                    assert not bases
                if cut == 13 and b == 12:
                    assert bases == [0]
                charges.append(len(bases))
        maximum[name] = max(charges)
    assert maximum == {'distinct': 1, 'alternating': 6}
    print("height charges", maximum)


if __name__ == '__main__':
    check_cycles()
    check_carries()
    check_heights()
