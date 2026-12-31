"""Finite identities for the three branches of the prescribed price family."""
from itertools import combinations, permutations, product


def check():
    rows = pairs = 0
    for size in range(2, 7):
        cap = (1 << size.bit_length()) - 1
        penalty = 8*size*size
        for count, u in product(range(size+1), range(cap+1)):
            baseline = 2*u*count - u*u - 2*size*u
            assert baseline <= 0 and (baseline == 0) == (u == 0)
            for j in range(2, 9):
                bound = 2*u*count - u*u + 2*size*(j-1)*u - penalty*j*(j-1)//2
                assert bound < 0
                pairs += 1
        for rank in permutations(range(1, size+1)):
            assert sum(2*t-1 for t in rank) == size*size
            for count in range(size+1):
                for subset in combinations(rank, count):
                    cost = sum(2*t-1 for t in subset)
                    prefix = set(subset) == set(range(1, count+1))
                    for u in range(cap+1):
                        value = 2*u*count - u*u - cost
                        assert value == count*count - cost - (u-count)**2
                        assert value <= 0
                        assert (value == 0) == (prefix and u == count)
                        rows += 1
    print("single-selector identities", rows)
    print("multiple-selector bounds", pairs)


if __name__ == "__main__":
    check()
