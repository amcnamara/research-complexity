"""Small exact checks for the two location orders and the copy argument."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def pairs(labels):
    return combinations(sorted(labels), 2)


def multiplier(r):
    def diff(m):
        seen = {}
        for i in range(m + 1):
            k = 2**i % m
            if k in seen:
                return 2**i, 2**seen[k]
            seen[k] = i
        raise AssertionError
    a, b = diff(r)
    c, d = diff(r - 1)
    return a*c+b*d, a*d+b*c


def padding(r, R, fields):
    plus, minus = multiplier(r)
    E = plus-minus
    assert E % (r*(r-1)) == 0 and E > 0
    old, pads = range(3*r), range(3*r, 2*r+R)
    result = {e: (0, 0) for e in pairs(range(3*R))}
    for e, (a, b) in fields.items():
        result[e] = plus*a+minus*b, plus*b+minus*a
    for side in (0, 1):
        totals = [0]*(3*R)
        for (i, j), ab in fields.items():
            totals[i] += ab[side]
            totals[j] += ab[side]
        mass = E//(r*(r-1))*sum(totals)
        for e in pairs(pads):
            result[e] = (mass, 0) if side == 0 else (result[e][0], mass)
        for e in product(old, pads):
            z = E//(r-1)*totals[e[0]]
            result[e] = (z, 0) if side == 0 else (result[e][0], z)
    assert len(set(result[e] for e in pairs(old))) == len(set(fields.values()))
    return result


def decode(fields):
    return {e: a-b for e, (a, b) in fields.items()}


def reading(r, arr, subset, s=0, t=1):
    # Homogeneous word reading times r(r-1).
    m = 2*sum(arr.values())
    h = r*sum(w*((i in subset)+(j in subset)) for (i, j), w in arr.items())
    z = r*(r-1)*sum(arr[e] for e in pairs(subset))
    return z+(s-t)*h+t*(1-s)*m


def test_words():
    r, R = 3, 9
    old, pads = range(9), range(9, 15)
    pin = 15
    extra = set(pairs(range(pin, pin+R)))
    plus, minus = multiplier(r)
    E = plus-minus
    rng = Random(311)
    zero = {e: (3, 3) for e in pairs(old)}
    mask = {e: (3+int(e[1] < r), 3) for e in pairs(old)}
    bad = dict(zero)
    bad[1, 2] = (4, 3)
    signed = {e: (rng.randrange(8), rng.randrange(8)) for e in pairs(old)}
    readings = dict.fromkeys((-1, 0, 1), 0)
    for fields in [zero, mask, bad, signed]:
        top = padding(r, R, fields)
        before, after = decode(fields), decode(top)
        for e in extra:
            assert top[e] == (0, 0)
            after[e] += 73
        for e in pairs(old):
            assert after[e] == E*before[e]
        for sub in range(512):
            labels = {i for i in old if sub >> i & 1}
            for s, t in product(range(2), repeat=2):
                val = reading(r, before, labels, s, t)
                lifted = labels | set(pads[:1+s-t]) | {pin}
                assert reading(R, after, lifted)*r*(r-1) == E*R*(R-1)*val
                readings[(val > 0)-(val < 0)] += 1
    assert all(readings.values())
    return readings


def test_windows():
    cases = 0
    for w in range(2, 10):
        codes = []
        for z in range(2**w):
            block = (1,)+tuple(map(int, f"{z:0{w}b}"))
            binary = block*3
            gray = (1,)+tuple(int(p == q) for p, q in zip(binary, binary[1:]))
            codes.append((binary, gray))
        for length in range(1, w+1):
            for start in range(w+2):
                plain = {b[start:start+length] for b, _ in codes}
                gray = {g[start:start+length] for _, g in codes}
                assert len(gray) == 2**(length-int(start == 0))
                assert len(plain) >= 2**(length-1)
                cases += 2
    # Every order of raw bits amounts to a subset of the matched pairs.
    for length in range(1, 7):
        for selected in combinations(range(12), length):
            copies = {tuple((z >> (i//2)) & 1 for i in selected) for z in range(64)}
            assert len(copies) >= 2**((length+1)//2)
            cases += 1
    return cases


def test_prefix():
    count = 0
    for length in range(1, 11):
        for differences in product((0, 1), repeat=length):
            g = tuple(x ^ y for x, y in zip(differences, (0,)+differences))
            for start in range(length):
                paid = sum(g[i]+(differences[i-1] if i else 0)-differences[i]
                           for i in range(start+1))
                assert paid == sum(g[:start+1])-differences[start] >= 0
                for end in range(start+1, length+1):
                    tab = differences[start]+sum(g[start+1:end])
                    assert bool(tab) == any(differences[start:end])
                    assert paid+tab+sum(g[end:]) == sum(g)
                    count += 1
    return count


def test_repair():
    count = 0
    for e in (Q(1), Q(1, 2**173)):
        for h in range(1, 5):
            eta = e/(2*h)
            for coeff in product((-1, Q(1, 2), 1), repeat=h):
                for signs in product((-1, 0, 1), repeat=h):
                    row = [s*eta for s in signs]
                    error = sum(x*y for x, y in zip(coeff, row))
                    terms = [Q(1+b*x, 2)*(eta-b*y)
                             for x, y in zip(coeff, row) for b in (-1, 1)]
                    assert min(terms) >= 0
                    assert (9-e+error)+sum(terms) == 9-e/2
                    count += 1
    return count


if __name__ == "__main__":
    print("Scaled word readings by sign", test_words())
    print("Raw, binary and Gray windows", test_windows())
    print("Binary prefix cases", test_prefix())
    print("Exact repairs", test_repair())
