"""Nested sign tests in corners.md on even and odd item counts."""
from itertools import combinations, product


def g(t):
    return (t-1)*(t-2)//2


def subs(a):
    for n in range(len(a)+1):
        for b in combinations(a, n):
            yield frozenset(b)


def check(r):
    m, k = r-2, 3*r
    X = list(range(m))
    A = list(range(m, 2*m))
    Y, w, bar = 2*m, 2*m+1, 2*m+2
    fill = list(range(bar+1, k))
    pairs = [frozenset(p) for p in zip(X[::2], X[1::2])]
    spare = frozenset(X[2*len(pairs):])

    def pad(a):
        mask = frozenset(a).union(fill[:r-len(a)])
        assert len(mask) == r
        return mask

    def readings(mask):
        def bit(i):
            return int(i in mask)
        out = []
        for s in (0, 1):
            hs = [bit(w)-bit(bar)] + [(1-2*s)*bit(j) for j in X]
            for i in A:
                h = bit(i)+(1-s)*bit(Y)+s*sum(map(bit, X))+bit(bar)
                out += [g(h)] + [g(h+z)-g(h) for z in hs]
            out += [u*v for u, v in combinations(hs, 2)]
        return out + [k*bit(j)*(2*bit(v)-1) for j in X for v in range(k)]

    def tight(a):
        # All items are free and exactly one of the two spare bits is on.
        low = len(a & {A[0], Y}) + int({w, bar} <= a)
        high = len(a & {A[0], Y}) + int(bool(a & {w, bar})) + len(a & set(X))
        return 1 <= low <= high <= 2

    initial = [pad({j, Y}) for j in X]
    assert all(map(tight, initial))
    size = len(readings(initial[0]))
    base = 2*k*k+1

    def step(values, mask):
        terms = readings(mask)
        assert max(map(abs, terms)) < base-1
        new = [base*a+b for a, b in zip(values, terms, strict=True)]
        assert all(x*y > 0 or x == 0 for x, y in zip(values, new, strict=True))
        return new

    values, total = [0]*size, 0
    for a in initial:
        values, total = step(values, a), base*total+1
    # Fillers do not change (1). Every tagged term already has strict sign.
    first = [pad(a) for a in subs(range(bar+1)) if len(a) <= r and tight(a)]
    for a in first:
        values, total = step(values, a), base*total+1
    assert values[:m+2] == [0]*(m+2)
    mixed = m*(m+2)
    assert values[mixed:mixed+m*(m+1)//2] == [0]*(m*(m+1)//2)
    free = values.count(0)
    assert free >= 1+(m+1)*(m+2)//2
    vanished = [not any(seq) for seq in zip(*map(readings, first), strict=True)]
    assert vanished == [z == 0 for z in values]

    # Complementary pairs and the spare fixed at its base value.
    tests = {pad({bar})}
    for p in pairs:
        for extra in (set(), spare):
            tests.add(pad(p | extra))
            tests.add(pad(p | extra | {bar}))
            for q in pairs:
                tests.add(pad(p | q | extra))
    if spare:
        tests.add(pad(spare | {bar}))
    tests = sorted(tests, key=lambda a: sorted(a))
    for a in tests:
        values, total = step(values, a), base*total+1
    assert all(values)
    corner = [int(z > 0) for z in values]
    words = []
    for choices in product((0, 1), repeat=len(pairs)):
        word = {A[0], Y, bar} | {sorted(p)[c] for p, c in zip(pairs, choices, strict=True)}
        assert all(g(len(word & a)) == 0 for a in initial+first+tests)
        words.append(word)

    entries = 0
    for J in subs(X[:2*len(pairs):2]):
        a = pad(J)
        final = step(values, a)
        assert all(final) and [int(z > 0) for z in final] == corner
        # A common denominator base*total+1. The final pure test has
        # numerator one. Check both the old and the fresh column terms.
        for word in words:
            deficit = sum(max(z, 0)-z*c for z, c in zip(final, corner, strict=True))
            assert deficit == 0 and g(len(word & a)) == g(len(word & J))
            entries += 1
    return size, len(first), free, len(tests), entries


if __name__ == "__main__":
    for size in (6, 7, 8):
        print(size, check(size))
