"""Ordered rules, global correction by distinct supports and new masks (17)-(20)."""
from functools import cache
from itertools import combinations_with_replacement, product
from random import Random

rng = Random(4711)
words = range(4)
top = 15  # truth tables encoded as four bits


def tab(f):
    return sum((1 << x) for x in words if f(x))


def inc(t):
    return all(not (t >> x & 1) or (t >> (x | y) & 1) for x in words for y in words)


def affine():
    for a, b, t in product(range(-1, 2), range(-1, 2), range(-2, 4)):
        yield tab(lambda x: a*(x & 1) + b*(x >> 1) >= t)


tables = [t for t in range(top+1) if inc(t)]
thresholds = sorted(set(affine()))
rules = [(i, s) for i in (0, 1) for s in words]
orders = [()] + [(r,) for r in rules] + list(product(rules, repeat=2))


def trigger(x, rule):
    one, s = rule
    return x & s == (s if one else 0)


@cache
def predict(order, t):
    def decision(x):
        return next((r[0] for r in order if trigger(x, r)), t >> x & 1)
    return tab(decision)


def inserted(a, z):
    return tab(lambda x: a >> (x | z) & 1)


def deleted(b, w):
    return tab(lambda x: b >> (x & w) & 1)


def sweep(a, b, order):
    l, u = a, b
    for one, s in reversed(order):
        if one:
            test = inserted(a, s)
            l &= test
            u &= test
        else:
            test = deleted(b, 3 ^ s)
            l |= test
            u |= test
    return l, u


stats = dict(sweeps=0, signed=0, overlap=0, active=0)


@cache
def options(a, b, g):
    f = a | (b & ~g)
    assert inc(f)
    live = b & ~a
    out = []
    for order in orders:
        l, u = sweep(a, b, order)
        for t in thresholds:
            if (predict(order, t) ^ g) & live:
                continue
            assert (a & ~l) == (l & ~f) == (f & ~u) == (u & ~b) == 0
            assert (l | (u & ~t)) == f and inc(l) and inc(u)
            stats["sweeps"] += 1
            stats["signed"] += not inc(t)
            stats["overlap"] += (len(order) == 2 and order[0][0] != order[1][0]
                                 and any(all(trigger(x, r) for r in order) for x in words))
            stats["active"] += bool((t ^ g) & live)
            out.append((l, u, t))
    return out


def verify(f, p, q, tests):
    assert not f & ~(p[0] | p[1])
    assert not ~f & q[0] & q[1]
    assert all(inc(z) for z in (*p, *q))
    result = 0
    for i in range(2):
        row = top
        for j in range(2):
            t = tests[i, j]
            assert (p[i] & ~q[j] & ~(t ^ f)) == 0
            h = q[j] | (p[i] & ~t)
            assert h == q[j] | (p[i] & f) and inc(h)
            row &= h
        result |= row
    assert result == f


def check():
    count = corrected = changed = 0
    choices = list(combinations_with_replacement(tables, 2))
    for a, b, g in product(tables, repeat=3):
        f = a | (b & ~g)
        s = b & ~a
        if a & ~b or not s or not inc(f):
            continue
        for p, q in product(choices, repeat=2):
            if (f & s & ~(p[0] | p[1])) or (~f & s & q[0] & q[1]):
                continue
            l, u, tests, raw = {}, {}, {}, {}
            high = low = 0
            for i, j in product(range(2), repeat=2):
                floor = a | (b & q[j])
                ceiling = a | (b & (q[j] | p[i]))
                assert ceiling & ~floor == s & p[i] & ~q[j]
                l[i, j], u[i, j], tests[i, j] = rng.choice(options(floor, ceiling, g))
                raw[i, j] = t = rng.choice(thresholds)
                high |= (ceiling & ~floor) & g & ~t
                low |= (ceiling & ~floor) & ~g & t
            newp = [u[i, 0] & u[i, 1] for i in range(2)]
            newq = [l[0, j] | l[1, j] for j in range(2)]
            verify(f, newp, newq, tests)
            changed += any((tests[i, j] ^ g) & s & p[i] & ~q[j]
                           for i, j in product(range(2), repeat=2))
            # Use each erroneous word itself as a globally valid support.
            lower, upper = a, b
            for x in words:
                if high >> x & 1:
                    upper &= inserted(a, x)
                if low >> x & 1:
                    lower |= deleted(b, x)
            assert (a & ~lower) == (lower & ~f) == (f & ~upper) == (upper & ~b) == 0
            verify(f, [lower | (upper & z) for z in p],
                   [lower | (upper & z) for z in q], raw)
            corrected += bool(high or low)
            count += 1
    print("distinct masked contexts", options.cache_info().currsize, stats)
    print("grids", count, "ordered with terminal errors", changed,
          "unordered requiring correction", corrected)


if __name__ == "__main__":
    check()
