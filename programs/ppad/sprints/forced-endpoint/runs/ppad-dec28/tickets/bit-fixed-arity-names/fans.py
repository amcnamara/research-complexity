"""Finite counting checks for the two replacements and copying a witness."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def parts(e, full=False):
    for size in range(len(e)+int(full)):
        for c in combinations(sorted(e), size):
            yield frozenset(c)


def minimal(f):
    return {e for e in f if not any(c < e for c in f)}


def counts(f, r):
    return Counter(c for e in f if len(e) == r for c in parts(e))


def main():
    m = 3
    h = 3
    strings = [frozenset(enumerate(y)) for y in product(range(m), repeat=6)]
    original = {frozenset(((0, 0), (i, a), (j, b))) for i, j in combinations(range(1, 6), 2)
                for a, b in product(range(2), repeat=2)}
    original.update([frozenset({(0, 1), (1, 2), (2, 1)}),
                     frozenset({(3, 0), (4, 2), (5, 0)}),
                     frozenset({(1, 1), (4, 1)}), frozenset({(2, 0), (3, 1)})])

    def passes(y, family):
        return all(not e <= y for e in family)

    def mass(f):
        return sum(Fraction(1, m**len(e)) for e in f)

    f = set(original)
    charged = set()
    steps = 0
    for r in range(h, 0, -1):
        while True:
            above = [c for c, num in counts(f, r).items() if num >= (2*m)**(r-len(c))]
            if not above:
                break
            c = min(above, key=lambda a: (-len(a), sorted(a)))
            assert c
            link = {e-c for e in f if c < e and len(e) == r}
            assert all(num < (2*m)**(r-len(c)-len(b))
                       for b, num in counts(link, r-len(c)).items() if b)
            charged.update(y for y in strings if passes(y, link))
            f = minimal(f | {c})
            steps += 1
    assert all(not passes(y, f) or passes(y, original) for y in strings)
    assert all(y in charged or not passes(y, original) or passes(y, f) for y in strings)
    print("fan replacements, covered exceptions", steps, len(charged))
    assert 0 < len(charged) < len(strings) and steps
    assert all(num < (2*m)**(r-len(c)) for r in range(1, h+1) for c, num in counts(f, r).items())

    totals = promoted = witnesses = 0
    for y in strings:
        if not passes(y, f):
            continue
        witnesses += 1
        # Small example tolerances chosen to exercise both types of promotion.
        work = minimal({e-y for e in f})
        assert frozenset() not in work
        partial = sum(Fraction(1, m**(len(e)-len(s))) for e in f for s in parts(e, True) if s <= y)
        assert mass(work) <= partial
        for r in (3, 2):
            t = Fraction(1, 2)
            while True:
                choices = [c for c, num in counts(work, r).items() if c and num > t*m**(r-len(c))]
                if not choices:
                    break
                c = min(choices, key=lambda a: (-len(a), sorted(a)))
                removed = {e for e in work if c <= e}
                assert mass(removed) > t*mass([c])
                work = minimal(work | {c})
                promoted += 1
        assert all(not y & e for e in work)
        assert all(any(g <= e for g in work) for e in f)
        # Verify the squared-link bound using integer scaling by m^(2h).
        weight = Counter()
        for r in (2, 3):
            for c, n in counts(work, r).items():
                if c:
                    weight[c] += n*m**(h-r+len(c))
        lhs = sum(v*v//(m**len(c)) for c, v in weight.items())
        rhs = sum(h*2**len(e)*m**(2*h-len(e))//2 for e in work if len(e) >= 2)
        assert lhs <= rhs
        for x in strings:
            if passes(x, work):
                # Every coordinate-wise mixture with y must pass the original
                # constraints. The union contains all literals of every mixture.
                assert passes(x | y, original)
                totals += 1
    print("surviving witnesses, new promotions, checked pairs", witnesses, promoted, totals)
    assert promoted and totals


if __name__ == "__main__":
    main()
