"""A six-output link, a constant-size register at resets and prefix defects."""
from itertools import product
from random import Random
from math import prod, comb

rng = Random(430943)


def six(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f+c*g+d*h, a*f+b*e+d*g-c*h,
            -a*g+b*h+c*e+d*f, -a*h-b*g+d*e-c*f, c*g-d*h, c*h+d*g)


def step(v, w):
    t = [v[0]*x for x in w]
    for j, x in enumerate(v[1:]):
        bit = 1 << j
        for i, a in enumerate(w):
            t[i ^ bit] += x*a*(-1)**((i & (2*bit-1)).bit_count())
    return tuple(t)


def norm(x):
    return sum(u*u for u in x)


seed = (1,) + 31*(0,)


def replay():
    count = 0
    for length in (1, 2, 3, 8, 17, 31):
        for _ in range(32):
            x = [tuple(rng.randint(-7, 7) for _ in range(4)) for j in range(2*length)]
            p, q, w = 1, 0, seed
            for j, y in enumerate(x):
                a, b, c, d = y
                p, q = (p+q)*(a*a+b*b), (p+(1+j % 2)*q)*(c*c+d*d)
                if j % 2:
                    w = step(six(x[j-1], y), w)
                    assert norm(w) == p+q
                    count += 1
    print("full-pair prefix norms", count)


def prefixes():
    # All prefix lengths are measured in whole pairs of sites.
    x = (0, 0, 1, 0)
    v = six(x, x)
    assert v == (1, 0, 0, 0, 1, 0)
    lengths = (1, 9, 17, 25)
    outputs = {}
    t = 3
    for p in product(lengths, repeat=t):
        w = seed
        for _ in range(sum(p)):
            w = step(v, w)
        # Divide by 2^((sum(p)-t)/2), leaving a common sqrt(2)^t.
        scale = 2**((sum(p)-t)//2)
        assert all(x % scale == 0 for x in w)
        outputs[p] = tuple(x//scale for x in w)
    assert len(set(outputs.values())) == 1
    assert norm(next(iter(outputs.values()))) == 2**t
    seen = {}
    for a, b in product(outputs, repeat=2):
        key = tuple(tuple(sorted((i, j))) for i, j in zip(a, b))
        if a != b:
            seen[key] = seen.get(key, 0)+1
    assert all(count == prod(1+(i != j) for i, j in key) for key, count in seen.items())
    q = len(lengths)
    assert len(seen) == comb(q+1, 2)**t-q**t
    print("all mixed prefix classes exceptional", len(seen))


if __name__ == "__main__":
    replay()
    prefixes()
