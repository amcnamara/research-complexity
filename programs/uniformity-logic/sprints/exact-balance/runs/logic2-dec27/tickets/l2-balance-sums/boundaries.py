"""Finite framing and residue controls. No search over powers or computations."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

clock = Path(__file__).resolve().parents[1] / "l2-clock"
digest = "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c"
assert sha256((clock / "controls.py").read_bytes()).hexdigest() == digest
sys.path.insert(0, str(clock))
from controls import check_trace, fields, frame, pack, parse, rejects_parse, ticks


def initial(E=9):
    # q=1, k=1, r=E-6, no outgoing instructions
    assert E >= 9
    e = fields(1, 1, E-6, 0)
    assert len(e) == E
    return e


dead = fields(2, 1, 3, 0)
one = fields(2, 1, 3, 1) + fields(0, 1, 0, 0, 1)


def index(e, word, a):
    y = pack(e, word, a)
    assert parse(y)[1:] == (word, a)
    i = int("1" + y, 2)
    E, m = len(e), len(word)
    L = 2*E + 2*m + 3 + a
    assert i.bit_length() == L
    # Equations used by Deadline.fromDigits, including an empty payload.
    A = (int("1" + frame(e), 2) + 1) << (2*m+1+a)
    assert A + ((2**(E+1) - 1 - int(e, 2)) << (2*m+1+a)) == 1 << L
    assert i+1 + ((2**(m+1) - 1 - int("0"+word, 2)) << a) == A
    assert (i+1) % (1 << a) == 0
    if i % 2 == 0:
        assert a == 0 and L % 2 == 1
    return i, A


def parameters(d):
    p = 2*d
    C = (p+8) * (1 << (p-1))
    B = (4*(C+p)).bit_length()
    assert (1 << B) > 4*(C+p)
    return p, C, B


def width(i, d):
    return ticks(i, d)+1


def small():
    assert rejects_parse("")
    assert check_trace(pack(initial(), "", 0), [])
    assert check_trace(pack(one, "", 0), [0])
    assert not check_trace(pack(dead, "", 0), [])
    count = 0
    for m in range(5):
        for digits in product("01", repeat=m):
            for a in (0, 1, 2, 5, 13):
                word = "".join(digits)
                assert check_trace(pack(initial(), word, a), [])
                i, _ = index(initial(), word, a)
                for d in (2, 3, 7):
                    assert width(i, d)**2 % 4 == i % 2
                count += 1
    print("immediate-acceptance frame checks", count)


def residues():
    # In this accepted interval all low eight bits are free.
    base, _ = index(initial(), "0"*8, 0)
    j, _ = index(dead, "", 51)
    for M in range(1, 257):
        def choose(r):
            x = format((r-base) % M, "08b")
            assert check_trace(pack(initial(), x, 0), [])
            i, _ = index(initial(), x, 0)
            assert i < j and (i-r) % M == 0
            return i
        i, z = choose(j), choose(-2)
        for d in (2, 7):
            for k in (1, 2):
                fake = width(i, d)**2 + k*width(z, d)**2
                assert fake < width(j, d)**2
                assert (fake - width(j, d)**2) % M == 0
    assert (index(dead, "", 0)[0]+1) % 5 == 3
    for a in (3, 7, 11, 51):
        j, _ = index(dead, "", a)
        assert (j+2) % 5 == 0
        for d in (2, 3, 7):
            w = width(j, d)
            assert w % 5 == 0
            z = w // 5
            assert (3*z)**2 + (4*z)**2 == w*w
    print("256 moduli, both arities, and 12 all-times identities")


def points(d):
    # A single empty interval, testing t and 2G+1. The general ten
    # intervals below use integer lengths alone, never giant tapes or powers.
    p, C, B = parameters(d)
    t = 2*len(dead)+3
    G = p*t+B
    L = 2*G+35
    j, _ = index(dead, "", L-t)
    H = j+1
    X, Q, S, Z = (1 << n for n in (L, L-t, L-G, G-t))
    assert H % Q == 0
    assert 4*(C+p)*S*X**(p-1) < Q**p
    assert 3*C*X**(p-1) < Z*Q**(p-1)
    got = set()

    def point(E, word, a):
        e = initial(E)
        assert check_trace(pack(e, word, a), [])
        i, A = index(e, word, a)
        x = i+1
        b = L-i.bit_length()
        c = b+2*E+2
        f = L-a
        assert 0 <= b < c < f <= L and 0 < x < H
        assert all(pos <= t or 2*G < pos for pos in (b, c, f))
        if b > t:
            u, case = 0, "drop"
        elif c > t:
            u, case = 1 << (L-b), "outer"
        elif f > t:
            u, case = A, "inner"
        else:
            u, case = x, "exact"
        assert u % Q == 0 and u != H and 0 <= u <= X
        assert abs(u-x) <= S and (not u or u == x or x+Z <= u)
        assert abs(u**p - width(i, d)**2) <= (C+p)*S*X**(p-1)
        got.add(case)

    point(9, "", 0)
    point(9, "", 13)  # first marked position 2G+1
    point((L-2-3)//2, "", 0)
    for bit in "01":
        point(9, bit*((L-2-21)//2), 0)
        point(9, bit, L-t)
    point(9, "", L-21)
    assert got == {"drop", "outer", "inner", "exact"}
    print("exponent, width, cases", d, L, sorted(got))


def worst_lengths(d):
    # Realizable shapes of three q=1 frames occupying the first nine
    # open-left, closed-right intervals in succession.
    p, _, B = parameters(d)
    ts = [2*len(dead)+3]
    for _ in range(10):
        ts.append(2*(p*ts[-1]+B))
    L = ts[-1]
    marks = []
    for h in (0, 3, 6):
        b, c, f = ts[h]+1, ts[h+1]+1, ts[h+2]+1
        c += (c-b) % 2
        f += 1 - (f-c) % 2
        E, m, a = (c-b-2)//2, (f-c-1)//2, L-f
        assert E >= 9 and min(m, a) >= 0
        assert (b, b+2*E+2, b+2*E+2*m+3, f+a) == (b, c, f, L)
        marks.extend((b, c, f))
    empty = [h for h in range(10) if not any(ts[h] < s <= ts[h+1] for s in marks)]
    assert empty == [9]
    print("length-only control, exponent, L, first free interval", d, L, empty[0]+1)


if __name__ == "__main__":
    small()
    residues()
    for degree in (2, 3, 7, 19):
        points(degree)
        worst_lengths(degree)
