"""Structural tests of lift (5)-(7). No graph predicate is evaluated."""
from collections import Counter
from math import isqrt

checked = Counter()


def inputs(n):
    # Bit w of a packed wire is the output on word w.
    one = (1 << (1 << n))-1
    return one, [(one // ((1 << (1 << i))+1)) << (1 << i) for i in range(n)]


def bank(bits, one):
    """Descending bitonic network, with an exact binary AND/OR count."""
    cost = 0

    def merge(seq):
        nonlocal cost
        if len(seq) < 2:
            return seq
        m = len(seq)//2
        left, right = [], []
        for x, y in zip(seq[:m], seq[m:]):
            left.append(x | y)
            right.append(x & y)
            cost += 2
        return merge(left) + merge(right)

    def sort(seq):
        if len(seq) < 2:
            return seq
        m = len(seq)//2
        return merge(sort(seq[:m]) + sort(seq[m:])[::-1])

    h = (max(1, len(bits))-1).bit_length()
    size = 1 << h
    ordered = sort(list(bits) + [0]*(size-len(bits)))
    assert cost == size*h*(h+1)//2
    assert not any(ordered[len(bits):])
    checked["banks"] += 1

    def threshold(k):
        return one if k <= 0 else (0 if k > len(bits) else ordered[k-1])
    return threshold


def binary_controls():
    for n in range(17):
        one, wires = inputs(n)
        exact = bank(wires, one)
        for k in range(n+1):
            # Check the equality layer, off-circuit, against bit counts.
            mask = exact(k) ^ exact(k+1)
            assert mask == int("".join(str(int(w.bit_count() == k))
                                        for w in reversed(range(1 << n))), 2)
            checked["threshold_words"] += 1 << n


def strips(q, D):
    # Independent values of all q graph and D padding bits. Tests (6)
    # for every legal strip, including non-prefix padding on the input.
    one, bits = inputs(q+D)
    G, Z = bank(bits[:q], one), bank(bits[q:], one)
    total = bank(bits, one)
    for P in range(q, D+1):
        for g in range(1, D-P+2):
            promise = total(P) ^ total(P+g)
            some = 0
            for i in range(q+1):
                live = G(i) & Z(P-i)
                some |= live
                valid = G(i) ^ G(i+g)
                assert not (promise & live & ~valid)
                for k in range(i, min(i+g, q+1)):
                    t = P-i
                    assert 0 <= t <= D and P <= k+t < P+g
                    checked["pins"] += 1
            assert promise & some == promise
            checked["strip_words"] += promise.bit_count()


def pieces(n, q, b):
    # These are scaled dimension tests. A placed piece of r bits
    # contributes C plus its weight. Other bits include every ignored bit.
    D = n-q-2*b
    lo, hi = (n+2)//3, 2*n//3
    assert q+2*b <= lo <= hi <= D
    one, bits = inputs(n)
    total = bank(bits, one)
    for g in range(1, hi-lo+2):
        for h in range(lo, hi-g+2):
            for c in range(2*b+1):
                P = h-c
                assert q <= P <= P+g-1 <= D
                assert (P+c, P+g-1+c) == (h, h+g-1)
                checked["central"] += 1
        for r in range(1, q+1):
            other = bank(bits[r:], one)
            for C in range(q-r+1):
                G = bank([one]*C + bits[:r] + [0]*(q-r-C), one)
                for a in range(n+1):
                    promised = total(a) ^ total(a+g)
                    # No answer value is read. Even independently
                    # adversarial values outside each band cannot leak.
                    for P in range(q, D-g+2):
                        z = [other(a+C+i-P) for i in range(1, D+1)]
                        Z = bank(z, one)
                        assert z == [Z(i) for i in range(1, D+1)]
                        for k in range(C, C+r+1):
                            layer = (G(k) ^ G(k+1)) & promised
                            for i in range(1, D+1):
                                expected = total(a+k+i-P)
                                assert not (layer & (z[i-1] ^ expected))
                            assert not (layer & ~Z(P-k))
                            assert not (layer & Z(P+g-k))
                        some = 0
                        for i in range(q+1):
                            via_prefix = G(i) & Z(P-i)
                            direct = G(i) & other(a+C-i)
                            assert not (promised & (via_prefix ^ direct))
                            assert not (promised & direct & G(i+g))
                            some |= direct
                        assert some & promised == promised
                        checked["piece_words"] += promised.bit_count()


def least_prime(x):
    # Tiny trial divisions only for the paper's length convention.
    k = x | 1
    while any(k % d == 0 for d in range(3, isqrt(k)+1, 2)):
        k += 2
    return k


def dimensions():
    # The nested powers make both logarithms integral at the selected n.
    for ell in (9, 10, 11, 12):
        L = 1 << ell
        n = 1 << L
        m = least_prime(L**2 * ell**3)
        v = isqrt(n//8)
        q = v*(v-1)//2
        B = (v+1)//2
        j = (q//m).bit_length()-1
        assert m*(1 << j) <= q < m*(2 << j)
        b = m*((1 << j)-1)
        D = n-q-2*b
        lo, hi = (n+2)//3, 2*n//3
        assert 16*q <= n and 3*q <= lo and hi <= D
        W = 256*m**4
        h = (v//(4*W)+1).bit_length()-2
        assert 0 <= h < j-1
        s, u = (2 << h)-1, 1 << (j-1-h)
        assert 4*W*s <= v < 4*W*(2*s+1)
        assert W*s <= B and W*s+B <= v
        assert (u*s+u-1)*m == b
        assert (4*u-1)*m*v < 32*W*q
        for g in {1, 2, m, q, q+1, hi-lo, hi-lo+1}:
            for start in {lo, hi-g+1}:
                for c in {0, 1, b, 2*b-1, 2*b}:
                    assert q <= start-c <= start-c+g-1 <= D
                    checked["large_pins"] += 1
            for P in {q, D-g+1}:
                for r in {m, m*s, q}:
                    for C in {0, q-r}:
                        for k in {0, 1, r-1, r}:
                            for t in {0, n-r, (n-r)//2}:
                                for a in {max(0, k+t-g+1), k+t}:
                                    prefix = t+P-a-C
                                    assert 0 <= prefix <= D
                                    assert P <= C+k+prefix < P+g
                                    checked["large_shifts"] += 1
        print("log2 n, m, v parity, j, cut height", L, m, v % 2, j, h)


if __name__ == "__main__":
    binary_controls()
    for q in range(1, 6):
        for D in range(q, min(12, 16-q)+1):
            strips(q, D)
    for args in ((9, 1, 1), (12, 2, 1), (13, 2, 1), (14, 2, 1),
                 (15, 3, 1), (16, 3, 1)):
        pieces(*args)
    dimensions()
    print(dict(checked))
