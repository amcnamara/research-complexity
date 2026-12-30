"""Check only the finite row distributions used in the structural comparison."""

from collections import Counter
from itertools import product


def checks(b):
    multiplicity = Counter()
    for state in product((0, 1, 2), repeat=b):
        u = sum(1 << i for i, s in enumerate(state) if s == 1)
        y = sum(1 << i for i, s in enumerate(state) if s == 2)
        if not u:
            continue
        assert u & y == 0
        for f in range(2**b):
            word = f ^ y
            assert word & u == f & u
            multiplicity[word, u] += 1
    assert sum(multiplicity.values()) == (3**b-2**b)*2**b
    for (word, u), count in multiplicity.items():
        assert count == 2**(b-u.bit_count())
        flipped = [word ^ (1 << j) for j in range(b) if u & (1 << j)]
        assert len(flipped) == len({z & u for z in flipped}) == u.bit_count()
        assert all(((word ^ z) & u).bit_count() == 1 for z in flipped)
    return len(multiplicity)


if __name__ == "__main__":
    print("Distinct (word, nonempty subset) pairs", [checks(b) for b in range(1, 8)])
