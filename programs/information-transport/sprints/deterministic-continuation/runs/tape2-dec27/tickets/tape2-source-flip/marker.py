"""Probe-mask and feedback controls. Addresses are low bits first in integers."""
from itertools import product
from math import comb, prod

from pins import bit, tables


def copy_prefix(word, width):
    cells = []
    pending = ()
    for pos in range(7):
        letter = bit(word, pos)
        if pos % width == 0:
            cells.append((*pending, letter))
            pending = ()
        else:
            pending = (*pending, letter)
    return cells, pending


def dispatch():
    # Two old address bits, then an ignored bit D in the highest slot.
    # A four-place restriction and one flipped output give the signal.
    yes = tables(3, 1)
    tight = tables(2, 1) - tables(2, 0)
    pins = 0x8f
    projections = {w & pins for w in yes}
    alarm = falls = calls = 0
    for word in range(256):
        flag = (word & pins) in projections
        alarm += not flag
        falls += flag and word not in yes
        for width in (2, 4, 8):
            cells, pending = copy_prefix(word, width)
            assert (cells, pending) == copy_prefix(word ^ 128, width)
            assert len(cells) == 8//width and len(pending) == width-2
            # The pending prefix letters stay in the finite state, and
            # processing position eight also needs no work move.
            rest = (*pending, bit(word, 7))
            letters = sum(cells, ()) + rest
            restored = sum(x << i for i, x in enumerate(letters))
            assert len(letters) == 8 and restored == word
            assert (flag and restored in yes) == (word in yes)
            calls += 1
    assert falls and alarm and calls == 768
    for f in tight:
        good = f | f << 4
        assert good in yes
        assert (good ^ 128) & pins not in projections
    assert {bit(f, 3) for f in tight} == {0, 1}
    print("full YES, alarms, residual NO, tight, copies", len(yes), alarm, falls,
          len(tight), calls)


def certificates():
    # Addressed read: coordinates 0 and 1 choose one of four data bits.
    # Use the actual three queried coordinates as the certificate.
    def inspect(w):
        choice = 2 + (w & 3)
        return bit(w, choice), 3 | (1 << choice)

    # Exhaust every split into two exchanged parts and one retained part.
    labels = [inspect(w) for w in range(64)]
    trials = changes = 0
    for owner in product(range(3), repeat=6):
        parts = [sum(1 << i for i, a in enumerate(owner) if a == j) for j in range(3)]
        records = [{}, {}]
        for w, (output, mask) in enumerate(labels):
            for part, index in zip(parts, records):
                key = (output, mask & part, w & mask & part)
                index.setdefault(key, set()).add(w & part)
        for w, (output, mask) in enumerate(labels):
            local = [index[output, mask & part, w & mask & part]
                     for part, index in zip(parts, records)]
            k = sum((part & mask).bit_count() for part in parts[:2])
            choices = prod(comb(p.bit_count(), (p & mask).bit_count()) for p in parts[:2])
            assert choices <= comb(6, k) <= comb(6, 3)
            for x, y in product(*local):
                mixed = x | y | (w & parts[2])
                assert (mixed ^ w) & mask == 0 and labels[mixed][0] == output
                trials += 1
                changes += mixed != w
    assert changes
    print("adaptive mixtures, changed words", trials, changes)


if __name__ == "__main__":
    dispatch()
    certificates()
