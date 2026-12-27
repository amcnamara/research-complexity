"""Check residues in the published CLOCK format. No graph or simulator search."""
import sys
from hashlib import sha256
from math import gcd
from pathlib import Path

src = Path(__file__).resolve().parents[1] / "l2-clock" / "controls.py"
assert sha256(src.read_bytes()).hexdigest() == (
    "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c"
)
sys.path.insert(0, str(src.parent))
from controls import check_trace, fields, frame, pack, parse, size, ticks

initial, dead = fields(1, 1, 3, 0), fields(2, 1, 3, 0)
padded = fields(1, 1, 4, 0)
assert len(initial) == 9 and len(dead) == len(padded) == 10


def bits(v, m):
    assert 0 <= v < 2**m
    return format(v, f"0{m}b") if m else ""


def idx(y):
    return int("1"+y, 2)


def match(base, target, a, p):
    g = gcd(2**a, p)
    assert (target-base) % g == 0
    r = p//g
    return (target-base)//g * pow(2**a//g, -1, r) % r


def compare(ok, no, p):
    assert idx(ok) % p == idx(no) % p and ok != no
    for d, c in ((1, 1), (6, 71), (11, 89)):
        assert ticks(idx(ok), d) % p == ticks(idx(no), d) % p
        assert size(ok, d, c) % p == size(no, d, c) % p
        assert size(ok, d, c) != size(no, d, c)


def same_length(periods):
    count = 0
    for p in periods:
        for a in (0, 1, 2, 7, 33):
            g = gcd(2**a, p)
            m = (p//g-1).bit_length()
            y0 = pack(padded, "0"*m, a)
            obtained = set()
            for x in range(2**m):
                no = pack(dead, bits(x, m), a)
                z = match(idx(y0), idx(no), a, p)
                yes = pack(padded, bits(z, m), a)
                assert check_trace(yes, []) and not check_trace(no, [])
                assert parse(no)[0] == (2, 1, []) and len(no) == len(yes)
                compare(yes, no, p)
                obtained.add(idx(no) % p)
                count += 1
            assert obtained == {r for r in range(p) if (r+1) % g == 0}
    return count


def larger(periods):
    count = 0
    for p in periods:
        for m in (0, 3, 8):
            for a in (0, 1, m+2, 31):
                no = pack(dead, "1"*m, a)
                # A larger genuine yes anchor using the short initial header.
                t = max((p-1).bit_length(), (len(no)-20)//2+1)
                base = idx(pack(initial, "0"*t, 0))
                yes = pack(initial, bits((idx(no)-base) % p, t), 0)
                assert idx(no) < idx(yes) and check_trace(yes, [])
                compare(yes, no, p)
                count += 1
    return count


def one_table(periods):
    # Accept immediately on an initial 0, no instruction on 1.
    e = fields(2, 1, 3, 1, 0, 1, 1, 1, 1)
    count = 0
    for p in periods:
        m = (p-1).bit_length()+1
        a = 3*(m+1)
        for x in {2**(m-1), 2**m-1}:
            no = pack(e, bits(x, m), a)
            yes = pack(e, bits(x % p, m), a)
            assert check_trace(yes, [0])
            assert parse(no)[1][0] == "1" and parse(no)[0][2] == [(0, 1, [(1, 1, 1)])]
            assert parse(no)[0] == parse(yes)[0] and len(no) == len(yes)
            compare(yes, no, p)
            count += 1
    return count


def restricted():
    # Test the format arithmetic only, with a placeholder header.
    e = dead
    for p in (5, 7, 11, 13):
        for m in (p-1, 2*(p-1)):
            r = 2*idx(frame(e)) % p
            a = 2*(p-1)*(m+1)
            image = set()
            for x in range(p):
                y = pack(e, bits(x, m), a)
                assert idx(y) % p == (r+x) % p
                image.add(size(y, 6, 1) % p)
            assert {0, 18 % p} <= image


if __name__ == "__main__":
    periods = range(1, 258)
    print("same frames with equal lengths", same_length(periods))
    print("larger accepting anchors", larger(periods))
    print("fixed table pairs", one_table(periods))
    restricted()
    print("restricted image arithmetic checked")
