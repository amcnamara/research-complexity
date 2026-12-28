"""Finite checks of the residue, budget and interval estimates in the notes."""
from fractions import Fraction
from math import gcd, isqrt


def admissible(c, x, h, step, s, loss):
    v = h-c*step
    spare = 2*v+s+1
    return spare >= 1 and v+s+loss+int(spare == 2) <= x


def cost_checks():
    count = 0
    for c in range(3, 20, 2):
        for x in range(c):
            for h in range(c):
                for step in (0, 1):
                    for s in range(4*c+1):
                        corners = s+1
                        spare = 2*(h-c*step)+corners
                        # Explicitly allow every possible number of isolates.
                        # Exactly one leftover nonisolate is impossible.
                        vote = max((int(z == 1) for z in range(1, spare+1)
                                    if spare-z != 1), default=None)
                        for loss in (0, 1):
                            count += 1
                            ok = admissible(c, x, h, step, s, loss)
                            assert ok == (vote is not None and
                                          h-c*step+corners+c-1+loss-vote <= c-1+x)
                            if step:
                                p = c-h
                                assert ok == (2*p <= s and
                                              s+loss+int(s == 2*p+1) <= x+p)
                            if not step and s >= 2 and loss == 0:
                                assert ok == (s+h <= x)
    print("rectangle budgets", count)


def value(t, L, d):
    return (1+L*(t**d+2*t-1))**2


def divisor(L, d):
    f = value(0, L, d)
    g = gcd(*(value(t, L, d)-f for t in range(1, 2*d+1)))
    assert g % L == 0 and 9*L % g == 0
    assert L % 3 == 1 or 3*L % g == 0
    assert d % 2 or g == L
    assert d % 2 == 0 or L % 3 != 1 or f % 9 == g % 9 == 0
    assert all((value(t, L, d)-f) % g == 0
               for t in (-47, -1, 2*d+1, 5*d+5, 1234))
    return g


def square_count(lower, L, eta, R, d, g):
    # Choose the first permissible count in the proof's progression.
    t = isqrt((lower-3)//eta)+1
    assert 2+eta*(t-1)**2 < lower <= 2+eta*t*t
    if L % 3 == 0:
        t += int(t % 3 == 0)
    elif L % 3 == 2:
        t += (-t) % 3
    s = 2+eta*t*t
    target = 1+(1-s)*value(0, L, d)
    assert (target-(R*t)**2) % L == 0
    assert any(((R*t+j*L)**2-target) % g == 0 for j in range(9))
    return s


def constants():
    count = 0
    residues = {(v*v+a*v) % 9 for a in range(3) for v in range(9)}
    assert residues == set(range(9))-{5}
    for d in range(2, 41):
        P = 2*d
        s0 = 1000*P*2**P
        nu = Fraction(4*P+1, 8*P-4)
        delta = Fraction(1, 100)
        assert nu > Fraction(1, 2) and (2*P-2)*nu < P-Fraction(1, 4)
        assert (2*P-1)*nu == P+Fraction(1, 4)
        assert (s0-32*P)*delta/2**P > 2*P
        assert 32*P*(Fraction(1, 4)-3*delta) > 2*P
        assert 2*P*(3*(d+2))**2 < s0
        for k in range(32, 160, 2):
            # Arithmetic controls. No claim that each k would be chosen at d.
            R = 2**(k//2+1)
            eta = 2*k+1
            L = R**2+eta
            g = divisor(L, d)
            B = 55296*18**d*(k+8)
            assert B >= 1000*(s0+eta+1)
            assert s0+3 <= square_count(s0+3, L, eta, R, d, g) <= B
            assert 2*B+6 <= 2*square_count(B+3, L, eta, R, d, g) <= 3*B
            count += 1
    print("parameter checks", count, "missing mod 9", set(range(9))-residues)


def frames():
    e = "10"+"10"+"1110"+"0"
    assert len(e) == 9
    count = 0
    for m in range(14):
        prefix = "1"+"1"*len(e)+"0"+e+"1"*m+"0"
        first = int(prefix+"0"*m, 2)+2
        for i in range(2**m):
            bits = bin(i)[2:].zfill(m) if m else ""
            index = int(prefix+bits, 2)
            assert index.bit_length() == 2*m+21
            assert index+2 == first+i
            count += 1
    print("immediate frames", count)


def cover():
    # Exhaust all starting residues and targets at small odd stretches.
    # Translation by the initial count times f lets the interval start at zero.
    from math import ceil, sqrt
    cases = 0
    for L in range(3, 202, 2):
        for d in (2, 3, 5, 6):
            g = divisor(L, d)
            if d % 2 and L % 3 == 1:
                continue
            f = value(0, L, d)
            length = 4+ceil(6*sqrt(g))
            for target in range(g):
                start = 0 if g == L else next(
                    m for m in range(3) if (target-m*f) % 3 == 0)
                raw = (target-start*f) % g
                step = 1 if g == L else 3
                side = (isqrt(raw)//step)*step
                count = start+raw-side**2
                assert 0 <= count < length
                assert (count*f+side**2-target) % g == 0
                cases += 1
    print("covering residues", cases)


if __name__ == "__main__":
    cost_checks()
    constants()
    frames()
    cover()
