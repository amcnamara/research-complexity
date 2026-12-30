"""Exact tests for (15)-(16) in integer units and seven-product switches."""
from itertools import product
from random import Random


def subsets(n):
    return [[i for i in range(n) if k >> i & 1] for k in range(1 << n)]


def check(x, b, c, unit, alpha):
    def prefix(x, b, c):
        # Include exact threshold ties here. Only the gate implementation
        # of the rounded labels needs a gap.
        h = [(v-alpha+unit-1)//unit for v in b]
        k = [(v-alpha+unit-1)//unit for v in c]
        order = sorted(range(len(c)), key=k.__getitem__)
        d = [sum(row[j] for j in order[:h[a]])-b[a] for a, row in enumerate(x)]
        e = [sum(row[j] for a, row in enumerate(x) if h[a] < l)-c[j]
             for l, j in enumerate(order, 1)]
        best = 0
        for l in range(len(c)+1):
            val = (sum(e[:l])+sum(d[a] if h[a] < l else max(d[a], 0) if h[a] == l else 0
                                 for a in range(len(b))))
            raw = sum(max(0, sum(row[j] for j in order[:l])-v) for row, v in zip(x, b))
            assert val == raw - sum(c[j] for j in order[:l])
            best = max(best, val)
        return best
    expected = max(sum(x[a][j] for a in s for j in t)
                   - sum(b[a] for a in s)-sum(c[j] for j in t)
                   for s in subsets(len(b)) for t in subsets(len(c)))
    left = prefix(list(zip(*x)), c, b)
    right = prefix(x, b, c)
    assert expected == max(left, right)
    return (expected > 0, left < expected, right < expected)


def grid():
    rng = Random(2793)
    n, unit = 8, 256
    trials = failures = left = right = 0
    for p, q in [(2, 2), (2, 3), (3, 3), (3, 4)]:
        choices = range(unit, unit+unit//(8*n)+1)
        for _ in range(2000):
            x = [[rng.choice(choices) for _ in range(q)] for _ in range(p)]
            y = [[rng.randrange(v+1) for v in row] for row in x]
            b = list(map(sum, y))
            c = [sum(x[a][j]-y[a][j] for a in range(p)) for j in range(q)]
            if rng.randrange(2):
                b = [rng.randrange(sum(row)+1) for row in x]
                c = [rng.randrange(sum(row)+1) for row in zip(*x)]
            alpha = rng.choice([64, 79, 96])
            bad, l, r = check(x, b, c, unit, alpha)
            trials += 1
            failures += bad
            left += l
            right += r
    vals = [0, 64, 96, 128, 256, 320, 352, 384, 512]
    for v in product(vals, repeat=4):
        bad, l, r = check([[unit]*2]*2, v[:2], v[2:], unit, 64)
        trials += 1
        failures += bad
        left += l
        right += r
    print("cut tests, positive deficits, missed by one prefix family alone",
          trials, failures, left, right)


def seven():
    count = 0
    for a, b, c, d in product(range(2), repeat=4):
        for e, f, g, h in product([-5, -1, 0, 5], repeat=4):
            def switch(z, x):
                # Offset by two. Three bits, clipping each sign independently.
                assert -2 <= z <= 2 and abs(x) <= 10
                y = -2*x
                rem = z+2
                for t in (4, 2, 1):
                    bit = max(0, min(1, rem-t+1))
                    rem -= t*bit
                    y += t*(min(10*bit, max(x, 0))-min(10*bit, max(-x, 0)))
                return y
            u = switch(a+d, e+h)
            v = switch(c+d, e)
            w = switch(a, f-h)
            z = switch(d, g-e)
            r = switch(a+b, h)
            s = switch(c-a, e+f)
            t = switch(b-d, g+h)
            assert (u+z-r+t, w+r, v+z, u-v+w+s) == (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
            count += 1
    print("seven-product blocks", count)


if __name__ == "__main__":
    grid()
    seven()
