"""Finite label audit with k=2 and both experiments at a single threshold.

Four core inputs (z,y,r,p), and fourteen inputs in the full circuit.
Bit i of an integer stores the output on address i. Omit constants from
the search: propagation removes them from every nonconstant circuit here.
"""
from itertools import combinations, product

# Each line is a topological list of six gates. Inputs 0..3 are p,r,y,z.
CIRCUITS = (
    ("&23 !4 |23 &56 |70 !8", "|03 |23 |15 &06 !7 &84",
     "!3 |40 &52 !6 |52 &78", "!1 &40 &02 !6 |53 &78"),
    ("&23 |03 |15 |26 !7 |84", "!0 |42 |12 !6 |73 &58",
     "|02 &43 |13 |46 !7 |85", "&01 |01 |42 !6 &75 |83"),
)
MARKERS = ((5, 2, 15, 2), (1, 1, 1, 6))


def primary(i, length):
    """Truth table for address bit i, numbered from the right."""
    step = 1 << i
    return (((1 << length) - 1) // ((1 << step) + 1)) << step


def build(beta, u, inputs, ones):
    wires = list(inputs)
    for op, i, *rest in CIRCUITS[beta][u].split():
        a = wires[int(i)]
        if op == "!":
            wires.append(ones ^ a)
        else:
            b = wires[int(rest[0])]
            wires.append(a & b if op == "&" else a | b)
    assert len(wires) == 10
    return wires[-1]


def exact_cores():
    inputs = tuple(primary(i, 16) for i in range(4))
    cores = set()
    for beta, u in product(range(2), range(4)):
        # The four 4-bit blocks correspond to zy = 00, 01, 10, 11.
        # Both final blocks repeat a 2-bit table over the two r values.
        value = MARKERS[beta][u] | (5 * u << 8) | (5 * (1 + 2 * beta) << 12)
        assert value == build(beta, u, inputs, 65535)
        cores.add(value)
    assert len(cores) == 8 and cores.isdisjoint((*inputs, 0, 65535))
    # At each depth keep all jointly available signals, including shared
    # intermediate wires. At depth five only the new outputs are needed.
    states = {inputs}
    for depth in range(1, 6):
        new = set()
        for s in states:
            outputs = {65535 ^ x for x in s}
            for a, b in combinations(s, 2):
                outputs.update((a & b, a | b))
            assert cores.isdisjoint(outputs)
            if depth < 5:
                outputs.difference_update(s, (0, 65535))
                new.update(tuple(sorted((*s, v))) for v in outputs)
        print("gate depth", depth, "input sets", len(states))
        states = new


N = 1 << 14
ONES = (1 << N) - 1
P, R, D0, D1, *X, Y, Z = [primary(i, N) for i in range(14)]
BUDGET = 6 + 2 * 2 + 1
START = 3 * N // 4 - 2
LAST = 1 << (N - 1)


def guard(items):
    out = ONES
    for j in range(4):
        if items >> j & 1:
            out &= X[2*j] & X[2*j+1]
    return out


def restrict(word, bit, side, required):
    shift = 1 << bit
    hi = primary(bit, N)
    zero = word & ~hi
    one = (word & hi) >> shift
    loss = int(zero != one)
    assert loss >= required
    chosen = one if side else zero
    result = chosen | (chosen << shift)
    assert result not in (0, ONES)
    return result, loss


def certify(word, core, active, flipped):
    # The discrepancy is confined to the all-ones X slice. Even
    # otherwise unused X bits can then become essential. Test all eight
    # before erasing a changed corner with the D restrictions.
    steps = [(4 + i, 1, (active >> (i // 2)) & 1) for i in range(8)]
    corner = [(2, 1, 1), (3, 0, 1)]
    lost = 0
    for bit, side, required in steps:
        word, drop = restrict(word, bit, side, required)
        lost += drop
    if word != core:
        assert lost == 8
        for bit, side, required in corner:
            word, drop = restrict(word, bit, side, required)
            lost += drop
    assert word == core and (not flipped or lost == 10)
    return 6 + lost


def audit(beta):
    rows, cols = set(), set()
    accepted, rejected, flipped = set(), set(), set()
    for u, a in product(range(4), (5, 6, 9, 10)):
        core = build(beta, u, (P, R, Y, Z), ONES)
        prefix = core & guard(a) & ((1 << START) - 1)
        rows.add(prefix)
        for v, t in product(range(4), range(16)):
            tail = ((ONES if beta else ONES ^ P) & guard(t) & Z & Y) | (v << START)
            cols.add(tail)
            word = prefix | tail
            lower = certify(word, core, a | t, False)
            if v == u and (t & a) == t:
                extra = a & ~t
                witness = core & guard(t) & (guard(extra) | Y)
                assert witness == word
                assert lower <= 6 + 4 + bool(extra) <= BUDGET
                assert certify(word ^ LAST, core, a, True) > BUDGET
                accepted.add(word)
                flipped.add(word ^ LAST)
            else:
                assert lower > BUDGET and (v == u or lower == 16)
                rejected.add(word)
    assert (len(rows), len(cols)) == (16, 64)
    assert (len(accepted), len(rejected), len(flipped)) == (64, 960, 64)
    assert len(accepted | rejected | flipped) == 1088
    print("experiment", beta, "YES, NO, flipped NO", len(accepted), len(rejected), len(flipped))


def scales():
    """Check both k endpoints with non-power-of-two budgets."""
    checked = 0
    for den, (num, div) in product((9, 17), ((1, 64), (2, 7), (499, 1000))):
        ell = 4096
        n = den * ell + 1
        length = 1 << n
        # Integer Newton steps from above, then certify the floor.
        s = 2 << ell
        while s ** den > length:
            s = ((den - 1) * s + length // s ** (den - 1)) // den
        assert (1 << ell) < s < 2 << ell and s ** den <= length < (s + 1) ** den
        budget = s * ell
        m = budget * (div - num) // div
        a = (m - 1).bit_length()
        t = ((num * budget // (8 * div)).bit_length() - 1) // 2
        q = 1 << t
        assert t <= a and 8 * div * q*q <= num * budget < 32 * div * q*q
        degree = 4 * den
        group = q // (4 * degree)
        assert group*q - degree * group*(group-1)//2 >= group*q//2
        width = 1 << (ell * ell - 1).bit_length()
        piece = ell - 4 * (ell - 1).bit_length()
        count = (width + piece - 1) // piece

        def price(bits):
            active = (bits + width - 1) // width
            rows = (1 << (bits - 1).bit_length()) // width
            return 2*(rows + width) + n + 1 + (count << piece) + active*(count+1)

        gates = price(m) + price(q*q) + 32 * (degree + 1) * n*n
        for k in (1, ell // 16):
            dilution = 1 << (4*k + 5)
            d = n - a - 4*k - 5
            tail = m + (dilution << (a-1))
            data = length // dilution
            assert (1 << (d + a)) == data and (d+a-t-1)//t <= degree
            assert gates < s - 2*k - 1 and (data//4) > 5*budget
            assert (tail + 4) * budget * 1024 < data
            checked += 1
    print("rounded endpoint checks", checked)


if __name__ == "__main__":
    exact_cores()
    audit(0)
    audit(1)
    scales()
