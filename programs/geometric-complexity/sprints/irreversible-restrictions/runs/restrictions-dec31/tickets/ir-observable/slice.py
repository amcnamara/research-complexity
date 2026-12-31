"""One affine translate, three dense constraints, and 288 face labels."""
from fractions import Fraction
from itertools import permutations, product

PAYLOAD = range(4)
ROWS = range(3)
PIVOTS = ((0, 1), (0, 2), (1, 0))
FREE = [p for p in product(ROWS, PAYLOAD) if p not in PIVOTS]
AVAILABLE = [[j for j in PAYLOAD if (i, j) in FREE] for i in ROWS]
# A constraint reads its pivot plus a dense signed form of all free entries.
DENSE = [[Fraction((-1)**(k+j) * (k+1+j), j+1)
          for j in range(len(FREE))] for k in range(len(PIVOTS))]
CAP = len(PAYLOAD)**2 + 1
OFFSET = CAP + 2 * len(PAYLOAD) * max(sum(map(abs, row)) for row in DENSE)


def read(row, terms):
    return sum(x * terms[pos] for x, pos in zip(row, FREE))


def verify():
    labels = set()
    samples = 0
    for orders in product(*(permutations(js) for js in AVAILABLE)):
        terms = {(i, j): -(2*r+1)
                 for i, order in enumerate(orders) for r, j in enumerate(order)}
        for pivot, row in zip(PIVOTS, DENSE):
            terms[pivot] = -OFFSET - read(row, terms)
            assert terms[pivot] < -CAP
            assert terms[pivot] + read(row, terms) == -OFFSET
        label = []
        for i, order in enumerate(orders):
            tied = set()
            for mask in range(16):
                payload = frozenset(j for j in PAYLOAD if (mask >> j) & 1)
                # Score relative to the empty payload for this selector.
                gap = len(payload)**2 + sum(terms[i, j] for j in payload)
                assert gap <= 0
                if gap == 0:
                    tied.add(payload)
            assert tied == {frozenset(order[:r]) for r in range(len(order)+1)}
            label.append(frozenset(tied))
        labels.add(tuple(label))
        samples += 1
    assert len(labels) == samples == 2 * 6 * 24
    print("distinct face labels", len(labels), "on one translate with", len(PIVOTS), "pivots")


if __name__ == "__main__":
    verify()
