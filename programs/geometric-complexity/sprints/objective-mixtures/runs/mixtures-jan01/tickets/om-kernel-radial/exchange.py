"""Direct finite identities for the two-exchange independence certificate."""
from itertools import combinations
from math import comb


def pairs(s):
    return list(map(frozenset, combinations(sorted(s), 2)))


def example(r, omit):
    k = 3*r
    B = frozenset(range(r))
    O = frozenset(range(r, k))
    F, R0 = pairs(B)[:2]
    S = frozenset(range(r, 2*r))
    P = frozenset((2*r, 2*r+1))
    removed = [R for R in pairs(B) if not omit or R != F]
    rows = [B] + [(B-{i})|{j} for i in B for j in O]
    doubles = [(B-R)|P for R in removed]
    extra = [(B-R0)|Y for Y in pairs(O) if Y != P]
    active = rows + doubles
    all_rows = active + extra
    assert len(set(all_rows)) == len(all_rows) == comb(k, 2)-omit
    assert all(len(A) == r and len(A^B) <= 4 and (not omit or A&F) for A in all_rows)
    tests = 0

    def d(A, V):
        nonlocal tests
        assert 2 <= len(V) <= 2*r and len(S^V) <= 4
        j = len(A&V)
        # Do not presume a value on any larger intersection.
        assert j <= 2
        tests += 1
        return int(j == 0)

    for Y in pairs(O):
        u, v = sorted(Y)
        C = S-Y
        for A in all_rows:
            z = d(A, C|Y)-d(A, C|{u})-d(A, C|{v})+d(A, C)
            assert z == int(Y <= A)
    for i in B:
        for j in O:
            C = S-{j}
            for A in active:
                z = d(A, C|{i}) - d(A, C|{i,j})
                assert z == int(i not in A and j in A)
        for A in active:
            assert d(A, S|{i}) == int(i not in A and not (A&S))
    for A in rows:
        assert d(A, S) == int(not (A&S))
    for R in removed:
        for A in doubles:
            assert d(A, R|S) == int(R == B-A)
    return len(all_rows), tests


def pair_contacts(r):
    edges = pairs(range(3*r))
    F = edges[0]
    total = 0
    for E in edges:
        for H in edges:
            if E == H:
                continue
            # Direct witnesses for a strict comparison on the layer.
            a = min(H-E)
            partial = E | {min(F-{a})}
            assert len(partial) <= r and a not in partial
            legal = set(range(3*r)) - partial - {a}
            A = partial | set(sorted(legal)[:r-len(partial)])
            assert E <= A and not H <= A and A&F and len(A) == r
            total += 1
    return total


if __name__ == "__main__":
    contacts = sum(pair_contacts(r) for r in range(3, 11))
    print("ordered edge witnesses", contacts)
    for omit in (True, False):
        examples = [example(r, omit) for r in range(4, 11)]
        print("anchor restriction", omit, "row counts", [n for n, _ in examples],
              "used entries", sum(c for _, c in examples))
