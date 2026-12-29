"""Finite checks of order, counts and switch restrictions. Standard library only."""

from itertools import combinations, permutations, product
from math import comb


def tables(m):
    for mask in range(1 << (1 << m)):
        f = {i for i in range(1 << m) if (1 << i) & mask}
        if all((i | 1 << j) in f for i in f for j in range(m)):
            yield f


def value(x, f, m, w):
    # A full signed DNF at each state, evaluated over the single chain.
    top = m + w
    states = {}
    bits = tuple(1 << j for j in range(m))
    for depth in reversed(range(min(w, m+1))):
        for deleted in combinations(bits, depth):
            clear = sum(deleted)
            live = [i for i in bits if not i & clear]
            z = x & ~clear
            pos = {i: top if x & i else 0 for i in live}
            neg = {i: ((z & ~i).bit_count() + w if depth == w-1
                       else states[clear | i]) for i in live}
            raw = max((min((pos[i] if i & term else neg[i] for i in live),
                           default=top) for term in f if not clear & term), default=0)
            states[clear] = max(z.bit_count()+depth, min(raw, z.bit_count()+w))
            assert states[clear] == z.bit_count()+depth+(w-depth)*(z in f)
    return states[0]


def chain():
    m = 3
    assignments = guards = 0
    for f, w, x in product(tables(m), range(1, 6), range(1 << m)):
        got = value(x, f, m, w)
        assert got == x.bit_count() + w*(x in f)
        for t in range(1, m+w+1):
            weight = x.bit_count()
            valid = t-w <= weight < t
            for answer in ([x in f] if valid else [False, True]):
                # No monotonicity of the off-interval answers is needed here.
                cut = weight >= t or (weight >= t-w and answer)
                assert cut == (got >= t)
                guards += 1
        # Two paths and arbitrary neutral padding. Verify every interval.
        for y in range(16):
            path = bool(y & 3 == 3 or y & 12 == 12)
            for z in range(8):
                exterior = y.bit_count()+z.bit_count()
                total = exterior + x.bit_count()
                for a in range(0, 12-w):
                    if a <= total < a+w:
                        t = a+w-exterior
                        assert 1 <= t <= m+w
                        assert (path and got >= t) == (path and x in f)
                        assignments += 1
    print("embedded words by interval", assignments, "guards", guards)
    # Retain the exact two-class geometry with p=4, d=1, r=1, g=2.
    # f uses the first column and the others are neutral.
    count = 0
    for x, y, spare in product(range(16), range(16), (0, 1)):
        if not 4 <= x.bit_count()+y.bit_count()+spare <= 5:
            continue
        path = y & 3 == 3 or y & 12 == 12
        rule = y.bit_count() >= 3 or (spare and path and y.bit_count() >= 2)
        result = bool((x & 1) and path)
        if x in (1, 14):
            assert rule == result
        if x == 2 and y == 15 and spare == 0:
            assert rule and not result
        count += (rule != result)
    print("two-class rule errors after freeing data", count)


def selector():
    calls = 0
    for p in range(1, 41):
        for w in range(1, p+3):
            for b in range(1, w+1):
                m = p//b+1
                k = (m-1).bit_length()
                for weight in range(p+1):
                    flags = [True]
                    tree = 0
                    for digit in reversed(range(k)):
                        tree += 4*len(flags)
                        bit = any(flag and weight >= ((2*j+1) << digit)*b
                                  for j, flag in enumerate(flags))
                        flags = [flag and val for flag in flags for val in (not bit, bit)]
                    assert tree == 4*((1 << k)-1)
                    assert sum(flags) == 1 and flags.index(True) == weight//b
                    cut = b*(flags.index(True)+1)
                    assert weight < cut <= weight+b
                    for sign in (0, 1):
                        assert (weight+b*sign >= cut) == bool(sign)
                        assert (weight+w*sign >= cut) == bool(sign)
                    calls += 1
    print("shared selector cases", calls)


def routings(n):
    if n == 1:
        return {(0,)}
    # Input and output switches choose a color at each pair.
    sub = routings(n//2)
    configurations = set()
    switches = list(product(range(2), repeat=n//2))
    for lower, upper, starts, ends in product(sub, sub, switches, switches):
        outputs = []
        for i in range(n):
            color = (i % 2) ^ starts[i//2]
            pair = (lower, upper)[color][i//2]
            outputs.append(2*pair+(color ^ ends[pair]))
        configurations.add(tuple(outputs))
    return configurations


def switching():
    checks = crosses = 0
    for n in (1, 2, 4):
        routes = routings(n)
        assert routes == set(permutations(range(n)))
        masks = range(1 << n)
        for pi in routes:
            def right(a):
                return sum(1 << j for i, j in enumerate(pi) if not (a >> i) & 1)

            for a, b in product(masks, repeat=2):
                y = right(b)
                routed = sum(1 << j for i, j in enumerate(pi) if (a >> i) & 1)
                hit = bool(routed & y)
                cover = (routed | y) == (1 << n)-1
                assert hit == bool(a & ~b) and cover == (b & ~a == 0)
                if a != b and a.bit_count() == b.bit_count():
                    assert hit and not cover
                    assert a.bit_count() + y.bit_count() == n
                    crosses += 1
                checks += 1
    print("routing settings times terminal vectors", checks, "opposite crosses", crosses)


def density():
    # A fixed set of unconstrained pairs. Count relations to centers in both directions.
    n = 7
    masks = range(1 << n)
    checks = 0
    for allowed in masks:
        for h in range(allowed.bit_count()+1):
            count = [0]*(1 << n)
            for center in masks:
                for flips in combinations((1 << i for i in range(n) if allowed >> i & 1), h):
                    s = sum(flips)
                    endpoint = s ^ center
                    assert endpoint.bit_count() == center.bit_count()+h-2*(s & center).bit_count()
                    count[endpoint] += 1
            assert set(count) == {comb(allowed.bit_count(), h)}
            checks += sum(count)
    print("center and mask relations", checks)


if __name__ == "__main__":
    chain()
    selector()
    switching()
    density()
