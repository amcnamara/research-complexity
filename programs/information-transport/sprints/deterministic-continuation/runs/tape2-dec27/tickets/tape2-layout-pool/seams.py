"""Check local-window dependence for a product of shifted row segments."""
from itertools import product
from fractions import Fraction as F


def check(q, w, radius):
    assert q % w == 0 and 2*radius < w
    runs = missing = 0
    for shift in range(w):
        blocks = [tuple((shift+i+j) % q for j in range(w))
                  for i in range(0, q, w)]
        edge = set()
        left_side = set()
        for block in blocks:
            edge.update(block[:radius])
            edge.update(block[-radius:])
            left_side.update(block[:radius])
        assert len(edge) == 2*radius*(q//w)
        for block in blocks:
            span = {(x+d) % q for x in block for d in range(-radius, radius+1)}
            assert span <= (edge | set(block))
            assert not span <= (left_side | set(block))
            # All possible XOR differences, including single-site failures.
            for diff in range(1 << q):
                changed = {j for j in range(q) if diff >> j & 1}
                if changed.isdisjoint(block) and changed.isdisjoint(edge):
                    assert changed.isdisjoint(span)
                    runs += 1
                if changed.isdisjoint(block) and changed.isdisjoint(left_side):
                    missing += not changed.isdisjoint(span)
    assert runs and missing
    return runs, missing


def projection():
    # Matrix of tape values as a function of all compatible words.
    # Each target supplies local rules only on its own scanned interval.
    # Use two extreme targets to cover every interval in a group.
    choices = list(product(range(-2, 1), range(3)))
    count = 0
    for ranges in product(choices, repeat=4):
        left = min(ranges, key=lambda a: a[0])
        right = max(ranges, key=lambda a: a[1])
        for lo, hi in ranges:
            for p in range(lo, hi+1):
                a, b = left if p < 0 else right
                assert a <= p <= b
        count += 1
    return count


if __name__ == "__main__":
    print("agreements, one-side failures",
          [check(q, w, r) for q, w, r in [(8, 4, 1), (12, 4, 1), (12, 6, 2)]])
    print("range families", projection())
    assert F(2*34, 2**16) < F(1, 512)
    assert F(1, 16) + F(1, 32) + F(2, 512) < F(1, 5)
