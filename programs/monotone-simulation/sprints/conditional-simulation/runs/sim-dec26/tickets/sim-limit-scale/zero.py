"""Exact controls for the endpoint with no NOTs."""
from itertools import combinations
from math import comb


def pos_term(V):
    e = list(combinations(range(V), 2))
    N, t = len(e), (V+1)//2
    masks = [sum(1 << e.index(f) for f in combinations(S, 2))
             for S in combinations(range(V), t)]
    R = comb(V, t)
    # Each of the R clique terms has weight one, constant one weight R-1.
    cases, labels, tight = 0, set(), set()
    for graph in range(1 << N):
        if N <= 3*graph.bit_count() <= 2*N:
            hits = sum(graph & mask == mask for mask in masks)
            label = bool(hits)
            accepts = R-1+hits
            right = accepts if label else 2*R-1-accepts
            margin = 2*right-(2*R-1)
            assert margin >= 1
            labels.add(label)
            if margin == 1:
                tight.add(label)
            cases += 1
    assert labels == tight == {True, False}
    return cases


def endpoints():
    pairs = cuts = 0
    for V in range(7, 45):
        t, N = (V+1)//2, comb(V, 2)
        W = (N+2)//3
        for D in range(1, min(V, (2*N)//3-W, (V*V)//4-W)+1):
            assert comb(t, 2) <= W < W+D <= V*V//4
            assert t > 2
            pairs += 1
            # At label one a d-layer clip fires at its start.
            # At label zero it fires d weights later.
            for d in range(1, D+1):
                for start in range(0, N+2-d):
                    assert (W >= start) <= (W+D >= start+d)
                    cuts += 1
    return pairs, cuts


if __name__ == "__main__":
    print("central graphs, orders 5 and 6", pos_term(5), pos_term(6))
    print("zero-cap weight pairs and clip endpoints", *endpoints())
