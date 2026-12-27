"""Exact counting on all three-position honest classes and partition choices.

An assignment at each honest word is either absent or one of the five set
partitions. The part itself identifies the local record in this check.
No tape transition or recognition task is simulated.
"""

from itertools import product
from math import prod


def projected_words():
    # Each bit position is used for a pair. The low bit is the data.
    words = []
    for a, b, c in product((0, 1), repeat=3):
        words.append(a | ((b + 2*a) << 2) | ((c + 2*(a ^ b)) << 4))
    return words


def run():
    n, p = 3, 2
    P = [(), (7,), (1, 6), (2, 5), (3, 4), (1, 2, 4)]
    words = projected_words()
    H = sum(1 << v for v in words)
    masks = [sum(3 << (2*j) for j in range(n) if i >> j & 1) for i in range(8)]
    projections = [[tuple({w & mask for j, w in enumerate(words) if group >> j & 1})
                    for group in range(256)] for mask in masks]
    full = [len(row[-1]) for row in projections]
    assert full == [1, 2, 4, 4, 4, 8, 8, 8]
    occ = [i.bit_count() for i in range(256)]
    # Cached fractions for weighted inequalities, with all exponents integers.
    costs = [[(full[i]**occ[g] * occ[g]**(2*occ[g]),
               len(projections[i][g])**occ[g]) for g in range(256)] for i in range(8)]
    base = [None] + [((2**n)**(2*(p+1)*k), k**(2*(p+1)*k)) for k in range(1, 9)]
    boxes = {}

    def image(part, groups):
        key = tuple((i, groups[i]) for i in part)
        if key not in boxes:
            choices = [projections[i][g] for i, g in key]
            outcome = sum(1 << sum(row) for row in product(*choices))
            assert outcome.bit_count() == prod(map(len, choices))
            boxes[key] = outcome
        return boxes[key]

    total = varying = full_mix = 0
    for assignment in product(range(len(P)), repeat=8):
        k = 8 - assignment.count(0)
        if not k:
            continue
        total += 1
        groups = [0]*8
        used = set()
        for j, choice in enumerate(assignment):
            if choice:
                used.add(choice)
                for i in P[choice]:
                    groups[i] |= 1 << j
        varying += len(used) > 1

        # m times the expected log projection losses against twice the
        # conditioning and occurrence costs, after exponentiating base two.
        rhs, lhs = base[k]
        for i, g in enumerate(groups):
            if g:
                u, v = costs[i][g]
                lhs *= u
                rhs *= v * k**(2*occ[g])
        assert lhs <= rhs

        # One enlargement E for ALL reference partitions. Check the
        # stronger version of (9) with expected R, before prefix charges.
        E = H
        for choice in used:
            E |= image(P[choice], groups)
        full_mix += E.bit_count() == 32
        rhs, lhs = base[k]
        rhs *= E.bit_count()**k
        for i, g in enumerate(groups):
            m = occ[g]
            lhs *= full[i]**m * m**(2*m)
            rhs *= k**(2*m)
        assert lhs <= rhs

    assert total == 6**8-1
    assert varying == total - 5*(2**8-1)
    print(total, "assignments,", varying, "with varying partitions,",
          full_mix, "with the full singleton product")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    run()
