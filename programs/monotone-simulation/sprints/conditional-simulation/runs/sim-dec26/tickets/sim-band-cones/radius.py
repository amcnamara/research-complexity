"""Small Boolean intervals and the exact finite threshold arithmetic."""
from itertools import combinations
from math import comb


def holes(n, q):
    a, b = divmod(n, q)
    return (q-b)*comb(a, 2) + b*comb(a+1, 2)


def finite(u, b):
    # Count every word in cones of radius one from both label classes.
    es = list(combinations(range(u), 2))
    k = len(es)
    pairbit = {e: 1 << j for j, e in enumerate(es)}
    cliques = [sum(pairbit[e] for e in combinations(S, 2))
               for S in combinations(range(u), b)]
    cube = 1 << k
    yes = bytearray(cube)
    for mask in cliques:
        free = (cube-1) ^ mask
        z = free
        while True:
            yes[z | mask] = 1
            if not z:
                break
            z = (z-1) & free
    missed = [set(), set()]
    for mask, f in enumerate(yes):
        # Change a coordinate only toward the opposite color.
        moves = mask if f else (cube-1) ^ mask
        while moves:
            bit = moves & -moves
            if yes[mask ^ bit] != f:
                break
            moves -= bit
        else:
            missed[f].add(mask.bit_count())
    w, top = comb(b, 2), k-holes(u, b-1)
    span = set(range(w, top+1))
    assert missed[0] & span == {a for a in span if a <= k-holes(u, b-2)}
    assert missed[1] & span == {a for a in span if a >= comb(b+1, 2)}
    return cube


def arithmetic():
    thresholds = 0
    for u in range(11, 513):
        b = (u+1)//2
        for r in range((b-3)//3 + 1):
            q = b-r-1
            # Summing the holes on all one-vertex deletions forces this bound.
            need = r+1
            for size in range(b+1, u+1):
                need += (2*need+size-3)//(size-2)
                assert need == holes(size, q)
            assert need == holes(u, b-1) + 3*r
            assert (b+r)*(b+r-1) <= (2*b-1)*(b-1)
            assert b+r <= 2*(b-1)
            thresholds += 1
    return thresholds


if __name__ == "__main__":
    # In these small controls b may exceed half. The exact multipartite
    # count replaces the native asymptotic difference 3.
    print("cone rows", sum(finite(u, b) for u, b in [(5, 4), (6, 4), (7, 5)]))
    print("half-order threshold pairs", arithmetic())
