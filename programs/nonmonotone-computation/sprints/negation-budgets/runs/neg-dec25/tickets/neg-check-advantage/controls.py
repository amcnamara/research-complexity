"""Finite falsification controls. All comparisons below use exact integers."""
from fractions import Fraction as F
from itertools import product


def signed_switch():
    # Calibration switch only at the parameters used for the universal question.
    cases = boundaries = errors = 0
    for p in range(2, 10):
        k = 1 << p
        H, e = 2*k, k-1
        for rank, answer in product(range(k), (0, 1)):
            failed = 0
            for z in range(H):
                u = 2*rank+z
                result = u+2*answer >= 2*H-e or (u < H and u+2*answer >= H-e)
                assert result == (u % H+2*answer >= H-e)
                failed += result != answer
                cases += 1
                boundaries += u in (H-1, H)
            assert failed == e and H-2*failed == 2
            errors += failed
    print("pinned switch words, wrap boundaries, errors", cases, boundaries, errors)


def empirical():
    cases = 0
    for J in range(1, 47):
        for E in range((J+1)//2):
            W = J-2*E
            for V in range(J+1):
                j = V//W
                for Y in (0, E, E+W, J):
                    for i in {0, j, j+1, max(0, j-1), J//W}:
                        odd = V >= (i+1)*W or (V >= i*W and V+Y >= (i+1)*W+E)
                        assert odd == (2*j+(Y > E) >= 2*i+1)
                        cases += 1
    print("empirical odd cuts including tied thresholds", cases)


def deletion():
    # Test positive extension with a deliberately arbitrary off-layer base
    # among ALL increasing tables matching the starting layer, for n<=4.
    cases = adversarial = 0
    for n in range(1, 5):
        points = range(1 << n)
        inc = []
        pred = [[x & ~(1 << i) for i in range(n)] for x in points]
        for bits in range(1 << (1 << n)):
            val = [(bits >> i) & 1 for i in points]
            if all(val[j] <= val[i] for i in points for j in pred[i]):
                inc.append(val)
        for a in range(n):
            base = [x for x in points if x.bit_count() == a]
            for f, assumed in product(inc, repeat=2):
                if any(f[i] != assumed[i] for i in base):
                    continue
                h = assumed
                for b in range(a+1, n+1):
                    next_h = []
                    for x in points:
                        d = sum(h[j] for j in pred[x])
                        hot = (x.bit_count() > b or x.bit_count() == b and f[x])
                        next_h.append(int(hot or d >= n-b+1))
                        if a <= x.bit_count() <= b:
                            assert f[x] == next_h[-1]
                            adversarial += (f[x] != h[x])
                            cases += 1
                    assert all(next_h[j] <= next_h[i] for i in points for j in pred[i])
                    h = next_h
    print("band checks, corrections of actual old errors", cases, adversarial)


def lengths():
    # Both sides of powers for the length, the bit length and its successor.
    checked = losses = wires = 0
    for p in range(4, 130):
        for n in (2**p-2, 2**p-1, 2**p, 2**p+1):
            width = n+2
            L = n.bit_length()-1
            r = L.bit_length()-1
            l = width.bit_length()-1
            for k in (0, 1, 3, 7):
                if k > L:
                    continue
                D = 2**(k+1)
                neg = (width-1)//D
                # The extra bit in D avoids the next-power-of-two obstruction.
                losses += ((width-1)//(D//2)).bit_length() > l-k
                assert neg.bit_length() <= l-k
                wires += 1
            for src, dst in product((-4, 0, 1, 4), repeat=2):
                if L-r-dst < 0:
                    continue
                s = max(0, 1+dst-src)
                b = max(2, (1 << s)-1)*L
                bigL = l+b
                bigr = bigL.bit_length()-1
                assert bigr >= r+s
                assert max(bigL-bigr-src-b, 0) <= L-r-dst
                checked += 1
    print("lengths, source tests, shorter-band budget failures", checked, wires, losses)


def tails():
    # Four cheap draws with distinct error points, plus a rare
    # expensive correct draw. f(x)=the top point on four bits.
    # Use singleton defects on the weight-three points, each from dropping one input
    # of the four-way AND. Redundant AND gates give the rare draw its cost.
    N, B = 4, 32
    m = (N+2)*B*B
    defects = (7, 11, 13, 14)
    tiny = F(1, 2**130)
    law = [(i, (1-tiny)/4, 2) for i in defects]
    law.append((None, tiny, 3 + 2**130))
    assert sum(p for _, p, _ in law) == 1
    mean = sum(p*c for _, p, c in law)
    assert mean < 4
    t = F(1, B)
    q = 1-t*t
    avg = 1+4*t*t
    for x in range(1 << N):
        assert sum(p for i, p, _ in law if x != i) >= F(1, 2)+4*t
        assert sum(p*avg*((1+t) if x == i else 1/(1+t)) for i, p, _ in law) <= q
    assert (1+4*t*t)**B >= (1+t)**2
    assert 2**N * q**m <= F(1, 4)
    assert max(c for _, _, c in law) > 4*m*mean
    # With the rare ballot omitted, equal multiplicities suffice here.
    assert m%4 == 0 and m//4*3 > m//2 + m//B
    print("heavy draw cost exceeds the total budget, sample length", m)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    signed_switch()
    empirical()
    deletion()
    lengths()
    tails()
