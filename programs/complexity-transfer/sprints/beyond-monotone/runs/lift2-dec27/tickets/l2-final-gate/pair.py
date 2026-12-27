"""Exact tests for the bypass column, both continuations and the cover."""
from itertools import product


def span(cols, target, mask):
    values = {0}
    for i, a in enumerate(cols):
        if mask >> i & 1:
            values |= {b ^ a for b in values}
    return target in values


def bypass():
    cases = pads = 0
    words = range(8)
    for a in product(range(4), repeat=3):
        for t in range(4):
            f = [span(a, t, i) for i in words]
            cols = a + tuple(u << 2 for u in a) + (t << 2,)
            for u in range(4):
                for d in range(1, 5-u):
                    block = [x for x in words if u <= x.bit_count() < u+d]
                    for x, y, z in product(block, block, (0, 1)):
                        mask = x + 8*y + 64*z
                        assert 2*u <= mask.bit_count() < 2*u+2*d
                        assert span(cols, t + (t << 2), mask) == (f[x] and (f[y] or z))
                        cases += 1
                    for x in words:
                        if u <= x.bit_count() < u+2*d:
                            bit = int(x.bit_count() < u+d)
                            mask = x + 8*((1 << d)-1)*bit
                            assert u+d <= mask.bit_count() < u+2*d
                            assert span(a+(0,)*d, t, mask) == f[x]
                            pads += 1
    print("paired words", cases, "padded words", pads)


def alternatives():
    valid = 0
    for g, h, low, high, a, b in product((0, 1), repeat=6):
        # low, high are the two cuts on the smaller input, a,b on the larger.
        if not (g <= h and low <= high and a <= b and low <= a and high <= b):
            continue
        if (low if g else high) or not (a if h else b):
            continue
        assert a or not high
        valid += 1
    # A decreasing producer with low=a=0 and high=b=1 would fail.
    assert valid
    count = most = 0
    # One optional overlap per pair. This tests (3) alone without assuming
    # the arbitrary tables arise from a circuit.
    for assignments in product((1, 2, 3), repeat=9):
        X, Y = set(range(3)), set(range(3))
        cols, rows = [], []
        col = lambda j: {i for i in range(3) if assignments[3*i+j] & 1}
        row = lambda i: {j for j in range(3) if assignments[3*i+j] & 2}
        while X and Y:
            j = max(Y, key=lambda k: len(col(k) & X))
            if 2*len(X & col(j)) >= len(X):
                cols.append(j)
                X -= col(j)
            else:
                i = max(X, key=lambda k: len(row(k) & Y))
                assert 2*len(Y & row(i)) >= len(Y)
                rows.append(i)
                Y -= row(i)
        chosen = [col(j) for j in cols] if not X else [row(i) for i in rows]
        assert len(chosen) <= 2 and set.union(*chosen) == set(range(3))
        most = max(most, len(chosen))
        count += 1
    print("cuts", valid, "cover tables", count, "largest side used", most)


def loss():
    examples = endpoints = 0
    for n in range(2, 10):
        for w in range(1, n):
            a = 1 + 4*((1 << (w-1))-1)
            b = a+1
            assert a.bit_count() == b.bit_count() == w
            def circuit(x, cut=None):
                p, q = x & 1, x >> 1 & 1
                z = 1-q if cut is None else cut
                return (p & q) | ((p | q) & z)
            assert circuit(a) == 1 and circuit(a, 0) == 0
            assert circuit(b) == 0 and circuit(b, 1) == 1
            examples += 1
            for hi in range(w, n):
                d = hi-w+1
                lo2, hi2 = 2*w, 2*hi+1
                assert hi2-lo2+1 == 2*d
                # Add the top threshold to G by OR. Or require weight
                # above the bottom by AND. Each is a monotone guard.
                assert (0 or hi2 >= 2*hi+1) and not (1 and lo2 > 2*w)
                for k in range(lo2, hi2+1):
                    for value in (0, 1):
                        if k < hi2:
                            assert (value or k >= hi2) == value
                        if k > lo2:
                            assert (value and k > lo2) == value
                endpoints += 1
    print("no uniform cut", examples, "endpoint controls", endpoints)


if __name__ == "__main__":
    bypass()
    alternatives()
    loss()
