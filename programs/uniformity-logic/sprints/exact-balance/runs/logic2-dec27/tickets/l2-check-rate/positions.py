"""Sparse positions, arbitrary populations and unary field charges only."""

from bisect import bisect_right
from fractions import Fraction
from itertools import product


def u(i):
    return "1"*i + "0"


def frame(word):
    return u(len(word)) + word


def fields(*args):
    return "".join(map(u, args))


def tables():
    # Syntactic labels. No transition is executed.
    for q, t, v in product(range(1, 4), range(1, 4), range(3, 6)):
        yield fields(q, t, v, 0)
    row = fields(0, 1, 0, 0, 1)
    for copies in (1, 2):
        yield fields(2, 1, 3, copies) + row*copies


def events(ell, e, kind):
    # All, none or endpoints with repeated occurrences. Keep a set per bin.
    base = "1" + frame(e)
    width = ell+1-len(base)
    out = {}
    for j in range((width-1)//2+1):
        a = width-2*j-1
        if kind == "all":
            words = range(1 << j)
        elif kind == "first and last":
            words = (0, 0, (1 << j)-1, (1 << j)-1)
        else:
            words = ()
        for w in words:
            word = format(w, f"0{j}b") if j else ""
            idx = int(base + frame(word) + "1"*a, 2)
            out[idx] = j
    return out


def check_band(ell, c, d, kind):
    J, p = 1 << ell, 2*d
    G = J**(p-1)
    # S(2J) <= cap J^p and S'(x) <= p cap G for J <= x <= 2J.
    cap = 2*c*(8+4**d)**2
    offset = cap.bit_length()
    X = 1 << (p*ell+offset)

    def size(x):
        return 2*c*(2*x+4+(x+2)**d)**2

    assert size(2*J) < X
    bins, points = [], []
    for e in tables():
        k = len(e)
        if 2*k+2 > ell:
            continue
        D = 1 << (ell-2*k-1)
        A = int("1"+frame(e), 2)*D
        assert J <= A and A+2*D <= 2*J
        hits = events(ell, e, kind)
        slots = sorted(size(x) for x in hits)
        assert len(slots) == len(set(slots))
        bins.append((A, D, k, slots))
        points.extend(slots)
        for x, j in hits.items():
            assert A <= x < A+D
            assert A+D-x <= D >> j
            assert G <= size(x+1)-size(x) <= p*cap*G
            assert size(A+D)-size(x) <= p*cap*G*(D >> j)
    points.sort()
    assert len(points) == len(set(points))
    assert sum(D for _, D, _, _ in bins) <= J
    total = clipped = windows = tight = tiny = 0
    last = J
    for A, D, k, slots in sorted(bins):
        assert last <= A
        last = A+D
        a, b = size(A), size(A+D)
        total += sum(b-x for x in slots)
        # Integrate a delayed jump independently, at several horizon cuts.
        cuts = {a, b, b+1, X}
        if slots:
            cuts.update((slots[0], slots[0]+1, slots[-1], slots[-1]+1))
        for stop in cuts:
            knots = sorted({a, min(b, stop)} | {x for x in slots if x < stop})
            area = sum((y-x)*bisect_right(slots, x)
                       for x, y in zip(knots, knots[1:]))
            assert area == sum(min(stop, b)-min(stop, x) for x in slots)
            clipped += 1
        if D == 2:
            assert len(slots) <= 1 and k+1 <= ell
            tiny += 1
            continue
        Q = D*G//4
        assert a+Q <= b and b+Q <= X
        assert a+Q <= size(A+D//4) and b+Q <= size(A+D+D//4)
        # Monotonicity between the extremes covers all Q offsets.
        count = lambda x: bisect_right(points, x)
        for x in (a, b):
            assert count(x-1) == count(x) == count(x+Q-1)
        assert count(b)-count(a) == len(slots)
        # Unit noise at the first left entry and the last right entry.
        # Opposite signs achieve equality. This test precedes rounding.
        noise = {a: -1, b+Q-1: 1}
        signed = sum(v*((b <= x < b+Q)-(a <= x < a+Q))
                     for x, v in noise.items())
        mean = Fraction(sum(map(abs, noise.values())), X)
        gain = Fraction(signed, Q)/mean
        assert gain == 1 << (offset+2*k+3)
        windows += 1
        tight += bool(slots and slots[0] == size(A+D//4))
    assert total <= (ell+1)*p*cap*G*J
    return windows, clipped, tight, tiny, len(points)


def locations():
    counts = [check_band(ell, c, d, kind)
              for ell in range(20, 45)
              for c, d in ((1, 1), (3, 2), (5, 5))
              for kind in ("all", "none", "first and last")]
    return tuple(map(sum, zip(*counts)))


def charges():
    z = Fraction(101, 200)
    v, w = z/(1-z), z+z*z+z**3
    assert v*v*w < v**4*w < 1
    tests = 0
    triples = [fields(*row) for row in product(range(3), repeat=3)]
    for s in (0, 1, 2):
        # One input, two copies of each possible blank-work column.
        # Include the zero-row case and a header with unused letters.
        cols = ["".join(seq) for seq in product(triples, repeat=s)]
        for n in sorted({1, len(cols)//2+1, len(cols)}):
            t = 1+2*n
            k = (len(fields(2, t, 100, s)) + s*len(fields(0, 1, 0, 0, 1))
                 + 2*sum(map(len, cols[:n])))
            kept = len(set(cols[:n]*2))+1
            assert kept == n+1
            for L in range(1, 129):
                a = (1 << (L-1))-1
                assert L == (a+1).bit_length()
                small = (1 << (L//4+1))+1
                assert kept*L <= 4*k+small*L
                assert (small*L+L*L)**2 <= 32**2*(a+2)
                tests += 1
    return v**4*w, tests


def endpoints():
    # epsilon = 1/4. Use exactly k = log2(R)/4 and a = 5k or 0.
    # Invert the two segments of the charge separately, with -1 for no hit.
    checks = inclusive = 0
    for k, b in product(sorted(set(map(len, tables())) | {64, 128}), (2, 3, 9)):
        r = (1 << (4*k))-1
        D = 1 << b
        for a in (0, 5*k-1, 5*k):
            assert (1 << (4*a)) <= (r+1)**5
            H = 1 << a
            B = H*D
            for j in sorted({r-2, r-1, r, r+1, r+(a+b)//2}):
                M = 1 << (2*(r-j)+a+b)
                for start in (B//2, 3*B//2):
                    for extra in sorted({0, 1, B//4-1, B//4}):
                        P = start+extra
                        n, m = divmod(P, D-1)
                        if M < P:
                            last = -1
                        elif M < P+n+D-m:
                            last = min(n, M-P)
                        else:
                            last = n+1+(M-P-n-D+m)//D
                        expected = -1
                        if j < r or (j == r and start == B//2):
                            expected = H << (2*(r-j))
                        assert last == expected
                        if last >= 0:
                            inclusive += last*D == M
                        checks += 1
    return checks, inclusive


if __name__ == "__main__":
    print("Windows, clipped integrals, tight quarters, tiny bins, points",
          locations())
    print("Row bound and column charges", charges())
    print("Logarithmic cap checks and inclusive endpoints", endpoints())
