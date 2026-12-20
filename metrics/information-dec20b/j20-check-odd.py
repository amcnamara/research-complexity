"""Independent exact tests for repeated substitutions and ordered odd extraction."""
from collections import defaultdict
from functools import cache, reduce
from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def location():
    def middle(sample):
        return sum(sorted(sample)[2:6], F(0))/4

    checked = 0
    for flips in product((-1, 1), repeat=8):
        raw = [sign*x for sign, x in zip(flips, [10**100, 2, 0, 0, 1, 1, 2, 3])]
        clipped = [max(-5, min(5, x)) for x in raw]
        target = [0, 0, 0, 0, 1, 1, 1, 1]
        radius = F(1, 2**70)
        diffs = [23-x+sign*radius for x, sign in zip(raw, flips)]
        assert middle(raw) == middle(clipped)
        estimate = middle(diffs)+middle(target)
        cdf = sum(abs(sum(v <= x for v in clipped)-sum(v <= x for v in target))
                  for x in range(-5, 5))
        assert abs(estimate-23) <= radius+F(cdf, 4)
        checked += 1
    print(checked, "trimmed predictions with ties and remote outliers")


def repeat():
    # J is total count, x is displayed bit. Physical moves update both.
    tested = 0
    for degree in range(1, 9):
        for ops in product("RV", repeat=degree+1):
            values = {(j, x): j**degree for j in range(-10, 11) for x in range(2)}
            for depth, op in enumerate(ops, 1):
                values = {(j, x): (values[j+1-x, 1] - values[j-x, 0] if op == "R"
                                   else values[j, 1] - values[j, 0])
                          for j in range(-10+depth, 11-depth) for x in range(2)}
            assert not any(values.values())
            tested += 1
    # Cost two can survive revisiting the same bit.
    delta = lambda j, x: (j+1-x)**2 - (j-x)**2
    assert delta(7, 1)-delta(7, 0) == -2
    print(tested, "zero words revisiting one bit, nonzero second difference")


def partitions(mask):
    if not mask:
        yield ()
        return
    low = mask & -mask
    sub = mask
    while sub:
        if sub & low:
            for tail in partitions(mask ^ sub):
                yield (sub,) + tail
        sub = (sub-1) & mask


def algebra(d):
    # A separate formal symbol for every D_S. Words with repeated
    # and intersecting subsets are retained up to filtration weight d.
    full = 2**d-1
    order = sorted(range(1, full+1), key=lambda x: (x.bit_count(), -x))
    one = {(): 1}

    @cache
    def weight(word):
        return sum(x.bit_count() for x in word)

    def add(*terms):
        out = defaultdict(int)
        for scalar, p in terms:
            for w, v in p.items():
                out[w] += scalar*v
        return {w: v for w, v in out.items() if v}

    def mul(p, r):
        buckets = [[] for _ in range(d+1)]
        for w, v in r.items():
            buckets[weight(w)].append((w, v))
        out = defaultdict(int)
        for u, a in p.items():
            for j in range(d+1-weight(u)):
                for w, v in buckets[j]:
                    out[u+w] += a*v
        return {w: v for w, v in out.items() if v}

    def power(g, exponent):
        base = add((1, g), (-1, one))
        out, term, c = one, one, 1
        for j in range(1, d+1):
            c = c*(exponent-j+1)//j
            if not c:
                break
            term = mul(term, base)
            if not term:
                break
            out = add((1, out), (c, term))
        return out

    def chain(items):
        return reduce(mul, items, one)

    G, B = {}, {}
    for s in order:
        A = {(): 1, **{(t,): 1 for t in order if t & s == t}}
        before = chain(G[t] for t in G if t & s == t)
        G[s] = mul(power(before, -1), A)
        assert mul(before, G[s]) == A
        B[s] = add((1, G[s]), (-1, one))
        assert min(map(weight, B[s])) >= s.bit_count()
    assert mul(B[1], B[2]) != mul(B[2], B[1])
    blocks = [tuple(sorted(p, key=order.index)) for p in partitions(full)]
    top = [chain(B[s] for s in p) for p in blocks]
    assert add(*[(1, w) for w in top]) == {(full,): 1}

    @cache
    def dilation(s, t):
        return power(G[s], t**s.bit_count())

    for p, target in zip(blocks, top):
        for orientation in (-1, 1):
            # Extract degree d of the unsigned sum by forward differencing.
            terms = []
            for take in product((0, 1), repeat=len(p)):
                side = orientation*(-1)**(len(p)-sum(take))
                for n in range(d+1):
                    z = chain(dilation(s, side*n) for s, used in zip(p, take) if used)
                    terms.append(((-1)**(d-n)*comb(d, n), z))
            assert add(*terms) == add((factorial(d)*orientation, target))
    print("degree", d, "free ordered partitions", len(blocks), "both signs")
    weight.cache_clear()
    dilation.cache_clear()


if __name__ == "__main__":
    location()
    repeat()
    algebra(3)
    algebra(5)
