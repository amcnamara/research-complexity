"""Input and valuation controls for the fixed layout, no history search."""
from hashlib import sha256
from pathlib import Path
import sys

clock = Path(__file__).resolve().parents[1] / "l2-clock"
digest = "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c"
assert sha256((clock / "controls.py").read_bytes()).hexdigest() == digest
sys.path.insert(0, str(clock))
from controls import fields, frame, check_trace, pack, ticks


def val(n):
    assert n > 0
    return (n & -n).bit_length()-1


def ceiling(e):
    return int("1" + frame(e), 2)+1


def immediate(E=9):
    assert E >= 9
    return fields(1, 1, E-6, 0)


def period():
    # A four-phase walk-length constraint, used only as an adverse test.
    # One state records elapsed length mod 4. An edge may also enter a
    # terminal when the next residue is in the scheduled image.
    words = [pack(immediate(), s, 0) for s in ("00", "01", "10", "11")]
    assert all(check_trace(y, []) for y in words)
    indices = [int("1"+y, 2) for y in words]
    assert indices == list(range(33532824, 33532828))
    for d in (2, 3, 6, 7):
        residues = {ticks(i, d) % 4 for i in indices}
        assert residues == ({2, 3} if d % 2 == 0 else {0, 2, 3})
        reachable = [{0}]
        for _ in range(13):
            out = {(i+1) % 4 for i in reachable[-1] if i != 4}
            reachable.append(out | ({4} if out & residues else set()))
        assert reachable[1:5] == reachable[5:9] == reachable[9:13]
        assert reachable[1] != reachable[3]
        for j in range(1, 100):
            assert 4 in reachable[1 + (ticks(j, d)-1) % 4]
    print("period 4, 4 consecutive accepted indices, 396 scheduled lengths")


def even_valuations():
    count = 0
    maximum = 0
    for move in (0, 1, 2):
        for m in range(8):
            for x in range(0, 2**m, 2):
                bits = format(x, f"0{m}b") if m else ""
                scan = 1 + int(bits[0]) if m else 0
                e = fields(2, 1, 3, 1, 0, 1, scan, 0, move)
                y = pack(e, bits, 0)
                assert check_trace(y, [0]) == (move != 0)
                i = int("1"+y, 2)
                assert i % 2 == 0 and i.bit_length() % 2 == 1
                for d in (2, 3, 7):
                    order = val(ticks(i, d)+1)
                    assert order <= 1+max(m, 4)
                    assert 2*order < i.bit_length()
                    count += 1
                    if m == 0 and d == 2:
                        maximum = max(maximum, order)
    assert maximum == 5
    print("even-index checks", count, "empty input d=2 maximum valuation", maximum)


def description(q, k, r):
    # One joint row accepts words starting in 0, including the test wrapper.
    return fields(q, k, r, 1, 0, q-1, 1, 1, 1) + fields(0, 0, 1)*(k-1)


def choose(q, k, p):
    base = 4*p
    es = [description(q, k, r) for r in range(base, base+4)]
    assert any(ceiling(e) % 3 for e in es[:2])
    for e, f in zip(es, es[2:]):
        assert (ceiling(e)-ceiling(f)) % 3 == 0
    for e in es:
        E = len(e)
        if ceiling(e) % 3 and (2*E+1) % (2*p-1):
            assert 2**(E+1) >= 16*p
            assert check_trace(pack(e, "010", 0), [0])
            return e
    raise AssertionError("no legal description")


def advance(t, rounds, p):
    C = (p+8)*2**(p-1)
    B = (5*(C+p)).bit_length()
    assert 2**B > 5*(C+p)
    for _ in range(rounds):
        t = 2*(p*t+B)
    return t


def scales():
    chosen = pairs = 0
    for d in (2, 3, 4, 7, 13):
        p = 2*d
        for q in (2, 4, 6):
            for k in (1, 2, 3, 4):
                e = choose(q, k, p)
                chosen += 1
                E = len(e)
                D = 2*E+2
                # Verify the deadline inequalities on lengths alone.
                m = advance(D, 7, p)+5
                N = D+2*m+1
                a = advance(N, 13, p)-N
                a += a % 2
                assert N+a >= advance(N, 13, p) and a > 0 and a % 2 == 0
                assert N > advance(D, 7, p)
                # Isolate the *last comparison* on short concrete fields.
                # These are not full padded instances.
                m = 9
                for bits in ("01"+"0"*(m-2), "01"+"1"*(m-3)+"0"):
                    A = 2**(m+1)-1-int(bits, 2)
                    assert 3*2**m <= 2*A and 4*A <= 7*2**m
                    a = 4
                    H = int("1"+pack(e, bits, a), 2)+1
                    L = D+2*m+1+a
                    W = ceiling(e) << (L-D)
                    assert W-H == A << a and val(H) == a
                    for o in (1, 3, 5, 7):
                        E2 = E+m+(1-o)//2
                        f = immediate(E2)
                        U = ceiling(f) << a
                        P = 1 << (L-o)
                        F = 2**(E2+1)-1-int(f, 2)
                        assert P-U == F << a and val(U) == a
                        assert 2**E2 <= F < 2**(E2+1)
                        assert 16*H**(p-1) >= 15*(2**L)**(p-1)
                        assert 16*U**(p-1) >= 15*P**(p-1)
                        assert W**p-H**p != P**p-U**p
                        pairs += 1
    print("description choices", chosen, "last comparisons", pairs)


if __name__ == "__main__":
    period()
    even_valuations()
    scales()
    assert 95800**4 + 217519**4 + 414560**4 == 422481**4
    assert (1+1+1+1) % 3 == 1
    print("three fourth powers and four units modulo three verified")
