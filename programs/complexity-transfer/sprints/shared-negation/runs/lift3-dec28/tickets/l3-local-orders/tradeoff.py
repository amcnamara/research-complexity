"""Finite controls for the permissions, matching and two escapes."""

from fractions import Fraction
from itertools import product
from math import prod

STATES = list(product((0, 1), repeat=2))
START = (0, 1)


def transition(state, bit, last):
    p, u = state
    a = u & bit
    return (p ^ a, 1) if last else (p, a)


def path(bits, d):
    # Enumerate every coefficient subset with matching input marginals,
    # including non-unit choices. Four labels, one tuple per predecessor.
    req = {START}
    literal_positions = []
    counts = []
    for pos, bit in enumerate(bits):
        last = (pos+1) % d == 0
        choices = [(s, transition(s, bit, last)) for s in STATES]
        assert len(set(choices)) == 4
        counts.append(len(choices))
        rails = tuple(int((START, transition(START, i, last)) in choices)
                      for i in range(2))
        assert rails == (1-bit, bit)
        literal_positions.append(rails)
        matches = []
        for mask in product((0, 1), repeat=len(choices)):
            incoming, outgoing = set(), set()
            for b, (x, y) in zip(mask, choices):
                if b:
                    incoming ^= {x}
                    outgoing ^= {y}
            if incoming == req:
                matches.append(outgoing)
        assert len(matches) == 1 and len(matches[0]) == 1
        req = matches[0]
    assert sum(counts) == 4*len(bits)
    values = tuple(prod(bits[j:j+d]) for j in range(0, len(bits), d))
    assert (req == {START}) == (sum(values) % 2 == 0)
    for j, v in enumerate(values):
        rails = literal_positions[j*d:(j+1)*d]
        assert (any(r[0] for r in rails), all(r[1] for r in rails)) == (1-v, v)
    return values


def clip(a, cut, bit):
    return int(a > cut or a == cut and bit)


def parity(xs):
    if len(xs) == 1:
        return xs[0], 1-xs[0], 1
    s = len(xs)//2
    p, a, f = parity(xs[:s])
    q, b, g = parity(xs[s:])
    return (p & b) | (q & a), (a & b) | (p & q), 2*(f+g)


def escape(xs, ys, h, g):
    n = 1 << (len(xs)-1).bit_length()
    x, y = (s+(0,)*(n-len(s)) for s in (xs, ys))
    for _ in range(h):
        j = len(x)//2
        a, b = sum(x[:j]) % 2, sum(y[:j]) % 2
        left = clip(17, 17, a), clip(17+g, 17, b)
        right = clip(17, 17+g, a), clip(17+g, 17+g, b)
        assert left == (a, 1) and right == (0, b)
        if left[0] == right[1]:
            x, y = x[j:], y[j:]
        else:
            x, y = x[:j], y[:j]
    a, b, f = parity(x)
    c, d, t = parity(y)
    assert (a > c or b > d) and f == t and (4**h)*f == n*n


def threshold_search(xs, ys):
    lo, hi = 0, len(xs)
    while lo < hi:
        a = (lo+hi+1)//2
        v = [(int(sum(s) >= a), int(sum(1-z for z in s) >= len(xs)-a+1))
             for s in (xs, ys)]
        (p, q), (r, t) = v
        if p != r:
            assert p > r or q > t
            return
        if p:
            lo = a
        else:
            hi = a-1
    raise AssertionError("two parity classes reached the same count")


def exposures():
    # Uniform arrays conditioned on opposite signs. Count the common mass
    # for each exposed half, and for both at once.
    ans = {}
    d, n = 2, 6
    for rows in (range(3), range(3, 6), range(n)):
        maps = [{}, {}]
        for z in product((0, 1), repeat=n*d):
            sign = sum(prod(z[i*d:(i+1)*d]) for i in range(n)) % 2
            t = tuple(z[d*i+j] for i in rows for j in range(d))
            maps[sign][t] = maps[sign].get(t, 0)+1
        totals = [sum(p.values()) for p in maps]
        def mass(s, a):
            return Fraction(maps[s].get(a, 0), totals[s])
        matched = sum(min(mass(0, a), mass(1, a)) for a in maps[0])
        if len(rows) == 3:
            bias = Fraction(1, 2)**3
            for a in maps[0]:
                sign = (-1)**sum(prod(a[i:i+d]) for i in range(0, len(a), d))
                for s in range(2):
                    v = (-1)**s
                    assert mass(s, a)*2**len(a) == (1+v*sign*bias)/(1+v*bias**2)
            assert matched == 1-bias/(1+bias**2)
        else:
            assert not matched
        ans[tuple(rows)] = matched
    return ans


def joint():
    # Two pieces with two data rows each, one hidden failure. Enumerate
    # every positive and every allowed negative, irrespective of coupling.
    words = [path(z, 2) for z in product((0, 1), repeat=4)]
    pools = [[], []]
    for a, b in product(words, repeat=2):
        fails = sum(a) % 2 + sum(b) % 2
        if fails < 2:
            pools[fails].append(a+b)
    attempts = 0
    for x, y in product(*pools):
        threshold_search(x, y)
        for g, h in product((1, 2, 5), range(3)):
            escape(x, y, h, g)
            attempts += 1
    # Non-power-of-two padding, and unequal numbers of rounds on tests.
    for x, y in product(product((0, 1), repeat=5), repeat=2):
        if sum(x) % 2 == 0 and sum(y) % 2 == 1:
            threshold_search(x, y)
            for h in range(4):
                escape(x, y, h, 1)
                attempts += 1
    return list(map(len, pools)), attempts


if __name__ == "__main__":
    checked = 0
    for n, d in ((2, 2), (2, 3), (3, 3), (2, 4)):
        for z in product((0, 1), repeat=n*d):
            path(z, d)
            checked += 1
    print(checked, "deterministic permission words")
    print("joint pool sizes and halving controls", joint())
    print("matched exposures", exposures())
