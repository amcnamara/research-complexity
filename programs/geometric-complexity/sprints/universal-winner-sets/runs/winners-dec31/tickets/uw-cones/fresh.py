"""Integer checks of the solo payment obstruction on one apex patch."""
from itertools import combinations, permutations, product
from math import prod


def test_patch():
    # q_i are separate single-coordinate units with height zero.
    # Each price has height coefficient -1, other coefficients nonpositive.
    # Its single-coordinate coefficients are minus the losses below.
    labels = set(range(7))
    primes = iter((2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
                   43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101,
                   103, 107, 109, 113, 127, 131, 137, 139, 149, 151,
                   157, 163, 167, 173, 179, 181))
    loss = {(i,j): 0 if i == j else next(primes) for i,j in product(labels,repeat=2)}
    for i in labels:
        assert all((loss[i,j] > 0) == (i != j) for j in labels)
        for size in range(8):
            for base in combinations(labels, size):
                assert -1-sum(loss[i,j] for j in base) < 0
    counted = 0
    for k in (2, 3):
        for rows in combinations(labels, k):
            for cols in combinations(labels.difference(rows), k):
                for left, right in combinations(permutations(cols), 2):
                    a = prod(loss[i,j] for i,j in zip(rows, left))
                    b = prod(loss[i,j] for i,j in zip(rows, right))
                    assert a != b
                    counted += 1
    return counted


def pinning():
    equal = 0
    for a,b,x,y in product(range(1, 16), repeat=4):
        crosses = b*x <= a*x and a*y <= b*y
        assert crosses == (a == b)
        equal += int(crosses)
    # Rank-one controls where the two matching products agree.
    for aa in product((1, 2, 3), repeat=2):
        for xx in product((1, 2, 3), repeat=2):
            assert aa[0]*xx[0]*aa[1]*xx[1] == aa[0]*xx[1]*aa[1]*xx[0]
    return equal


if __name__ == "__main__":
    print(test_patch(), "distinct matching-product comparisons,",
          pinning(), "positive pinning cases among 50625, 81 balanced products")
