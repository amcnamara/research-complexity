"""Finite controls for the input-certificate and entropy arguments in local.md."""
from collections import Counter
from itertools import combinations
from math import log2


def entropy(c):
    n = sum(c.values())
    return sum((v/n)*log2(n/v) for v in c.values())


def certificate_controls():
    # All four-input output functions, restricted only by certificate width.
    words = range(16)
    bits = [1, 2, 4, 8]
    upto_two = [m for m in words if m.bit_count() <= 2]
    masks = [[(s, sum(1 << y for y in words if (y ^ x) & s == 0))
              for s in upto_two] for x in words]
    accepted = wider = 0
    for f in range(1 << 16):
        certificates = []
        for x in words:
            monochrome = f if f >> x & 1 else ~f
            choice = next((s for s, m in masks[x] if m & ~monochrome == 0), None)
            if choice is None:
                break
            certificates.append(choice)
        if len(certificates) != 16:
            continue
        accepted += 1
        sensitive = {bit for bit in bits
                     if any(((f >> x) ^ (f >> (x ^ bit))) & 1 for x in words)}
        wider += len(sensitive) > 2
        edges = 0
        for x in words:
            for bit in sensitive:
                y = x ^ bit
                if ((f >> x) ^ (f >> y)) & 1:
                    edges += 1
                    assert certificates[x] & bit
                    force = certificates[y] ^ bit
                    for w in words:
                        if (x ^ w) & force == 0 and ((f >> w) ^ (f >> x)) & 1 == 0:
                            assert (w ^ x) & bit == 0
        o = f.bit_count()
        assert edges <= 4*min(o, 16-o)
        assert edges*16 <= 8*o*(16-o)
        assert entropy(Counter((f >> x) & 1 for x in words)) >= edges/32 - 1e-12
    return accepted, wider


def affine_control():
    # The 16 affine words on three-bit indices have strength three.
    code = {sum((((a & i).bit_count()+b) % 2) << i for i in range(8))
            for a in range(8) for b in (0, 1)}
    cube = set(range(256))
    out = cube - code
    assert len(code) == 16 and all(x.bit_count() >= 4 for x in code if x)
    for j in combinations(range(8), 3):
        mask = sum(1 << i for i in j)
        for law in (code, out):
            assert set(Counter(x & mask for x in law).values()) == {len(law)//8}
    # Compare each input with its cyclic neighbor. The two-element kernel
    # {all zero, all one} lies in the code, so the labels are preserved.
    def image(x):
        return x ^ (((x << 1) & 255) | (x >> 7))

    assert {image(x) for x in code}.isdisjoint(image(x) for x in out)
    for x in cube:
        assert all(image(x) != image(x ^ (1 << i)) for i in range(8))
    rises = sum((image(z) & ~image(y)).bit_count() for y in code for z in out)
    assert rises*8 >= len(out)*len(code)*8
    h = [entropy(Counter(map(image, law))) for law in [cube, code, out]]
    assert abs(h[0]-7) < 1e-10 and abs(h[1]-3) < 1e-10
    assert abs(h[2]-log2(120)) < 1e-10
    return len(code)*len(out), rises, [round(x, 6) for x in h]


if __name__ == "__main__":
    print("width two and of these more than two essential bits", certificate_controls())
    print("independent pairs, total rises, entropies", affine_control())
