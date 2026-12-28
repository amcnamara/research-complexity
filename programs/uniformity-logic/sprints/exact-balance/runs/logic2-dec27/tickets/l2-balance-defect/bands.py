"""Check the padded slot bound, exponent bookkeeping and disjoint size controls."""
from math import isqrt
from stream import encode, fields, slots, pack, parse


def field_windows():
    checked = 0
    for q in (2, 3, 5, 8):
        for w in (1, 2, 7, 19):
            for side in slots(q, w):
                for t in range(3):
                    payload = [row[t] for row in side if row[t] is not None]
                    used = [i for i, z in enumerate(payload) if z != -1]
                    assert used == list(range(0, len(payload), w))
                    for b in (8, 6974, 10240):
                        B = b+1
                        for pitch in (B, B+2, B+5):
                            # Also tests windows starting or ending inside a field.
                            for r, i in enumerate(used):
                                for l, j in enumerate(used[:r+1]):
                                    # Shortest nonempty window touching both fields.
                                    D = max(1, (i-j)*pitch - B + 2)
                                    assert r-l+1 <= 2 + D//(w*B)
                                    checked += 1
    print("field windows", checked)


def check_scale():
    prefix = "1" + pack(encode(), "", 0)
    J = int(prefix, 2)+1
    assert len(prefix)-1 == 6974
    # H, j, s, n and G themselves need not be expanded.
    # These are illustrative choices of the remaining fixed constants.
    count = 0
    for d, c, C, D0, R, A in ((7, 123, 1, 1, 230, 1),
                             (8, 10000, 10**4, 10**10, 10**7, 10**5),
                             (105, 10**8, 10**9, 10**16, 10**12, 10**20)):
        for exponent in (7140, 8000, 11000):
            b = 1 << exponent
            a = b-6974
            q = b//(128*D0*C*J)
            p = q//(4*D0)
            h, m = 2*q//3, 3*q*q-2*q
            assert (2*R+1)*C*J < b and p > 0
            assert (8*q*q+8).bit_length() <= a  # H dominates padding and floors
            assert D0*p*b + 8*D0*C*J*q*q <= h*b
            assert 2048*D0**2*C*J*p >= b
            # j >= 2^b, T=floor sqrt(j), u <= A*j^5 for this test.
            # Capital L variables denote upper bounds on binary logarithms.
            LT = (b+2)//2
            Lu = A.bit_length()+5*(b+1)
            Ll = LT+Lu+1
            Lk = C.bit_length()+b+1
            assert (2*R).bit_length() <= Ll
            assert Lk+Ll+3 < d*b  # l+1+2k(l+2R) < s
            Ln = (18*c).bit_length()+2*d*(b+2)
            assert Ln <= 4*d*b
            LG = (h+1).bit_length()+h*(2*m).bit_length()
            loss = 1+LG+2*Ln
            assert 12288*D0**2*C*J*loss <= b*b
            assert 196608*d*d*D0**2*C*J*(p*(b//2)-loss) >= Ln*Ln
            count += 1
    print("prefix bits", len(prefix)-1, "exponent tests", count)


def controls():
    # Exact integers for a small illustrative exponent and port constant.
    # The three inner descriptions and framing are those of CLOCK.
    c, d = 123, 8
    tables = [fields(1, 1, 3, 0), fields(2, 1, 3, 0), encode()]
    codes = [pack(e, "", 0) for e in tables]
    assert all(not e.startswith(f) for e in codes for f in codes if e != f)
    def classify(n):
        side = isqrt(n//(2*c))
        if 2*c*side**2 != n:
            return None
        j = isqrt(isqrt(isqrt(side)))-2
        if j < 1 or 2*j+4+(j+2)**d != side:
            return None
        hits = []
        for i, prefix in enumerate(codes):
            J = int("1"+prefix, 2)+1
            H, rem = divmod(j+1, J)
            if not rem and H > 0 and H & (H-1) == 0:
                hits.append((i, H.bit_length()-1))
        assert len(hits) <= 1
        return hits[0] if hits else None

    seen = set()
    for i, code in enumerate(tables):
        for a in (0, 1, 12, 100, 999):
            y = pack(code, "", a)
            assert parse(y)[1:] == ("", a)
            j = int("1"+y, 2)
            s = 2*j+4+(j+2)**d
            n = 2*c*s*s
            assert classify(n) == (i, a)
            assert classify(n+1) is None and classify(2*c*(s+1)**2) is None
            assert n not in seen
            seen.add(n)
    print("square controls", len(seen), "adjacent misses", 2*len(seen))


if __name__ == "__main__":
    field_windows()
    check_scale()
    controls()
