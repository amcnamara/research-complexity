"""Check the two ways an off-diagonal payload can occur."""
from itertools import product
from pathlib import Path
import runpy

tables = runpy.run_path(str(Path(__file__).resolve().parents[4]/"control.py"))["tables"]


def ordered():
    # All patterns at one terminal address as the four spare bits vary.
    # The mismatching payload changes at exactly their all-one setting.
    t = 4
    joint = (1 << t)-1
    peak = corner = steps = 0
    for pattern in range(1, 1 << (1 << t)):
        witness = max((w for w in range(1 << t) if pattern >> w & 1),
                      key=int.bit_count)
        ones = [i for i in range(t) if witness >> i & 1]
        zeros = [i for i in range(t) if not (witness >> i & 1)]
        order = ones + zeros
        previous = 0
        for i in order[:-1]:
            bit = 1 << i
            if witness & bit:
                # Keep the mismatch visible at the earlier address.
                assert (previous & joint) == (previous & witness)
                assert joint ^ bit != joint
            else:
                # Changing only this zero strictly increases the weight.
                assert not (pattern >> (witness | bit) & 1)
            previous |= bit
            steps += 1
        assert pattern >> witness & 1
        assert (witness & previous) != joint
        corner += witness == joint
        peak += 1
    return peak, corner, steps


def tiny():
    # Exact core on (z,y,p), with |z|=1, h payload bits and a full
    # all-one payload. Collapse the p-conjunction to one primary input.
    # These illustrative parameters are not the asymptotic schedule.
    code = sum(int(not y or (z and not b)) << (4*z+2*y+b)
               for z, y, b in product(range(2), repeat=3))
    assert code not in tables(3, 3) and code in tables(3, 4)
    h, k, s = 18, 1, 2
    c = h-1+4
    S = c+2*k+1
    assert 2*s+2*k+12 <= h
    # Bit-parallel masks over every p. No copy of the huge full word.
    w = 1 << h
    ones = (1 << w)-1
    inputs = [(ones//((1 << (1 << i))+1)) << (1 << i) for i in range(h)]
    masks = {(inputs[0] | inputs[i]) & (inputs[1] | inputs[j])
             for i, j in product(range(s, h), repeat=s)}
    assert len(masks) == (h-s)**s and all(0 < m < ones for m in masks)
    # For a full column of p bits the deleted set is either empty
    # or exactly the mask. Check every combination of higher fields.
    targets = 0
    for chosen in (3, 12):
        spared = 15 ^ chosen
        for z, y, x, d, r in product(range(2), range(2), range(16), range(4), range(4)):
            base = (not y or bool(z)) and (x & chosen == chosen)
            deletion = base and not y and z and x & spared == spared and d == r == 3
            payload = (z, y, x, d, r) == (1, 0, 15, 3, 3)
            assert bool(deletion) == payload
            targets += bool(deletion)
            if not (z and y) and not payload:
                assert base == (not y and x & chosen == chosen)
            if z and y:
                assert base == (x & chosen == chosen)
    assert targets == 2
    # The indicated implementation costs at most S in both cases.
    assert 2+2*k+2*s+(2*k+5)+2+2+2 <= S
    return c, S, len(masks)


def blank():
    # Build every one-bit extension of a 2-variable base by an
    # all-one spare corner of size 2. Compare exact circuit sizes.
    layers = [tables(4, b) for b in range(5)]
    small = [tables(3, b) for b in range(4)]
    tests = 0
    for b in range(1, 15):
        for v in range(16):
            if b == v:
                continue
            single = b | (v << 4)
            pair = b | (b << 4) | (b << 8) | (v << 12)
            for cost in range(4):
                assert (single in small[cost]) == (pair in layers[cost+1])
                tests += 1
    return tests


def scales():
    checked = 0
    for L, den in product((128, 1024, 4096, 16384), (9, 16)):
        S = 1 << L
        n = L*den
        m = 3*S*L//4
        h = ((S*L//32).bit_length()-1)//2
        for k in {1, L//16}:
            s = (h-2*k-12)//2
            assert s > 0 and 2*s <= h
            assert S-h+2*s+2*k+12 <= S
            assert (h-s)**s > 2**k
            R = 1 << (4*k+5)
            b2 = R << ((m-1).bit_length()-1)
            assert b2 + m < 1 << (n-1)
            assert (1 << n)*S*L > R*(b2 + m)*(S**2)
            checked += 1
    return checked


if __name__ == "__main__":
    print("nonempty, all-one witness, charged restrictions", ordered())
    print("minimum core, threshold, wrong strings per terminal", tiny())
    print("blank compression equivalences", blank())
    print("both k endpoints", scales())
