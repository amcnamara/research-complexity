"""Exact checks for the common coordinate argument in shared.md."""
from itertools import product, combinations
from fractions import Fraction



def check_list(a, t, s):
    cases = 0
    universe = set(range(a))
    for selected in product(map(set, combinations(range(a), t)), repeat=s):
        degree = [sum(i in row for row in selected) for i in universe]
        heavy = {i for i in universe if 2*a*degree[i] >= t*s}
        first = [j for j in range(s) if 4*len(selected[j] & heavy) >= t]
        assert len(first)*3 >= s
        for j in first:
            rest = set(range(s))-{j}
            common = selected[j] & heavy
            while 4*a*(s-len(rest)) <= t*s and rest:
                choice = max(rest, key=lambda i: len(common & selected[i]))
                keep = common & selected[choice]
                assert 4*a*len(keep) >= t*len(common)
                assert len(keep) >= t*Fraction(t,4*a)**(s-len(rest))/4
                common = keep
                rest.remove(choice)
        diag = sum(len(selected[i] & selected[j]) for i, j in combinations(range(s), 2))
        assert 2*a*diag >= (s*t)**2-a*s*t
        cases += 1
    return cases


def span(basis):
    result = {0}
    for v in basis:
        result.update([v ^ w for w in result])
    return frozenset(result)


def dim(S):
    assert 1 << (len(S).bit_length()-1) == len(S)
    return len(S).bit_length()-1


def plus(U, V):
    return frozenset(u ^ v for u in U for v in V)


def orthogonal(U, n):
    return frozenset(i for i in range(1 << n) if all((i & j).bit_count() % 2 == 0 for j in U))


def subspaces(n):
    ambient = range(1 << n)
    spaces = {span(B) for r in range(n+1) for B in combinations(ambient, r)}
    orth = {S: orthogonal(S, n) for S in spaces}
    sums = {(A, B): plus(A, B) for A, B in product(spaces, repeat=2)}
    tests = 0
    for A, B, K in product(spaces, repeat=3):
        I = orth[A] & orth[B]
        # Test the largest common space. Every subspace loses at most as much.
        loss = dim(I & orth[K])
        e = n - dim(sums[sums[A, B], K])
        assert loss == e
        common_hidden = dim(K)-dim(sums[K & A, K & B])
        assert dim(I)-loss <= common_hidden
        tests += 1
    return len(spaces), tests


if __name__ == "__main__":
    print("set families", [check_list(*args) for args in ((3,2,9),(4,3,7),(5,4,6))])
    print("binary subspaces", subspaces(3), subspaces(4))
