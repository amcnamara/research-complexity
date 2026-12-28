"""Fixed-frame checks, adverse counts and arithmetic controls for the extra area."""
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import sys

clock = Path(__file__).resolve().parents[1]/"l2-clock"
assert sha256((clock/"controls.py").read_bytes()).hexdigest() == (
    "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c")
sys.path.insert(0, str(clock))
from controls import check_trace, fields, pack, parse, rejects_parse, ticks


def frames():
    accepted, dead, invalid = [fields(q, 1, 3, 0) for q in (1, 2, 0)]
    initial = pack(accepted, "", 0)
    star = int("1"+initial, 2)
    assert accepted == "101011100" and star == 2095800
    assert check_trace(initial, [])
    assert rejects_parse("") and rejects_parse(pack(invalid, "", 0))
    assert not check_trace(pack(dead, "", 0), [])
    # Nonempty trace at the inclusive one-step limit.
    one = fields(2, 1, 3, 1)+fields(0, 1, 0, 0, 1)
    assert check_trace(pack(one, "", 0), [0])
    total = 0
    for L in (23, 131, 4*2**32+65):
        for d in (2, 3, 8, 17):
            R = (L*ticks(star, d)+1)**2
            assert (2*L+1)**2 < R
            p = 2*d
            C = (p+8)*2**(p-1)
            beta = max(R, 4*(C+p)).bit_length()
            for e in (accepted, dead, invalid, one):
                for word in ("", "0", "0010111"):
                    t0 = len("1"+pack(e, word, 0))
                    marks = [t0]
                    for _ in range(7):
                        marks.append(2*(p*marks[-1]+beta))
                    width = marks[-1]
                    assert width > beta+1
                    for t in marks[:-1]:
                        G = p*t+beta
                        assert 2*G <= width and width-t >= beta
                        assert beta+width-G+(p-1)*width == p*(width-t)
                        assert beta+(p-1)*width == G-t+(p-1)*(width-t)
                    # Check concrete, shorter controls without allocating
                    # the long padded words or claiming their isolation here.
                    a = beta+2
                    raw = pack(e, word, a)
                    if e == invalid:
                        assert rejects_parse(raw)
                    else:
                        assert parse(raw)[1:] == (word, a)
                    j = int("1"+raw, 2)
                    W = L*ticks(j, d)+1
                    assert W > R and W**2 < W**2+R-1 < W**2+R < W*(W+1)
                    assert ((W**2+R) % L) == 2
                    total += 1
    print("fixed index", star, "symbolic padding and direct controls", total)


def counts():
    # Relax the genuine-sum test to a residue. Allow all silent shapes.
    # Include every isolate count, even if the unused nonisolate count is one.
    total = 0
    for c in range(5, 20, 2):
        B = (c-1)//2
        L = 4*c+1
        M = (L+1)**2+(2*L+1)**2
        N = c*M+B
        D = c+B-1
        for m in range(M-3, M+4):
            for q in range(4*c+2):
                spare = 2*N+q-2*c*m
                for z in range(1, spare+1):
                    for loss in (0, c-1, c, 2*c-2):
                        if loss == 0 and (not q or (m-q) % L):
                            continue
                        if loss == c-1 and not q or loss == 2*c-2 and q < 2:
                            continue
                        total += 1
                        b = c*m-q-loss+int(z == 1)
                        short = N-b
                        assert short >= 0
                        if short <= D:
                            assert m == M
                            if loss == 0:
                                assert q == 2 and short >= B+1
                            else:
                                assert (loss, q) in ((c-1, 1), (c, 0))
                                assert short == D and z == 1
        assert 2*c*M-2+1+c == 2*N
        assert N-(c*M-1) == B+1
        assert N-(c*M-c) == D+1
    print("relaxed count tuples", total)


def comparison():
    # Small residue models test only the count implications, never the
    # many-summand asymptotic or the size constants of the universal table.
    counts = [0, 0]
    tests = 0
    for c in range(5, 36, 2):
        B = (c-1)//2
        for L in (4*c+1, 4*c+3, 6*c+1, 8*c+3):
            for d in (2, 3):
                f = (1-L)**2
                g = gcd(*((L*(i**d+2*i-1)+1)**2-f for i in range(1, 2*d+1)))
                Q = [{(w*w+a*w) % g for w in range(g)} for a in range(3)]

                def hit(t, p, x):
                    return any((1+(t-s)*f) % g in Q[a]
                               for s in range(2*p, x+p+1) for a in range(3)
                               if s+(a == 2)+(s == 2*p+1) <= x+p)

                def covered(t, x):
                    return all(hit(t, c-h, x) for h in range(x+2-t, c))

                front = hit(2, B, B+1)
                counts[int(front)] += 1
                assert front == any((1+(3-c)*f) % g in q for q in Q)
                for x in range(B+2, c):
                    assert not covered(2, x) or covered(1, x)
                    assert not covered(1, x-1) or covered(2, x)
                    tests += 1
    assert min(counts) > 0
    print("next-remainder misses and hits", counts, "coverage comparisons", tests)


def ceiling():
    count = 0
    for d in range(2, 21):
        s0 = 2000*d*4**d
        for k in range(32, 128, 2):
            eta, J = 2*k+1, 2**(k//2+1)
            L = J*J+eta
            f = (1-L)**2
            g = gcd(*((L*(i**d+2*i-1)+1)**2-f for i in range(1, 2*d+1)))
            # Test at the weakest B bound used in the estimate.
            B = 1000*(s0+eta+1)
            c = 2*B+1
            Y = isqrt(9*eta*c-1)+1+5*eta+2
            x = B+Y
            assert Y <= B
            for t in (1, 2):
                for p in (1, s0//2, c-x-(2-t)):
                    Z = max(s0+3, 2*p+2)
                    r = isqrt((Z-t-2)//eta)+1
                    if L % 3 == 0:
                        r += int(r % 3 == 0)
                    if L % 3 == 2:
                        r += -r % 3
                    s = t+1+eta*r*r
                    assert Z <= s <= x+p
                    assert any(((J*r+m*L)**2-1-(t-s)*f) % g == 0 for m in range(9))
                    count += 1
    print("common upper bound controls", count)


if __name__ == "__main__":
    frames()
    counts()
    comparison()
    ceiling()
