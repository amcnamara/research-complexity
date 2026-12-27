"""Check block decoding prices and simultaneous witnesses with both fixed endings."""
from itertools import product


def tree(words, addr):
    joins = neg = 0
    while len(words) > 1:
        right = addr & 1
        left = 1-right
        neg += 1
        joins += 3*len(words)//2
        words = [left & l | right & r for l, r in zip(words[::2], words[1::2], strict=True)]
        addr >>= 1
    return words[0], joins+neg


def probe():
    cases = 0
    for h in range(4):
        j = 2**h
        for leaves in product((0, 1), repeat=j):
            for address in range(j):
                got, cost = tree(leaves, address)
                assert got == leaves[address] and cost == 3*(j-1)+h
                cases += 1
    print(cases, "charged multiplexer evaluations")


def test_words():
    # Z has four bits, one selected pair and one unselected pair,
    # two spare D inputs, two r inputs, three p bits and five payload bits.
    # Two leaves choose among signals with distinct values at positives
    # in the corresponding half of the high block. Their off-block
    # values can be arbitrary. Pack p in the low-to-high bits of an int.
    checks = variants = 0
    for payload in (0x58, 0xA0, 0xD8, 0xF8):
        choices = []
        for mask in (0x30, 0xC0):
            reps = {}
            for wire in range(256):
                reps.setdefault(wire & payload & mask, wire)
            choices.append(list(reps.values()))
        seen = set()
        for first, second in product(*choices):
            final_zero, final_plus = [], []
            v = None
            for z, y, x, e, r in product(range(16), range(2), range(4), range(16), range(4)):
                high = z >> 1 == 7
                if z == 15:
                    core = payload
                elif high:
                    core = 0
                else:
                    core = 255 if z >> 1 == 6 else (z*13+r*7) & 255
                mux = first & 0x33 | second & 0xCC
                if z != 15 or r != 3:
                    mux ^= z*9+r
                delete = mux if r == 3 and e == 15 and high and not y else 0
                base = core if x == 3 else 0
                plus = base & ~delete if not y or high else 0
                blank = base & ~delete if not y else 0
                if z == 15 and y:
                    final_zero.append(blank)
                    final_plus.append(plus)
                    assert blank == 0 and plus == base
                elif z == 15 and x == 3 and e == 15 and r == 3:
                    assert blank == plus and blank & 7 == 0
                    v = blank >> 3
                else:
                    assert blank == plus == (base if not y else 0)
                checks += 1
            assert v is not None and v not in seen
            seen.add(v)
            if len(seen) == 1:
                anchors = final_zero, final_plus
            assert anchors == (final_zero, final_plus)
        assert payload >> 3 in seen and any(anchors[1])
        variants += len(seen)-1
    print(checks, "packed assignments,", variants, "wrong strings with both common endings")


def margins():
    cases = 0
    for ell in (5, 6, 7, 8, 9, 10):
        L = 1 << ell
        S = 1 << L
        k = L//16
        t = 2*k+2
        c = S-2*k-1
        b = (1 << (L//2))//L
        for h in range(ell+1):
            j = 1 << h
            cost = 3*(j-1)+h
            threshold = t+10+cost
            assert c-threshold+2*k+cost+2+1+t+4+4 == S
            assert j*(3*b*b+8*L*b) < S
            cases += 1
    print(cases, "integer threshold and auxiliary price checks")


if __name__ == "__main__":
    probe()
    test_words()
    margins()
