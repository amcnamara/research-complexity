"""Test the two range arguments directly on signed witness tuples."""
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod


def literal(tags, j, *, distinct=False):
    # A witness is the ordered sequence itself, with one representation.
    # Inactive tags have zero weight. Repetition is legal only at a minus.
    generate = combinations if distinct else combinations_with_replacement
    result = 0
    for word in generate(range(len(tags)), j):
        if any(tags[a] >= 0 and a == b for a, b in zip(word, word[1:])):
            continue
        result += prod(tags[a] for a in word)
    return result


def differences(bound):
    values = [int(i > bound) for i in range(2*bound+1)]
    left = []
    while values:
        left.append(values[0])
        assert abs(values[0]) <= 1 << (len(left)-1)
        values = [b-a for a, b in zip(values, values[1:])]
    return left


def aggregate(tags, bound):
    shifted = tags + (1,)*bound
    return sum(a * literal(shifted, j) for j, a in enumerate(differences(bound)))


def tiny():
    pairs = total = terms = 0
    for n in range(5):
        for tags in product((-1, 0, 1), repeat=n):
            d = sum(tags)
            if d in (-1, 2):
                assert literal(tags+(1,), 3) == (d > 0)
                pairs += 1
            for b in range(abs(d), 5):
                weights = differences(b)
                values = [literal(tags+(1,)*b, j) for j in range(2*b+1)]
                assert values == [comb(d+b, j) for j in range(2*b+1)]
                assert sum(a*v for a, v in zip(weights, values)) == (d > 0)
                total += 1
                terms += len(values)
    print("two-value tests", pairs, "bounded tests", total, "coefficients", terms)


def controls():
    # Deleting a cancelling pair of tags must preserve a shifted coefficient.
    assert literal((1, 1, 1, -1, 1), 3) == literal((1, 1, 1), 3) == 1
    assert literal((1, 1, 1, -1, 1), 3, distinct=True) == -2
    # The bounded test need not give a bit outside the guaranteed range.
    assert aggregate((1, 1), 1) == 3
    # Two positive leaves, one negative. Repeating a shorter leaf for
    # each unused bit does not preserve the characteristic gap.
    leaves = {"0": 1, "10": -1, "11": 1}
    tagged = {w.ljust(2, "0"): v for w, v in leaves.items()}
    assert len(tagged) == len(leaves)
    assert sum(tagged.get(w, 0) for w in ("00", "01", "10", "11")) == 1
    assert sum(v * 2**(2-len(w)) for w, v in leaves.items()) == 2
    print("Negative controls caught strict tuples, out-of-range threshold, duplicated padding")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    tiny()
    controls()
