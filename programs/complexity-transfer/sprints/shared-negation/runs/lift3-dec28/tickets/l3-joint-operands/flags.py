"""Finite flag, contraction, and integer schedule checks. No input inference."""
from itertools import combinations, product
from math import isqrt


def plus(a, b):
    return frozenset(x ^ y for x in a for y in b)


def outside(flags):
    """One check, all predictions, with the empty sum equal to zero."""
    left = [frozenset([0])]
    right = [frozenset([0])]
    for x in flags:
        left.append(plus(left[-1], x))
    for x in reversed(flags):
        right.append(plus(x, right[-1]))
    return [plus(left[j], right[len(flags)-1-j]) for j in range(len(flags))]


def partial_sums():
    alphabet = (frozenset(), frozenset([0]), frozenset([1]), frozenset([0, 1]))
    count = 0
    for k in range(7):
        for flags in product(alphabet, repeat=k):
            for i, pred in enumerate(outside(flags)):
                assert pred == {sum(t) % 2 for t in product(*(flags[:i]+flags[i+1:]))}
                count += 1
    print("check predictions", count)


def majority():
    # Seven positions indexed by the nonzero binary triples, and seven
    # parity checks on the lines. One arbitrary position is allowed.
    # Any pair of distinct positions share just one check. This finite
    # graph admits a stronger direct bound than the random graph estimate.
    V = range(1, 8)
    lines = [C for C in combinations(V, 3) if C[0] ^ C[1] == C[2]]
    assert len(lines) == 7
    seen = exact = missing = 0
    for a in range(8):
        word = {x: (a & x).bit_count() % 2 for x in V}
        for e in V:
            for fault in (set(), {0}, {1}, {0, 1}):
                for present in product((0, 1), repeat=6):
                    have = dict(zip([x for x in V if x != e], present))
                    flags = {x: fault if x == e else ({word[x]} if have[x] else set()) for x in V}
                    votes = {x: [] for x in V}
                    for line in lines:
                        pred = outside([flags[x] for x in line])
                        for x, y in zip(line, pred):
                            votes[x].append(y)
                    for x in V:
                        assert len(votes[x]) == 3
                        reply = {b for b in (0, 1) if sum(b in v for v in votes[x]) >= 2}
                        assert reply <= {word[x]}
                        missing += not reply
                        if all(present):
                            assert reply == {word[x]}
                            exact += 1
                        seen += 1
    print("point predictions, exact required, silence", seen, exact, missing)


def count():
    # Arithmetic check on (34) without resolving a graph.
    total = 0
    for old in range(1, 200):
        for new in range(201):
            clipped = min(old, new)
            if 32*clipped <= 8*(old+clipped):
                assert 3*new <= old
                total += 1
    print("admissible sizes", total)


def scale():
    checks = 0
    for L in (512, 1024, 2048, 4096):
        n = 1 << L
        for width in (1, 16, L, 2*L, isqrt(n)+1, n-1, n):
            s = 1 << (max(isqrt(n), width)-1).bit_length()
            p = (1 << 64)*s
            H = p.bit_length()-1
            B = s*s // (256*p*(H+1))
            K = ((8*p+B-1)//B) | 1
            F = ((16*n+B-1)//B) | 1
            assert p == 2**H and n <= s*s and width <= s <= 2*n
            assert K*B >= 8*p and 256*B*(H+1)*p <= s*s
            assert p*(K+H) <= n*n
            assert F*B >= 16*n and B >= 8
            checks += 1
    leaves = 0
    for P in range(16, 4097, 16):
        for k in range(P.bit_length()+2):
            width = 1+P//(1 << k)
            assert 1 <= width <= P+1
            assert 1+P//width <= 1 << k
            leaves += 1
    print("scale checks, leaf checks", checks, leaves)


if __name__ == "__main__":
    partial_sums()
    majority()
    count()
    scale()
