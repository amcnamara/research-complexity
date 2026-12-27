"""Row-dependent binary crossing trees. One row per attained internal mask."""
from collections import Counter
from math import prod

from gates import matchings, parity


def walsh(a):
    step = 1
    while step < len(a):
        for i in range(0, len(a), 2*step):
            for j in range(i, i + step):
                a[j], a[j+step] = a[j] + a[j+step], a[j] - a[j+step]
        step *= 2


def isolate(values, x, a):
    """Integral numerator and denominator of the row polynomial."""
    return prod(x-z for z in values if z != a), prod(a-z for z in values if z != a)


def fold(children, states):
    """Merge by addition modulo states, charging the carries."""
    state, subtotal = 0, 0
    for bit in children:
        old = state
        state = (state + bit) % states
        local = old + bit - state
        assert local >= 0
        subtotal += local
    return state, subtotal


def split_matching(row):
    # The pair touching vertex zero stays outside. Its partner changes the
    # selected subtree, with 2, 3 or 4 internal pairs on twelve vertices.
    g, tail = row[0], row[1:]
    assert g & 1
    choice = g.bit_length() - 1
    pivot = choice % len(tail)
    tail = tail[pivot:] + tail[:pivot]
    j = 2 + (choice % 3)
    return tail[:j], (g,) + tail[j:]


def check_row(n, inside, outside, states):
    mask = sum(inside)
    assert not (mask & 1)
    # For every internal crossing count, use the two possible exterior
    # completions. All exterior costs are nonnegative, even at shift one.
    values = set()
    for count in range(len(inside) + 1):
        state, subtotal = fold([1]*count, states)
        other = 1 - count % 2
        assert state + other >= 1
        for scale in (1, 2**101):
            root = scale * (state + other) - 1
            assert root >= 0
            assert scale * subtotal + root == scale * (count + other) - 1
        values.add(count - subtotal)
    assert len(values) <= 2 * states
    iso = {}
    for val in values:
        num, den = isolate(values, val, 0)
        assert den != 0 and num == den * int(val == 0)
        iso[val] = int(val == 0)

    # Vary all vertices other than zero, correcting the shore parity at zero.
    detected = []
    raw_top = 0
    for rest in range(1 << (n-1)):
        s = (rest << 1) | (1 - parity(rest))
        b = [parity(s & e) for e in inside]
        c = [parity(s & e) for e in outside]
        a, cost = fold(b, states)
        out, tail = fold(c, states)
        root = a + out - 1
        assert root >= 0 and cost + tail + root == sum(b) + sum(c) - 1
        d = sum(b) - cost
        assert d == a and (not iso[d] or parity(s & mask) == 0)
        raw_top += (-1)**parity(s & mask) * d
        detected.append(iso[d])
    walsh(detected)
    assert detected[mask >> 1] > 0
    assert all(not v or not ((j << 1) & ~mask) for j, v in enumerate(detected))
    return raw_top == 0


def main():
    n = 12
    groups = {}
    count = 0
    for row in matchings((1 << n) - 1):
        inside, outside = split_matching(row)
        groups.setdefault(sum(inside), (inside, outside))
        count += 1
    print("rows, distinct masks by internal size",
          count, sorted(Counter(len(i) for i, _ in groups.values()).items()))
    for states in (2, 4):
        zeros = sum(check_row(n, a, b, states) for a, b in groups.values())
        print("states, positive detected coefficients, vanishing raw coefficients",
              states, len(groups), zeros)
        if states == 4:
            assert zeros > 0


if __name__ == "__main__":
    main()
