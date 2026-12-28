"""Independent controls using small arithmetic parameters and unrestricted frames."""
from itertools import product
from math import isqrt
from cover import Cover, Profile, framed, shape, polynomial, sums


def parse(j):
    word = bin(j)[3:]
    for _ in range(2):
        m = word.find("0")
        if m < 0 or len(word) < 2*m+1:
            return False
        word = word[2*m+1:]
    return not word.strip("1")


def syntax():
    for n in range(1, 17):
        actual = sorted(framed(n))
        assert actual == [j for j in range(1, 1 << n) if parse(j)]
    for n, s in product(range(3, 9), range(4)):
        terms = [polynomial(j+2, 2, 21) for j in range(1, 1 << n) if parse(j)]
        assert sorted(sums(n, 2, 21, s, 10**25)) == sorted(
            sum(xs) for xs in product(terms, repeat=s))
    for a in range(3):
        values = {w*(w+a) for w in range(1, 101)}
        assert all(shape(i, a) == (i in values) for i in range(-3, 10001))
    print("syntax", (1 << 17)-2-16, "indices, ordered sums", 6*4, "shapes", 3*10004)


def ledger():
    count = two = 0
    for c in (5, 7):
        L = 4*c+1
        for x, h in product(range(1-c, c), range(c)):
            D = c-1+x
            by_residue = [set() for _ in range(L)]
            for i in range(-2, 4):
                v = h-c*i
                for s, a in product(range(4*c+1), range(3)):
                    T = 2*v+s+1
                    if T < 1:
                        continue
                    # At T=2 one isolate would leave exactly one uncovered nonisolate.
                    best = min(v+s+1+c-1+(a == 2)-(z == 1)
                               for z in range(1, T+1) if T-z != 1)
                    count += 1
                    two += T == 2
                    if best <= D:
                        for w in range(L):
                            by_residue[(s+w*(w+a)-i) % L].add((i, s, a))
            for r, result in enumerate(by_residue):
                p = Profile(c, 2, L, x, h, r)
                assert p.g == L and set(p.compatible()) == result
    print("rectangle ledger tuples", count, "two leftovers", two)


def mixed():
    X = 1 << 21
    test = Cover(5, 2, 21, 3, 0, 5, X)
    got = {j for j, _ in test.mixed_points() if j % test.g == 5}
    expected = set()
    terms = [polynomial(i+2, 2, 21) for i in range(1, 1 << test.pure.n) if parse(i)]
    used = set()
    for s in range(4):
        for pieces in product(terms, repeat=s):
            z = sum(pieces)
            if z > 2*X:
                continue
            for a in range(3):
                if s+(a == 2)+(s == 1) > 3:
                    continue
                for w in range(1, isqrt(2*X)+1):
                    m = z+w*(w+a)
                    if X <= m < 2*X and m % 21 == 5:
                        used.add(s)
                        expected.add(m)
    assert 3 in used and expected == got
    # Force a real cold mixed query without a possible pure count or orbit.
    L = 65537
    mass = polynomial(6, 2, L)
    value = mass+252**2
    mid = Cover(5, 2, L, 3, 0, value % L, 1 << (value.bit_length()-1))
    assert mid.q == -1 and (0, 1, 0) in mid.mixed and mid.contains(value)
    # A compatible s=P count invalidates the promise.
    try:
        Cover(5, 2, 21, 4, 4, 5, X)
    except ValueError as err:
        assert "sparse" in str(err)
    else:
        raise AssertionError("out-of-scope progression accepted")
    print("mixed points", len(got), "including s=P-1, cold mixed query and guard")


def membership():
    total = 0
    for x, h, r in [(-4, 0, 1), (0, 0, 2), (3, 0, 5), (2, 1, 4), (1, 4, 5)]:
        for order, X in product([False, True], [1, 8, 512, 4096]):
            test = Cover(5, 2, 21, x, h, r, X, order)
            pairs = list(test.intervals())
            assert all(X <= l <= b < 2*X for l, b in pairs)
            assert all(a+1 < b for (_, a), (b, _) in zip(pairs, pairs[1:]))
            values = {v for l, u in pairs for v in range(l, u+1)}
            for n in range(X-1, 2*X+1):
                assert test.contains(n) == (n in values)
                total += 1
    # A rectangle with no true summand can also be checked directly.
    for order in (False, True):
        test = Cover(5, 2, 65537, 0, 0, 252**2, 1 << (19 if order else 15), order)
        assert test.q == -1 and test.mixed and all(s == 0 for _, s, _ in test.mixed)
        target = 252**2*(10 if order else 1)
        assert test.contains(target) and (target, target) in list(test.intervals())
    print("direct vs sorted membership", total, "and two bare-square examples")


if __name__ == "__main__":
    syntax()
    ledger()
    mixed()
    membership()
