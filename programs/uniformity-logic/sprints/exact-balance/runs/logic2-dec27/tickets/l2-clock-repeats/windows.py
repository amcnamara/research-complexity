"""Endpoint perturbations in a single prefix array. Uses compressed runs of
integer positions, actual literal tables, and specified arithmetic counts.
No simulated histories or path search.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def unary(*xs):
    return "".join("1"*x+"0" for x in xs)


def size(i):
    return 18*(i+2)**2   # c=d=1 in the size polynomial


def wait(fillers, k=0):
    # States 0/1/2 are start, unreachable, accepting. One tape.
    rows = [(0, 0, 1, 1, 2), (0, 0, 2, 2, 2), (0, 2, 0, 0, 1)]
    rows += [(1, 1, *triple) for triple in fillers]
    raw = "".join(unary(*row) for row in rows)
    pad = max(0, k-len(unary(3, 1, 3, len(rows)))-len(raw))
    return unary(3, 1, 3+pad, len(rows))+raw


def aliases():
    atoms = tuple(product(range(2), range(2), range(3)))
    seqs = list(product(atoms, repeat=2))
    K = max(len(wait(seq)) for seq in seqs)
    out = [wait(seq, K+offset) for offset in (0, 1, 4) for seq in seqs]
    assert len(set(out)) == 3*len(seqs)
    assert {len(e) for e in out} == {K, K+1, K+4}
    return out


def counts(k, ell):
    short = long = late = 0
    for n in range((ell-2*k-2)//2+1):
        a = ell-2*k-2-2*n
        H = 1 << a
        if H >= n+1:
            if (k+1)*H <= ell:
                short += 1 << n
            else:
                long += 1 << n
        if H == n+1:
            late += 1
    return short, long, late


def intervals(e, ell):
    k = len(e)
    assert e.endswith("0")
    J, D = 1 << ell, 1 << (ell-2*k-1)
    A = int("1"+unary(k)+e, 2)*D
    x, y, Q = size(A), size(A+D), D*J//4
    assert J <= A and A+2*D <= 2*J
    assert x+Q <= size(A+D//4) < y
    assert y+Q <= size(A+D+D//4) < size(A+2*D)
    return x, y, Q, size(A+2*D)


def check_geometry():
    tables = aliases()
    K = max(map(len, tables))
    bands = [2*K+c for c in (4, 5, 6, 10, 13, 44, 130, 220, 514)]
    windows = 0
    ends = 0
    all_pairs = []
    for ell in bands:
        prev = size(1 << ell)
        for e in sorted(tables, key=lambda v: (len(v), v)):
            x, y, Q, end = intervals(e, ell)
            assert prev <= x < y < end
            prev = end
            s, t, eq = counts(len(e), ell)
            ends += eq
            all_pairs.append((x, y, Q, s, t))
            windows += 1
    assert ends and any(s for _, _, _, s, _ in all_pairs)
    assert any(t for _, _, _, _, t in all_pairs)
    assert all(x+q <= v for (_, x, q, _, _), (v, *_) in zip(all_pairs, all_pairs[1:]))

    # Restrict the same perturbation to visible positions. Offset by one,
    # stop mid-window, or carry a spike through adjacent powers of two.
    cuts = {1 << (2*ell+u) for ell in bands for u in range(4, 11)}
    for x, y, Q, _, _ in all_pairs[::137]:
        cuts.update((x+1, y, y+Q//2, y+Q))
    for X in cuts:
        raw = charge = 0
        for x, y, Q, s, t in all_pairs:
            seen = max(0, min(Q, X-y))
            assert seen <= max(0, min(Q, X-x))
            if seen:
                assert x+seen <= y and y+seen <= X
                # A patch to the exact array attains the minimum.
                raw += seen*abs((0+s)-(s+t))
                charge += seen*t
        assert raw == charge
    print("aliases, windows, final-tick terms, cuts", len(tables), windows, ends, len(cuts))


def check_patch():
    # Two disjoint pairs and two unused positions. Each pair here
    # represents one offset. Include zero residual and shared spikes.
    checked = 0
    for t, u in product(range(3), repeat=2):
        B = [0, 0, 2, 2, 3, 3]
        C = [0, 0, 2+t, 2+t, 3+t+u, 3+t+u]
        for errs in product((-1, 0, 1), repeat=len(C)):
            A = [a+b for a, b in zip(C, errs, strict=True)]
            cost = sum(map(abs, errs))
            assert abs(A[2]-A[1]-2-t)+abs(A[4]-A[3]-1-u) <= cost
            for v in (2, 4):
                A[v] = A[v-1]+B[v]-B[v-1]
            assert (A[2]-A[1], A[4]-A[3]) == (2, 1)
            new = sum(abs(a-b) for a, b in zip(A, C, strict=True))
            assert t+u <= new <= 2*cost+t+u
            if cost == 0:
                assert new == t+u
            checked += 1
    print("complete array charges", checked)


def root_check():
    def triple(v):
        return v**3*(1+v+v*v)/(1-v)**2
    lo, hi, tilt = F(64, 125), F(51201, 100000), F(13, 25)
    assert triple(lo) < 1 < triple(hi)
    assert tilt**3/(1-tilt)**2 < 1
    assert (2*lo)**30 > 2
    assert hi**16*triple(tilt) < tilt**16
    for n in range(1, 500):
        for d in range(isqrt(n)//2+1):
            m = isqrt(n)//2-d
            assert 16*m*d <= n
    print("root bracket and two small dimensions checked")


if __name__ == "__main__":
    root_check()
    check_patch()
    check_geometry()
