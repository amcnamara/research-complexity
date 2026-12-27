"""Cost and polarity controls for binary certificates and the capped horizon."""
from math import isqrt


def mark(n):
    return n.bit_length()


def minimum(k):
    assert k >= 1
    return 1 << (k-1)


def volume(q, k):
    return 1+k*sum((k-1)**j for j in range(q-1))


def arithmetic():
    cases = 0
    for q in range(3, 19):
        for k in range(3, 1025):
            t = volume(q, k)
            assert t <= (q+1)*k**(q-1)
            if k >= 4:
                assert minimum(k) >= 2*k
            if k >= 3:
                assert t >= volume(q-1, k)+k+1
            assert mark(minimum(k)) == k and mark(minimum(k)-1) == k-1
            assert mark(2*minimum(k)-1) == k and mark(2*minimum(k)) == k+1
            cases += 1
    print("volume and binary boundary rows", cases)


def charged_padding():
    # In the old binary prefix construction w=2^t-1 with t>=3.
    # The hub costs k>=w, while at most 2t starts can vote.
    for t in range(3, 257):
        w = (1 << t)-1
        assert 2*t < w
        if t <= 15:
            assert isqrt(w*w) == w
            n = minimum(w)
            assert mark(n-1) == w-1 and mark(n) == w
            assert mark(n) > 2*t
    print("old hub checks", 254)


def compressed_cores():
    # At a positive size count an isolated truth once with weight I.
    # A marker can use the other two isolated points at rank three.
    rows = 0
    for n in range(1, 257):
        k = mark(n)
        for m in range(n+1):
            i = n-m
            for live_yes in {0, m, min(m, k), max(0, m-k)}:
                for iso in (False, True):
                    yes = live_yes + i*iso
                    if min(yes, n-yes) >= k:
                        assert m >= k
                        if live_yes in (0, m):
                            assert i >= k
                    rows += 1
    # Treating the representative isolates as the entire population loses a yes.
    n, m = 128, 8
    assert mark(n) == m and min(n-m, m) >= mark(n) > min(3, m)
    print("weighted sign rows", rows)


def filtered():
    counts = corrected = no_scan = 0
    # Simulated successful sizes, with length-dependent delay, on a
    # compressed scale. Search the original sizes *only* after a yes.
    sizes = [1, 2, 3, 7, 8, 17, 31, 32, 33, 63, 64, 65]
    for mask in range(1 << len(sizes)):
        hits = [s for j, s in enumerate(sizes) if mask >> j & 1]
        for u in range(68):
            counts += 1
            query = bool(u) and any((mark(x)+1)**3 <= (mark(u)+2)**3-1 for x in hits)
            if not query:
                no_scan += 1
                assert not any(x <= u for x in hits)
                continue
            assert hits
            result = False
            for j in range(1, u+1):
                assert j <= hits[0]
                if j in hits:
                    result = True
                    break
            assert result == (hits[0] <= u)
            corrected += not result
    print("synthetic inclusions, corrected, no scan", counts, corrected, no_scan)


if __name__ == "__main__":
    arithmetic()
    charged_padding()
    compressed_cores()
    filtered()
