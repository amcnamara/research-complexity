"""Independent scalar tests of the cost-dependent score and block decoder."""
from itertools import product
from random import Random


def lengths(weights):
    n, total = len(weights), sum(weights)
    assert n > 0 and total > 0
    return [1 + (min(n, (total+t-1)//t) - 1).bit_length() if t else 1+(n-1).bit_length()
            for t in weights]


def plan(weights):
    h = len(weights)
    d = lengths(weights)
    v = [1+min(d[t]+t-i for t in range(i, h)) for i in range(h)]
    assert sum((1 << max(d)) >> x for x in d) <= (1 << max(d))
    assert sum((1 << max(v)) >> x for x in v) <= (1 << max(v))
    times = [min(h+4, i+w+4) for i, w in enumerate(v, 1)]
    assert times == sorted(times)
    jump = [(1 << (h-i)) >> e for i, e in enumerate(v, 1)]

    def A(p):
        return p + sum(g*(p >> (h-i)) for i, g in enumerate(jump, 1))

    W = 3*(1 << h)-1
    schedule = []
    seen = [0]*h
    for j in range(h+4):
        a = min([i for i, x in enumerate(d, 1) if j <= i-x]+[h])
        b = sum(t <= j for t in times)
        assert b <= a and (W << j) < 11*(1 << h)
        for i in range(b):
            assert W < 1+jump[i]
        for i in range(b, a-1):
            seen[i] += 1
        schedule.append((a, W))
        W = W//2 + ((2 << (h-a))-1 if a < h else 0)
    assert W == 0
    assert all(c <= 2*x+4 for c, x in zip(seen, d))
    return schedule, A


def run(schedule, A, p, r):
    h = len(schedule)-4
    y = A(p)+r
    L = 0
    for a, w in schedule:
        assert L <= y <= L+w
        t = L+w//2+1
        if A((p >> (h-a)) << (h-a))+r >= t:
            L = t
    assert L == y


def segments(p, r, spans):
    h = sum(t for t, _ in spans)
    digits = []
    for t, (schedule, A) in spans:
        h -= t
        a = (p >> h) % (1 << t)
        b = (r >> h) % (1 << t)
        # Given earlier true rank bits, every test of this digit block
        # is one shifted positive threshold of the original rank.
        start = (r >> (h+t)) << (h+t)
        for j in range((1 << t)+1):
            assert (b >= j) == (r >= start+(j << h))
        run(schedule, A, a, b)
        digits += [b]
    old = 0
    for (t, _), digit in zip(spans, digits):
        old = (old << t) + digit
    assert r == old


def tables():
    # Same coefficient wire is used by all queries. Test every monotone
    # function of up to three changing inputs via all subsets of generators.
    total = 0
    for c in range(4):
        q = 1 << c
        for mask in range(1 << q):
            def F(x):
                return any((mask >> t & 1) and (t & x == t) for t in range(q))
            values = [F(z) for z in range(q)]
            for y in range(q):
                assert F(y) == any(v and (z & y == z) for z, v in enumerate(values))
                total += 1
    return total


if __name__ == "__main__":
    count = 0
    for h in range(1, 6):
        for weights in product((0, 1, 16384), repeat=h):
            if not any(weights):
                continue
            arg = plan(weights)
            for p, r in product(range(1 << h), repeat=2):
                run(*arg, p, r)
                count += 1
    rng = Random(104)
    for h in (8, 15, 16, 17, 31, 32, 33, 64):
        for i in range(h):
            weights = [int(t == i) for t in range(h)]
            arg = plan(weights)
            for p in [0, (1 << h)-1, 1 << i, (1 << i)-1, rng.randrange(1 << h)]:
                for r in [0, (1 << h)-1, rng.randrange(1 << h)]:
                    run(*arg, p, r)
                    count += 1
    sample = [(2, plan([0, 1])), (1, plan([1])), (3, plan([8, 2, 1]))]
    for p, r in product(range(64), repeat=2):
        segments(p, r, sample)
    print("adaptive searches", count, "segmented searches", 64*64, "table tests", tables())
