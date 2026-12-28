"""Check an unchanged rank-window recursion with a shared monotone offset."""
from functools import cache
from itertools import combinations, product
from fractions import Fraction


def rank(a):
    return 1 if a == 3 else 0  # masks for subsets of F_2


@cache
def window(lists, width, start, offset):
    # Test equality of two coordinates. A nonempty binary list is its hull.
    score = sum(map(rank, lists)) + offset
    if not all(lists) or score < start:
        return False
    if score >= start + width:
        return True
    # Inconsistent exactly when the two lists are opposite singletons.
    # With both signs available, forbid each opposite pair of singletons
    # via an OR of four literals. Replace negative literals by one child.
    for a, b in [(1, 2), (2, 1)]:
        if not (lists[0] & b or lists[1] & a
                or window((lists[0] & b, lists[1]), width-1, start, offset)
                or window((lists[0], lists[1] & a), width-1, start, offset)):
            return False
    return True


def checks():
    total = 0
    for lists in product(range(4), repeat=2):
        for offset, width, start in product(range(15), range(5), range(17)):
            score = sum(map(rank, lists)) + offset
            answer = bool(lists[0] & lists[1])
            expected = (all(lists) and score >= start and
                        (score >= start + width or answer))
            assert window(lists, width, start, offset) == expected
            total += 1
    return total


def spacing():
    # Every partition into a triple and its complement in a six-port word.
    top = (1 << 6) - 1
    triples = [sum(1 << i for i in t) for t in combinations(range(6), 3)]
    cases = 0
    for sets in combinations(triples, 3):
        tags = list(sets) + [top ^ a for a in sets]
        for h in (4, 7, 8, 11, 17):
            def adjusted(z):
                return z.bit_count() + h * sum(z & a == a for a in tags)
            for x in range(top+1):
                for a in tags:
                    if x & a != a:
                        continue
                    for y in range(top+1):
                        if x == y or x & y != y or (x ^ y) & ~a:
                            continue
                        r, t = adjusted(x), adjusted(y)
                        for width in (4, 7):
                            assert r//width - t//width >= h//width
                        cases += 1
    return cases


if __name__ == "__main__":
    assert Fraction(9, 160000) + Fraction(1, 2**20) < Fraction(4, 2**16)
    assert Fraction(1, 19200) + Fraction(1, 2**20) < Fraction(7, 2**17)
    print(checks(), "offset windows")
    print(spacing(), "overlapping tag changes")
