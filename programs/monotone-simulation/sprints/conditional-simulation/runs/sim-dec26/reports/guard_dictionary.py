"""Finite control for the guard dictionary estimate before conditioning."""

from itertools import combinations


def replay():
    count = 0
    for v in range(2, 7):
        edges = list(combinations(range(v), 2))
        n = len(edges)
        internal = [sum(1 << i for i, (a, b) in enumerate(edges)
                        if core >> a & core >> b & 1)
                    for core in range(1 << v)]
        for term in range(1, 1 << n):
            used = m = 0
            for i, (a, b) in enumerate(edges):
                pair = (1 << a) | (1 << b)
                if term >> i & 1 and not used & pair:
                    used |= pair
                    m += 1
            # Conditional on a core, each required exterior edge survives
            # independently with probability 2/3. Clear the common denominator.
            numer = sum(2 ** ((term & ~s).bit_count()) *
                        3 ** ((term & s).bit_count()) for s in internal)
            denom = (1 << v) * 3 ** term.bit_count()
            assert term.bit_count() <= 2 * v * m
            assert numer * 4 ** m <= denom * 3 ** m
            count += 1
    print("nonempty edge sets", count)


if __name__ == "__main__":
    replay()
