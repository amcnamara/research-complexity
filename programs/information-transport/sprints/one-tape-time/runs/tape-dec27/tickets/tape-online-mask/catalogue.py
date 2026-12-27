"""Finite state-class and output-length checks. No decision is simulated."""
from itertools import combinations_with_replacement
from math import comb

from rank import dim


def classes():
    trials = 0
    for k in range(1, 5):
        n = 1 << k
        # Signs of distinct binary linear forms on a common continuation.
        # An affine offset may complement any row without affecting the
        # degree, number of distinct response columns or count lower bound.
        cols = [sum(((x & z).bit_count() & 1) << x for x in range(n))
                for z in range(n)]
        for mask in range(1, 1 << n):
            rows = [x for x in range(n) if mask & (1 << x)]
            s = len(rows)
            count = 1 << dim(rows)
            patterns = {word & mask for word in cols}
            assert len(patterns) == count >= s
            for flip in (0, mask):
                total = sum((p ^ flip).bit_count() for p in patterns)
                assert 2*total >= (s-1)*count >= (s-1)*s
            trials += 1
    print(trials, "nonempty classes")


def cursor():
    trials = 0
    for size in range(8):
        for c in range(7):
            choices = set()
            for cuts in combinations_with_replacement(range(size+1), c):
                bounds = (0,) + cuts + (size,)
                slices = tuple(zip(bounds, bounds[1:]))
                assert tuple(i for a, b in slices for i in range(a, b)) == tuple(range(size))
                choices.add(slices)
                trials += 1
            assert len(choices) == comb(size+c, c)
    first = ("0", "1", "0", "1")
    other = ("", "0", "10", "1")
    assert "".join(first) == "".join(other) == "0101"
    assert sum(map(len, first[::2])) == sum(map(len, other[::2])) == 2
    assert "".join((first if i%2 == 0 else other)[i] for i in range(4)) == "0001"
    print(trials, "cursor vectors and the four-visit example")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    classes()
    cursor()
