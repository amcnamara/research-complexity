"""A synthetic layout with one shared address bit and two paid directions.

Check incidence and first-bit behaviour separately. This print does
not preserve the colour on both controls.
"""
from collections import Counter
from pathlib import Path
import runpy


def run():
    # Paired source controls differ in the low bit of one address.
    root = Path(__file__).resolve().parent.parent
    red, blue = runpy.run_path(str(root / "bit-two-child-charge/fragment.py"))["controls"]()
    s = len(red)
    k = s.bit_length()-1
    assert s == 2**k == 2048
    m, w = 4*s, k+2
    heavy = (1024, 1, 0)  # low-end column numbers

    def literal(g, arg):
        return (0, 0) + tuple(((g, arg, j), 0) for j in reversed(range(k)))

    def reader(j, side, shift):
        prefix = (s+4*j+shift)//2
        return tuple(map(int, f"{prefix:0{w-1}b}")) + ((heavy, 1-side),)

    def row(side, index, left, right):
        return (left, right, (int(side == 0 and index == 0),)*4)

    # S is side zero. All its outputs are zero except its red
    # coordinate, and every P output is zero.
    zeros = (0,)*w
    layout = [[row(side, x, zeros, zeros) for x in range(m)] for side in (0, 1)]
    for g in range(3, s):
        for side, index in ((0, s+g), (1, s+g), (1-g%2, 2*s+g)):
            layout[side][index] = row(side, index, literal(g, 0), literal(g, 1))
    for j in range(1, s//4):
        for side in (0, 1):
            layout[side][3*s+j] = row(side, 3*s+j, reader(j, side, 0), reader(j, side, 2))

    uses = Counter()
    touched = set()
    N = 0
    for side, records in enumerate(layout):
        for x, (a, b, tab) in enumerate(records):
            assert tab == (int(side == 0 and x == 0),)*4 and len(a) == len(b) == w
            N += len(a)+len(b)+len(tab)
            for slot in a+b:
                if isinstance(slot, tuple):
                    uses[slot[0]] += 1
                    if slot[0] == heavy:
                        touched.add((side, x))

    U = sum(uses.values())
    L = (s-3)*(2*k+4)
    assert N == 2*m*(2*w+4)
    assert U == 6*k*(s-3)+s-4 <= 3*L
    assert uses.pop(heavy) == s-1 and set(uses.values()) == {3}
    assert len(touched) == 3+2*(s//4-1)

    def decode(name, source):
        value = 0
        for bit in name:
            if isinstance(bit, tuple):
                (g, arg, j), sign = bit
                bit = ((source[g][arg] >> j) & 1) ^ sign
            value = 2*value+bit
        assert 0 <= value < m
        return value

    for choice, source in enumerate((red, blue)):
        assert source[1024][1] % 2 == choice
        for side in (0, 1):
            reads = Counter(decode(name, source) for left, right, _ in layout[side]
                            for name in (left, right))
            selected = {x-s for x in reads if x >= s}
            assert selected == {g for g in range(4, s) if g%2 == (choice ^ (1-side))}
            assert all(reads[s+g] == 1 for g in selected)
            # The opposite map is the observed map. Each selected
            # gate has just one record there on red, two on blue.
            for g in selected:
                side2 = 1-side
                assert layout[side2][s+g][0] == literal(g, 0)
                assert (layout[side2][2*s+g][0] == literal(g, 0)) == bool(choice)
    print("N, U, 3L", N, U, 3*L)
    print(s-1, "copies in", len(touched), "records,",
          2*(s//4-1), "parents switch, target red on both source colours")


if __name__ == "__main__":
    run()
