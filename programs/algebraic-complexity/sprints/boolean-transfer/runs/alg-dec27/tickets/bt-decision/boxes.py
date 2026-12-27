"""Direct truth tables on a square with unequal edge alphabets.
Independently inspect the coefficients of all binary subalphabet boxes.
"""
from itertools import product


def masks(alphabets):
    # Cyclic order, site i reads labels of edges i-1 and i.
    columns = {}
    for labels in product(*(range(k) for k in alphabets)):
        offset = mask = 0
        for i, k in enumerate(alphabets):
            mask |= 1 << (offset + k*labels[i-1] + labels[i])
            offset += k*alphabets[i-1]
        columns[labels] = mask
    return columns


def check():
    total = cases = 0
    for q in product(range(1, 5), repeat=4):
        size = sum(q[i-1]*q[i] for i in range(4))
        if size > 16:
            continue
        terms = masks(q)
        truth = bytearray(any(t & x == t for t in terms.values()) for x in range(1 << size))
        assert sum(truth) % 2 == 1
        total += len(truth)
        cases += 1
        if q == (2, 2, 2, 2):
            # In-place subset transform computes multilinear coefficients.
            for j in range(size):
                bit = 1 << j
                for x in range(len(truth)):
                    if x & bit:
                        truth[x] ^= truth[x-bit]
            boxes = set()
            for alph in product(((0,), (1,), (0, 1)), repeat=4):
                box = 0
                for a in product(*alph):
                    box |= terms[a]
                boxes.add(box)
                assert truth[box] == 1
            assert len(boxes) == 81
            assert {x for x in range(len(truth)) if truth[x] and x.bit_count() <= 4} == set(terms.values())
            print(len(boxes), "box coefficients, lowest layer equals the labeling sum")
    print(cases, "alphabet choices,", total, "masks, all YES counts odd")


if __name__ == "__main__":
    check()
