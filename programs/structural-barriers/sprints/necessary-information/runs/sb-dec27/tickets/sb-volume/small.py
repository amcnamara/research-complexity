"""Three exact optima, a four-axis weighted control and a sampling check."""
from itertools import permutations, product
from math import factorial


def first_bits(k):
    m = 1
    while m * 3**k < 4**k:
        m *= 2
    return m


def lower(k, w, axes, count):
    # At count-1 = axes+2 labels, the pair argument in geometry.md applies.
    h = 4*k//3
    assert axes >= 4 and count == axes+3
    assert (2*axes+1) * (h-w) > 2*h
    stages = [count]
    while axes < k:
        count = (count*h + w-1)//w
        stages.append(count)
        axes += 1
    assert count > first_bits(k)
    return stages


def omission_control(k):
    h = 4*k//3
    assert h <= first_bits(k)
    # Each of h boxes omits its own symbol in every coordinate.
    live = {0}
    for _ in range(k):
        live = {u | (1 << j) for u in live for j in range(h)}
    assert (1 << h)-1 not in live
    # One common array is the even words. Test each deleted position.
    rows = [v for v in range(2**h) if v.bit_count() % 2 == 0]
    assert len(rows) == 2**(h-1)
    for j in range(h):
        assert len({v & ~(1 << j) for v in rows}) == len(rows)
    return len(live), len(rows)


def sharp_four():
    omitted = [3, 6, 5, 24, 48, 40, 64, 64]
    assert all(sum((w >> j) & 1 for w in omitted) == 2 for j in range(7))
    assert all(a | b | c | d != 127 for a, b, c, d in product(omitted, repeat=4))
    return len(omitted)**4


def batch_control():
    # Ordered boxes, k=3. Each axis chooses a tuple of four omitted symbols.
    # A repeat leaves at most two labels after that symbol, killed on the
    # other two axes. With no repeat each axis can kill at most one.
    choices = [t for t in product(range(4), repeat=4) if len(set(t)) == 4]
    assert set(choices) == set(permutations(range(4)))
    successes = len(choices)**3
    assert successes == factorial(4)**3
    return successes, (4**4)**3


if __name__ == "__main__":
    assert 4 * 2**3 < 4**3
    print("lower count lists", lower(6, 6, 4, 7), lower(9, 10, 6, 9))
    print("k, union masks, even rows", [(k, *omission_control(k)) for k in (3, 6, 9)])
    print("four-axis words", sharp_four())
    print("iid successes and outcomes", batch_control())
