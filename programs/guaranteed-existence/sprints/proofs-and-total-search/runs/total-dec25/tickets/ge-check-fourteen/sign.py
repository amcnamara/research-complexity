"""Independent edge counts for the eight coordinates in the post-freeze
alert on count.py at fbc855ab75ebca642c8c15cd997e08b90a68e724, lines 96-120.

Bits in order: X0, L0, R0, X2, R1 at the terminal link (cuts after
one slot), then the second link's left cut after 2n slots and the first
link's two right cuts for the copies of activity zero after 2n slots.
Here X0 and X2 are activity indices at layer n.
"""
from fractions import Fraction as F
from boundary import falling
from pyramid import subsets


def positive(n, mask):
    assert mask.bit_count() <= n
    x0, left, r0, x2, r1, half, copy0, copy1 = [(mask >> j) & 1 for j in range(8)]
    # Both copies require the same final port, a conflict.
    if copy0 and copy1:
        return F(0)
    prefix = F(1)
    if half or copy0 or copy1:
        prefix *= F(2*n+1, 4*n)  # common layer-one bit counted once
    if copy0 or copy1:
        prefix /= 2*n+1
    if half:
        # Sum the entire second copy. Even at n=2, multiplying the
        # terminal activity moment by the layer total is valid in range.
        prefix /= 2

    H = n+F(1, 2**n)
    r = r0+r1
    s = r+left
    # Row 0 can choose any column except 0 and a required column 1.
    options = n-1-r1 if left else 1
    # The r required columns choose distinct nonzero rows. Group the
    # ordered choices according to whether row 2 is already among them.
    total = F(0)
    for includes_two in range(1+int(r > 0)):
        slots = falling(2*n-2, r-includes_two) * (r if includes_two else 1)
        distinct = r + int(x0 or left) + x2*(1-includes_two)
        total += slots*F(falling(H, distinct), falling(2*n, distinct))
    return prefix*options*total/falling(H, s)


def audit(n):
    h = [positive(n, j) if j.bit_count() <= n else F(0) for j in range(256)]
    ch = [sum((-2)**j.bit_count()*h[j] for j in subsets(mask))
          if mask.bit_count() <= n else F(0) for mask in range(256)]
    assert ch[0] == 1 and max(map(abs, ch)) < 2
    result = []
    for right in (0, 1):
        peak = F(0)
        cases = 0
        for extra in subsets(248):
            mask = 7 | extra
            k = mask.bit_count()
            for ones in subsets(extra):
                pos = 1 | (right << 2) | ones
                signed = sum((-1)**(j & pos).bit_count()*ch[j] for j in subsets(mask))
                value = signed / 4**k  # raw literal expansion, then two-bit preimage
                if not extra and n >= 3:
                    assert value == F(1, 16*n) * (F(1, 2**n) if right else 1)
                peak = max(peak, abs(value))
                cases += 1
        assert cases == 3**5
        result.append(peak)
    assert result[1] <= F(1, 2**n)
    print(n, "both descend", result[0], "left alone descends", result[1])
    return result


if __name__ == "__main__":
    assert audit(2) == [F(9, 512), F(11, 512)]
    assert audit(3) == [F(1, 48), F(53, 12288)]
    assert audit(4) == [F(1, 64), F(1, 1024)]
    before, after = audit(32)
    assert before > F(1, 2**32) >= after
