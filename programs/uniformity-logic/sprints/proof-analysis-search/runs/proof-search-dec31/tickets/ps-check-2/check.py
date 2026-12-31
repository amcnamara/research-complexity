"""Enumerate the frozen six-point test for invariant binary observations."""

from itertools import product


def main():
    # Points 1 through 4 have one auxiliary value and points 5 and 6 another.
    # A single group element performs all three swaps together.
    swap = (1, 0, 3, 2, 5, 4)
    invariant = [
        q for q in product((0, 1), repeat=6)
        if all(q[i] == q[j] for i, j in enumerate(swap))
    ]
    split_first = sum(len(set(q[:4])) > 1 for q in invariant)
    split_second = sum(q[4] != q[5] for q in invariant)
    assert (len(invariant), split_first, split_second) == (8, 4, 0)
    assert (1, 1, 0, 0, 0, 0) in invariant
    print(f"{len(invariant)} invariant, {split_first} split the first fiber, "
          f"{split_second} split the second")


if __name__ == "__main__":
    main()
