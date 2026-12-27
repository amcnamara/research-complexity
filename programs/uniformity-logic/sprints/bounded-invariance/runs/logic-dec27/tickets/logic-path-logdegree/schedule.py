"""Boundary tests for endpoint trimming and the schedule comparison."""
from itertools import product


def volume(d, q):
    return 1+d*sum((d-1)**i for i in range(q-1))


def trimming():
    cases = 0
    for q in range(3, 13):
        for d in range(7, 161):
            size, M = 2**(d-1), volume(d, q)
            if size < M+d+3:
                continue
            for k in {d, d+1, 3*d, M, M+1}:
                for live in {d, k, M}:
                    if live > M or live < k:
                        continue
                    assert d+3 <= size-live
                    assert k <= live and d <= k  # opposite sign can be entirely live
                    # Compare with a lower bound on the ambient size.
                    assert size-live <= 2**(min(k, 200)-1)-live
                    cases += 1
    print("trimmed boundaries", cases)


def selected():
    r = 2
    probes = 0
    for t in range(2, 8193):
        if r*r <= t:
            r *= r
        assert r <= t <= r*r
        for a in [1, 2, 5]:
            true, ask = t**a-1, r**(2*a)-1
            assert true <= ask
            for hit in [0, true, true+1, ask, ask+1, None]:
                ok = hit is not None and hit <= ask
                scanned = min(hit, true) if ok else None
                answer = ok and scanned == hit
                assert answer == (hit is not None and hit <= true)
                probes += 1
    print("selected deadline cases", probes)


def gaps():
    # Compare neighboring stages on manageable examples of individual gaps.
    # t_j = r^(j+1) with r a tower term and 2^r the next term.
    count = 0
    r = 65536
    for j in range(1, 201):
        t = r**(j+1)
        assert j*t < 2**r and r**j < t
        assert t > 4*j+10
        length = t*t//2
        assert length+2 <= t*t-1 and length-j-2 > j*t
        assert 2*t.bit_length() <= j*t  # square lies within the trial budget
        # The stage proof handles any previous frozen limit < t. A formatted
        # request with b >= j costs at least (jt+1)*s in binary log length.
        for s, b in product([4, 16, r, 2**r], [1, max(1, j-1), j, j+1, 2*j]):
            factor = b+1 if b < j else j*t+1
            if factor*s <= j*t:
                assert b < j and s <= r and s**b <= r**j < t < length
            count += 1
        # Without the exponent charge, s=4 and b=bit_length(t)+1
        # would reach past the protected length within the same budget.
        b = t.bit_length()+1
        assert b*4 <= j*t and 4**b-1 > length
    print("formatted budgets, underpriced powers", count, 200)


if __name__ == "__main__":
    trimming()
    selected()
    gaps()
