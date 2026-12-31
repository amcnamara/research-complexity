"""Finite checks of the accounting after graph selection.
These inputs test the substitution only. They do not implement the geometry.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil


def rounded_costs():
    """Exact register floors at powers of two, and both sides of cap jumps."""
    cases = 0
    caps = 0
    for power in range(16, 129):
        n = 2**power
        d = 2*(n//6)
        r = d.bit_length()
        assert 2**(r-1) < d+1 <= 2**r
        I = (n//(3*r)) * (n//3)
        k = d//(256*power)
        assert k >= 4
        assert n**3 <= 221184 * power**2 * I * k
        for s in {1, k//4, max(1, k//4-1), k//8+1}:
            L = k//(4*s)
            assert 1 <= L and k <= 8*s*L
            cases += 1
            for z, delta in product((0, 1, 2, 13), (-1, 0, 1)):
                weight = Fraction(z*2**100 + delta, 2**117)
                if weight < 0:
                    continue
                B = max(1, ceil(2**17 * weight))
                assert B == max(1, z + (delta == 1))
                assert 2**17 * weight <= B <= 2**17 * (1+weight)
                assert I*k <= 2**21*s*(1+weight)*(I+Fraction(I*L, 2*B))
                caps += 1
    return cases, caps


def selected_edges():
    """Tight examples for the final double count alone, with stage separation.

    Only the counted subset is modeled. No size, separation or mixed
    reconstruction premise is being asserted for the original unit graph.
    """
    cases = 0
    for stages, m, L in product((1, 2, 3), (4, 8, 16), (2, 4, 8)):
        I = stages*m
        for B in range(1, m+1):
            if m % B:
                continue
            # Each B consecutive sources share L/2 recipients in one stage.
            edges = {((h, j), (h, j//B, i))
                     for h in range(stages) for j in range(m) for i in range(L//2)}
            sources = Counter(p for p, _ in edges)
            rows = Counter(l for _, l in edges)
            assert len(sources) == I and 2*len(edges) == I*L
            assert set(sources.values()) == {L//2} and set(rows.values()) == {B}
            assert all(p[0] == l[0] for p, l in edges)
            W = len(sources) + len(rows)
            assert I*(2*B + L) == 2*B*W
            assert (W < I+len(edges)) == (B > 1)
            # Hypothetical input cost rounded up to half the new width.
            # Charge the exact ratio, including when the total is odd.
            S = (W+1)//2
            K = Fraction(W, S)
            assert 1 < K <= 2
            assert 2*B*S < I*(2*B + L) == 2*B*K*S
            cases += 1
    return cases


if __name__ == "__main__":
    print("quota and cap checks", rounded_costs())
    print("sharp finite counts", selected_edges())
