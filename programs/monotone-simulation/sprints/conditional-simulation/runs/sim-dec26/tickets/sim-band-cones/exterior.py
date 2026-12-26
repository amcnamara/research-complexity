"""Exact counts of the possible common data neighbors of two outsiders."""
from itertools import combinations
from math import comb


def coefficient(pairs, triples, d):
    # Every part used, d doubled. x marks the doubled parts.
    return sum(comb(pairs, i)*2**(pairs-i)*comb(triples, d-i)*3**triples
               for i in range(min(d, pairs)+1))


def check(u, r, exhaust=False):
    b = (u+1)//2
    q = b-r-1
    assert 3*(q-1) >= u and b >= 3*r+6
    triples = u-2*q
    pairs = q-triples
    valid = coefficient(pairs, triples, r-1)
    total = comb(u, b-2)
    assert valid <= comb(q, r-1)*2**pairs*3**triples
    if exhaust:
        # The part labels of the selected data vertices record every hole.
        labels = [i for i in range(q) for _ in range(2+(i < triples))]
        assert len(labels) == u
        count = 0
        for s in combinations(labels, b-2):
            # One missing edge per double and three per triple.
            diff = len(s)-len(set(s))
            if diff <= r-1 and not any(s[i] == s[i+2] for i in range(len(s)-2)):
                assert diff == r-1 and len(set(s)) == q
                count += 1
        assert count == valid
    return total, valid


if __name__ == "__main__":
    small = [check(u, r, True) for u, r in ((17, 1), (18, 1), (23, 2), (24, 2))]
    print("candidate subsets, successful", sum(t for t, _ in small), sum(a for _, a in small))
    for u, r in ((128, 2), (256, 4), (512, 8), (1024, 16)):
        t, a = check(u, r)
        print("order, reserve, necessary lists at least 2^e", u, r, (t//a).bit_length()-1)
