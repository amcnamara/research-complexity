"""Exact small square checks and one finite cap certificate. Standard library only."""
from fractions import Fraction as F
from math import comb


class Square:
    """One bit per edge. Error masks suffice for any fixed underlying word."""

    def __init__(self, side):
        self.side = side
        self.edges = []
        self.rim = self.weak = 0
        lookup = {}
        # Interior edges come first. Their strong copies use the same low bits.
        for rim in (False, True):
            for i in range(side):
                for j in range(side):
                    u = i * side + j
                    for d, fits, fixed in ((1, j + 1 < side, i), (side, i + 1 < side, j)):
                        if not fits or (fixed in (0, side - 1)) != rim:
                            continue
                        bit = 1 << len(self.edges)
                        self.edges.append((u, u + d))
                        lookup[u, u + d] = bit
                        if rim:
                            self.rim |= bit
                        else:
                            self.weak |= bit
        assert self.rim.bit_count() == 4 * (side - 1)
        assert self.weak.bit_count() == 2 * (side - 1) * (side - 2)
        self.faces = []
        for i in range(side - 1):
            for j in range(side - 1):
                a = side * i + j
                b, c, d = a + 1, a + side, a + side + 1
                self.faces.append(lookup[a, b] | lookup[a, c] | lookup[b, d] | lookup[c, d])
        self.paths = [0]
        for u in range(1, side * side):
            parent = u - (1 if u % side else side)
            self.paths.append(self.paths[parent] | lookup[parent, u])

    def repair(self, light, strong):
        """Repeatedly refresh the first failing face with an unrefreshed edge."""
        assert light & ~self.weak == 0
        errors, done = light | (strong & self.rim), self.rim
        history = []
        while True:
            bad = [i for i, f in enumerate(self.faces) if (f & errors).bit_count() % 2]
            if not bad:
                break
            face = next((i for i in bad if self.faces[i] & ~done), None)
            if face is None:
                return None, (done & self.weak).bit_count(), history
            f = self.faces[face]
            history.append(face)
            assert len(set(history)) == len(history)
            errors = (errors & ~f) | (strong & f)
            done |= f
        # Integrate from a correct anchor and verify every unused edge too.
        word = sum(((path & errors).bit_count() % 2) << i for i, path in enumerate(self.paths))
        for t, (u, v) in enumerate(self.edges):
            assert (((word >> u) ^ (word >> v) ^ (errors >> t)) & 1) == 0
        return word, (done & self.weak).bit_count(), history


def floor8(x):
    n = 10**8 * x.numerator // x.denominator
    return f"{n // 10**8}.{n % 10**8:08d}"


def perfect_repairs(side):
    sq = Square(side)
    n = sq.weak.bit_count()
    counts = [0] * (n + 1)
    repairs = [0] * (n + 1)
    missed = None
    for light in range(1 << n):
        r = light.bit_count()
        word, k, history = sq.repair(light, 0)
        assert word is not None and k <= 4 * r
        assert all(not (word >> v) & 1 for v in range(side * side)
                   if v // side in (0, side-1) or v % side in (0, side-1))
        counts[r] += int(word != 0)
        repairs[r] += k
        # Rival: refresh only the union of initially failing faces.
        fixed = 0
        for f in sq.faces:
            if (f & light).bit_count() % 2:
                fixed |= f
        left = light & ~fixed
        if any((f & left).bit_count() % 2 for f in sq.faces):
            item = (r, light, left, history)
            missed = min(missed, item) if missed else item
    assert counts[:5] == [0, 0, 0, 0, (side-2)**2]
    assert missed is not None and missed[0] == 3
    print("side", side, "wrong outputs by initial weight", counts)
    print("refresh counts by weight", repairs, "first single-round miss", missed)
    if missed:
        for mask in missed[1:3]:
            print("edges (row-major site numbers from zero)",
                  [e for i, e in enumerate(sq.edges) if mask >> i & 1])


def all_noisy():
    """3 by 3, thresholds one for light and three for all other votes."""
    sq = Square(3)
    n, e = sq.weak.bit_count(), len(sq.edges)
    den = 4**n * 28**e
    bad, refresh, mass = 0, 0, 0
    risks = [0] * 9
    for strong in range(1 << e):
        for light in range(1 << n):
            w = 3**(n-light.bit_count()) * 27**(e-strong.bit_count())
            mass += w
            word, k, hist = sq.repair(light, strong)
            assert k <= 4 * len(hist) <= 8 * (light.bit_count() + strong.bit_count())
            refresh += w * k
            bad += w * int(word is None)
            # Inconsistency gives a fair default. Otherwise include anchor error 1/28.
            for v in range(9):
                risks[v] += w * (14 if word is None else 27 if word >> v & 1 else 1)
    assert mass == den
    risks = [F(x, 28*den) for x in risks]
    mean = n + 6 * F(26, 28) * (9 + F(refresh, den))
    print("3x3 noisy", "inconsistent", F(bad, den), "refresh", F(refresh, den),
          "mean reads", mean, floor8(mean))
    print("raw risks", *(floor8(p) for p in risks))
    print("worst raw", max(risks), "sites", [i for i, p in enumerate(risks) if p == max(risks)])

def finite_cap():
    """Full report and cap at the smallest allowed side. Rational upper bounds."""
    b, m, q = 20, 400, 52
    # q = floor(m * (5/3 + 1/20 - log2(3))).
    a = 103 * m - 60 * q
    assert 2**(a-60) < 3**(60*m) <= 2**a

    # Independent uniform covering list. Bound P(no centre in ball)
    # by (1 + 2^q * volume / (64 * 2^m))^(-64).
    volume = 0
    # Round each probability bound UP to a multiple of 2^-64.
    scale = 1 << 64
    tails = 0
    for j in range(m):
        volume += comb(m, j)
        num, den = 64 << m, (64 << m) + (volume << q)
        tails += (scale * num**64 + den**64 - 1) // den**64
    compression = F(tails, m*scale)

    light, strong, anchor = 4, 12, 6
    p = F(1, 1+3**light)
    assert 4*p <= F(1, 2)
    loops = 10 * (4*p)**4
    e = 2*b*(b-1)
    weak = e - 4*(b-1)
    high = F(1, 1+3**anchor) + F(e, 1+3**strong)

    # All possible votes run to a positive score, including unused copies.
    # Failure to reach the sum of the thresholds by cap implies the endpoint
    # is below that sum in a continuing sequence of correctness signs.
    cap = 25000
    need = light*weak + strong*e + anchor
    last = (cap + need - 1)//2
    term = 1
    weight = term
    for i in range(1, last+1):
        term = term * 3 * (cap-i+1) // i
        weight += term
    assert term == (3**last) * comb(cap, last)
    tail = F(weight, 4**cap)
    total = compression + loops + high + tail
    assert total < F(1, 3)
    print("20x20", "q", q, "cap", cap, "sum of thresholds", need)
    print("compression, cycle, strong incl anchor, timeout, sum of upper bounds",
          *(floor8(x) for x in (compression, loops, high, tail, total)))


if __name__ == "__main__":
    perfect_repairs(3)
    perfect_repairs(4)
    all_noisy()
    finite_cap()
