"""Exact checks for the candidate-count and mass argument of controlled.md."""
from fractions import Fraction as F
from itertools import product


def bit(x, i):
    return (x >> i) & 1


def codes():
    # All nonempty subsets of three-bit patterns with more than q labels.
    # tau below one half, including tau large enough to exercise both
    # genuinely absent and present majority words.
    W, q = 3, 2
    counts = {'absent': 0, 'present': 0, 'balanced': 0}
    tests = 0
    for tau in (F(2, 5), F(49, 100)):
        for code in range(1 << (1 << W)):
            labels = [x for x in range(1 << W) if bit(code, x)]
            n = len(labels)
            if n <= q:
                continue
            ones = [sum(bit(x, i) for x in labels) for i in range(W)]
            split = [i for i in range(W) if min(ones[i], n-ones[i]) >= n*tau]
            if split:
                for i in split:
                    assert max(ones[i], n-ones[i]) <= (1-tau)*n
                counts['balanced'] += 1
                continue
            y = sum(1 << i for i, h in enumerate(ones) if h*2 > n)
            counts['present' if y in labels else 'absent'] += 1
            for x in range(1 << W):
                diff = [i for i in range(W) if bit(x ^ y, i)]
                s = len(diff)
                total = 0
                for draw in product(range(W), repeat=q):
                    first = next((i for i in draw if i in diff), None)
                    children = [first] if first is not None else diff
                    if y not in labels and x in labels:
                        assert children
                    for i in children:
                        assert sum(bit(a ^ y, i) for a in labels) < tau*n
                    total += len(children)
                    tests += 1
                miss = F(W-s, W)**q
                assert F(total, W**q) == 1-miss+s*miss
                assert F(total, W**q) <= 1+F(W, q+1)
    assert min(counts.values()) > 0
    print(f"{counts}, {tests} majority comparisons with ordered samples")


def ledger():
    # Use log(K) <= 3w < 4w in both the balanced count and threshold.
    for w in (256, 512, 1024, 4096):
        m = 1 << w
        r = 2*w-1
        h0 = m//(32*r)
        K0 = m**3//w**12
        q = m//(128*r*r)
        tau = F(4*w, q)
        assert w**4+2 <= h0
        assert 0 < tau < F(1, 2)
        assert K0*tau**2 <= q
        h = h0+r*(q+2*(q+1)+2*q)
        assert m-4*r*h >= m//2
        # Check that a fixed small multiple of m²/r² violates both
        # alternatives in (13) with alpha = m^(-3).
        W = m*m//(8192*r*r)
        R = (m-4*r*h)*(m-4*r*h-1)//2
        c = (2*r)*(2*r-1)//2
        assert 4*W*c < R
        loss = 10*8**2 * F(1, m**3)*(1+F(W, q+1))**3
        assert loss < 1
        print(f"w={w}, second alternative RHS {float(loss):.7f}")


if __name__ == "__main__":
    codes()
    ledger()
