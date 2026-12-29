"""Small controls for local periods, component shifts and parity consistency."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random

from visible import dim, span


def periods(words):
    return {delta for delta in {x ^ next(iter(words)) for x in words}
            if all(x ^ delta in words for x in words)}


def subfamily(groups, arity):
    image = {0}
    for group in groups:
        image = {x ^ y for x in image for y in group}
    w = periods(image)
    assert span(w) == w
    active = [g for g in groups if not g <= w]
    for t in range(1, len(active)+1):
        for sub in combinations(active, t):
            assert dim(span(w.union(*sub))) - dim(w) > t
    d = arity - dim(w)
    assert len(active) <= max(0, d-1)
    if arity <= 3:
        forms = {i for i in range(1 << arity)
                 if all((i & x).bit_count() % 2 == 0 for x in w)}
        small = span(i for i in forms if i.bit_count() <= 2)
        assert small == forms or forms == {0, 7}
    return d, len(active)


def products():
    ranges = [{0} | {i+1 for i in range(7) if (mask >> i) & 1} for mask in range(128)]
    stats = Counter(subfamily(t, 3) for t in combinations_with_replacement(ranges, 3))
    rng = Random(111)
    for _ in range(1024):
        choices = [{0} | {rng.randrange(32) for _ in range(rng.randrange(1, 6))}
                   for _ in range(5)]
        subfamily(choices, 5)
    # The two groups both contribute before selecting the class.
    full = {i ^ j for i, j in product(range(2), repeat=2)}
    selected = {i ^ j for i, j in product(range(2), repeat=2) if i == j}
    assert periods(full) == {0, 1} and periods(selected) == {0}
    print("triples of normalized ranges", sum(stats.values()), sorted(stats.items()),
          "five-pin samples", 1024)


def translate():
    # Three separate components, four vertices each. All pairs within one
    # component are tested along with one extra parity on the three roots.
    roots = (0, 4, 8)
    pairs = [(i, j) for start in roots for i, j in combinations(range(start, start+4), 2)]

    def observed(a):
        return [a[i] ^ a[j] for i, j in pairs] + [a[0] ^ a[4] ^ a[8]]

    # Independent two-bit groups. Common shifts include nonlinear functions.
    errors = 0
    for groups in product(range(4), repeat=4):
        masks = [sum((x == j) for x in groups) & 1 for j in range(3)]
        local = [(groups[i % 4] >> ((i//4) % 2)) & 1 for i in range(12)]
        actual = [v ^ masks[i//4] for i, v in enumerate(local)]
        common = masks[0] ^ masks[1] ^ masks[2]
        restored = [v ^ (common if i < 4 else 0) for i, v in enumerate(local)]
        assert observed(actual) == observed(restored)
        assert observed(actual)[:-1] == observed(local)[:-1]
        errors += observed(actual) != observed(local)
    assert errors > 0
    print("component translations", 4**4, "wrong if common bit omitted", errors)


def cycle():
    for n in (4, 8, 12):
        realizable = set()
        for w in product(range(2), repeat=n-1):
            pins = (0,) + w
            realizable.add(tuple(pins[j] ^ pins[(j+1) % n] for j in range(n)))
        passing = {w for w in product(range(2), repeat=n) if sum(w) % 2 == 0}
        assert realizable == passing
        assert (0,)*(n-1)+(1,) not in realizable
        print("cycle", n, "realizable", len(passing), "extra if omitted", 2**n-len(passing))


if __name__ == "__main__":
    products()
    translate()
    cycle()
