"""Small exhaustive checks of the seed recursion independent of graph expansion."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from moments import translation, words


def spectrum(width, degree):
    counts = Counter(translation(width, degree, i) for i in range(1 << (2*degree)))
    largest = max(abs(sum((-1)**((m & k).bit_count()) * n for m, n in counts.items()))
                  for k in range(1, 1 << width))
    actual = Q(largest, counts.total())
    assert actual <= Q(width, 1 << degree)
    return actual


def expectation(law, n, test):
    count = sum(mult*sum(test(x, seq) for x in range(n)) for seq, mult in law.items())
    return Q(count, n*law.total())


def track(x, seq):
    initial = x
    for v in seq:
        x ^= v
    return x == initial


def observe(x, seq):
    count = 0
    for i, v in enumerate(seq, 1):
        x = (2*x+i+v) % 5
        # Three-state memory. The update can merge states.
        count = min(2, count+int(x < 2))
    return count == 2 and x % 2 == 1


def exhaustive():
    layers = ((1, 2), (5, 4))
    low, high = (spectrum(*params) for params in layers)
    assert low == 0 and high <= Q(5, 16)
    compressed = Counter(tuple(words(layers, i)) for i in range(8192))
    uniform = Counter(product((0, 1), repeat=4))
    assert compressed != Counter({seq: 512 for seq in uniform})
    for start in (0, 2):
        counts = Counter()
        for seq, mult in compressed.items():
            counts[seq[start:start+2]] += mult
        assert len(counts) == 4 and set(counts.values()) == {2048}

    for points, states, test in ((2, 2, track), (5, 3, observe)):
        a = expectation(uniform, points, test)
        b = expectation(compressed, points, test)
        bound = states*(2*low+high)
        assert abs(a-b) <= bound < 1
        if test is track:
            assert b-a == Q(1, 32)
        print(f"{test.__name__}: independent {a}, compressed {b}, allowed loss {bound}")


def erase():
    # Replace the large state by the entire left seed. The second move xors
    # the right seed. Accept iff the result belongs to the translation support.
    width, degree = 21, 8
    independent_upper = Q(1 << (2*degree), 1 << width)
    compressed = 1
    assert compressed-independent_upper > Q(width, 1 << degree)
    print("Without permutations, one-cut loss at least 31/32 exceeds 21/256")


if __name__ == "__main__":
    exhaustive()
    erase()
