"""Small truth-table checks. Run with Python >=3.12 and assertions enabled."""

from itertools import product
from math import comb, prod


def tables(n):
    """Bit j is the value at site word j. Site 0 is its low bit."""
    ones = (1 << (1 << n)) - 1
    return ones, [sum(1 << j for j in range(1 << n) if j >> i & 1)
                  for i in range(n)]


def bit(f, word):
    return (f >> word) & 1


def run(operations, inputs, ones, cut=0, high=0):
    """Replace each cut gate once, including all its outgoing uses."""
    values = inputs.copy()
    for i, (op, x, y) in enumerate(operations):
        if (cut >> i) & 1:
            z = ones if (high >> i) & 1 else 0
        elif op == "&":
            z = values[x] & values[y]
        else:
            assert op == "|"
            z = values[x] | values[y]
        values.append(z)
    return values[len(inputs):]


def patterns(gates, n):
    return [sum(bit(f, j) << i for i, f in enumerate(gates))
            for j in range(1 << n)]


def submasks(mask):
    value = mask
    while True:
        yield value
        if value == 0:
            return
        value = (value - 1) & mask


def single_sites():
    # Two data sites, four tags, two rows and two controls per row.
    ones, z = tables(6)
    operations = []
    for l in range(2):
        start = 10 + len(operations)
        operations.extend([("|", 0, 6+2*l), ("|", 1, 7+2*l),
                           ("&", start, start+1),
                           ("&", start+2, 2+2*l), ("&", start+2, 3+2*l)])
    outputs = [3, 4, 8, 9]
    instances = []
    for u in range(16):
        inputs = z + [ones * bit(u, i) for i in range(4)]
        gates = run(operations, inputs, ones)
        for j, g in enumerate(outputs):
            for i in range(2):
                assert bit(gates[g], 63 ^ (1 << i)) == bit(u, 2*(j//2)+i)
        instances.append((inputs, patterns(gates, 6)))
    trials = strict = restored = 0
    order = sorted(range(64), key=lambda s: (s.bit_count(), (s & 3).bit_count()))
    for cut in range(1 << len(operations)):
        chosen = [set() for _ in outputs]
        independent = [set() for _ in outputs]
        k = 0
        for u, (inputs, actual) in enumerate(instances):
            high = actual[63] & cut
            cert = next(s for s in order if (actual[s] & cut) == high)
            k = max(k, (cert & 3).bit_count())
            gates = run(operations, inputs, ones, cut, high)
            for s in range(64):
                if s & cert == cert:
                    assert actual[s] & cut == high
                if actual[s] & cut == high:
                    assert all(bit(gates[g], s) == bit(actual[s], g) for g in outputs)
                    restored += 1
            for j, g in enumerate(outputs):
                f = gates[g]
                chosen[j].add(f)
                assert bit(f, 63) == 1
                for i in range(6):
                    if bit(cert, i):
                        continue
                    expect = bit(u, 2*(j//2)+i) if i < 2 else int(i != j+2)
                    assert bit(f, 63 ^ (1 << i)) == expect
            for vector in submasks(cut):
                replacement = run(operations, inputs, ones, cut, vector)
                for j, g in enumerate(outputs):
                    independent[j].add(replacement[g])
                trials += 1
        product_min = prod(min(len(chosen[j]), len(chosen[j+1])) for j in (0, 2))
        assert 16 <= product_min * comb(2, k) * 2**(2*k)
        assert all(f <= g for f, g in zip(chosen, independent))
        strict += any(f < g for f, g in zip(chosen, independent))
    assert trials == 16 * 3**len(operations) and strict > 0
    print("sites: cuts, independent settings with controls, strict enlargements, restorations",
          1 << len(operations), trials, strict, restored)


def cells():
    # Two cells of four sites. Tags are low throughout this check.
    # Each cell has two candidate edges at offsets 0,1 and 2,3.
    # Column one is reserved. Column two reads both local control bits.
    ones, z = tables(8)
    ops = [("|", 0, 1), ("|", 2, 3), ("|", 10, 11),
           ("|", 4, 5), ("|", 6, 7), ("|", 13, 14),
           ("&", 12, 15), ("|", 15, 8), ("&", 12, 17),
           ("|", 15, 9), ("&", 12, 19)]
    outputs = (6, 8, 10)
    stable = changed = active = false_positives = pins = 0
    for control in range(4):
        inputs = z + [ones * bit(control, i) for i in range(2)]
        gates = run(ops, inputs, ones)
        actual = patterns(gates, 8)
        for first, second in product((0, 2), repeat=2):
            def word(x, y):
                return (x << first) | (y << (4+second))

            def answer(w):
                return all(bit(actual[w], g) for g in outputs)

            for x, y in product(range(4), repeat=2):
                assert answer(word(x, y)) == (x != 0 and y != 0)
                active += 1
            assert not answer(word(3, 0))
            assert answer(word(3, 0) | (1 << (4 + (2-second))))
            false_positives += 1
            for pin in (None, 1, 2, 3):
                # Retain the second pair. Check every way of leaving
                # the first pair free or fixing it to a satisfying value.
                domain = [word(x, y) for x in (range(4) if pin is None else [pin])
                          for y in range(4)]
                y = word(3 if pin is None else pin, 0)
                w = 15  # all of cell one, none of cell two
                assert (y & w) == y
                varies = 0
                for v in domain:
                    varies |= actual[v] ^ actual[y]
                for cut in range(1 << len(ops)):
                    pins += 1
                    if cut & varies:
                        continue
                    frozen = actual[y] & cut
                    remaining = run(ops, inputs, ones, cut, frozen)
                    assert all(act & cut == frozen for act in (actual[v] for v in domain))
                    for l, g in enumerate(outputs[1:]):
                        b = bit(control, l)
                        assert bit(actual[y], g) == bit(actual[w], g) == b
                        assert bit(remaining[g], w) == b
                    stable += 1
                    changed += frozen != (actual[w] & cut)
    assert 0 < changed < stable < pins
    print("cells: active words, false positives, cut/pin cases, stable, changed at probe",
          active, false_positives, pins, stable, changed)


if __name__ == "__main__":
    assert __debug__
    single_sites()
    cells()
