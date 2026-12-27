"""Finite checks of CLOCK grammar weights and scale equations. No execution of tables."""

from collections import Counter
from fractions import Fraction
from itertools import product


def grammar(bits):
    """Parse a complete unary joint table without interpreting any instructions."""
    if not bits.endswith("0"):
        return False
    data = [len(run) for run in bits[:-1].split("0")]
    if len(data) < 4:
        return False
    q, t, alphabet, rows = data[:4]
    size = 2 + 3*t
    if not (q >= 1 and t >= 1 and alphabet >= 3 and len(data) == 4 + rows*size):
        return False
    for i in range(4, len(data), size):
        if data[i] >= q-1 or data[i+1] >= q:
            return False
        for j in range(i+2, i+size, 3):
            if max(data[j:j+2]) >= alphabet or data[j+2] > 2:
                return False
    return True


def lengths():
    # Complete exhaustive table counts, including leading zero fields.
    hist = Counter()
    for k in range(1, 20):
        for start in product("01", repeat=k-1):
            if grammar("".join(start) + "0"):
                hist[k] += 1
    assert hist[9] == 1
    assert grammar("101011100") and not grammar("1010111000")
    assert grammar("1101011101000000")  # one row on one tape
    assert not grammar("1101011101000001110")  # out-of-range move
    z = Fraction(101, 200)
    u = z / (1 - z)
    v = z + z*z + z**3
    assert 0 < u*u*v < u**4*v < 1
    assert sum(n * z**k for k, n in hist.items()) <= u**4
    tau = 1/(2*z)
    for k, n in hist.items():
        assert Fraction(n, 2**k) <= (u**4)*tau**k
    return hist


def tails(hist):
    # Complement of (k+1)2^a <= h at fixed ell,k. Consecutive legal a differ
    # by two. The exact remaining mass is less than twice its first term.
    cases = 0
    for ell in range(2, 161):
        for k in hist:
            room = ell - 2*k - 2
            for h in (2*ell, 6*ell+3, 22*ell+7):
                words = 0
                for a in range(room % 2, room+1, 2):
                    if (k+1)*(1 << a) > h:
                        words += 1 << ((room-a)//2)
                if room >= 0:
                    assert h * words**2 <= 4*(k+1)*(1 << room)
                    cases += 1
    return cases


def losses():
    cases = 0
    for p, k, h0, a0 in product((2, 4, 26), (9, 16, 111), (0, 17), (1, 8, 63)):
        for ell in range(2*k+a0+6, 2*k+a0+86):
            a = a0 + (ell-a0) % 2
            r = (ell-2-a)//2-k
            h = p*ell+h0
            log_q = (ell-2*k-1) + (p-1)*ell - 2
            assert r >= 2 and 2*r+2*k+a+2 == ell
            assert 2*(log_q+r-3-h) == ell-6*k-a-14-2*h0
            cases += 1
    return cases


if __name__ == "__main__":
    hist = lengths()
    print("Valid tables by length", dict(hist))
    print("Short history tail inequalities", tails(hist))
    print("Paired log losses", losses())
