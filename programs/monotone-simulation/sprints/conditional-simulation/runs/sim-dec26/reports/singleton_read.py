"""Finite controls for the weight selector and its single inverse sort."""

from itertools import product


def forward(bits):
    size = 1 << (len(bits) - 1).bit_length()
    wires = list(bits) + [0] * (size - len(bits))
    trace = []
    span = 2
    while span <= size:
        step = span // 2
        while step:
            for i in range(size):
                j = i ^ step
                if i < j:
                    h, l = (j, i) if i & span else (i, j)
                    a, b = wires[h], wires[l]
                    trace.append((h, l, a, b))
                    wires[h], wires[l] = a | b, a & b
            step //= 2
        span *= 2
    assert wires == sorted(wires, reverse=True)
    return [1, *wires, 0], trace


def readouts():
    same = outside = 0
    for n in range(2, 11):
        for x in product(range(2), repeat=n):
            thresholds, trace = forward(x)
            for y in range(n + 1):
                # Selected weight y supplies both sorted rails only on its slice.
                z = [int(i > y) for i in range(1, len(thresholds) - 1)]
                for h, l, a, b in reversed(trace):
                    z[h], z[l] = z[h] | (b & z[l]), z[h] | (a & z[l])
                if sum(x) == y:
                    assert z[:n] == [1 - bit for bit in x]
                    same += 1
                else:
                    outside += 1
                # Address-dependent constants and a two-rail propagation test.
                prefix = [int(i <= n - y) for i in range(1, n + 1)]
                low = (x[0] & z[n-1]) | ((z[0] & z[1]) & prefix[0])
                expected = (x[0] & (1 - x[-1])) | ((1 - (x[0] | x[1])) & int(y < n))
                actual = thresholds[y+1] | (thresholds[y] & low)
                assert actual == int(sum(x) > y or (sum(x) == y and expected))
    return same, outside


def boundaries():
    # Outside blocks may start or finish with either label, or have gaps.
    neighbors = [a for size in range(5) for a in product((0, 1), repeat=size)]
    cases = entering = 0
    for before, middle, after in product(neighbors, [(0,), (1,), (0, 1)], neighbors):
        rows = before + middle + after
        for i in range(1, len(rows)):
            if rows[i - 1] > rows[i]:
                if len(before) <= i < len(before) + len(middle):
                    assert i == len(before) and rows[i] == 0
                    entering += 1
        cases += 1
    return cases, entering


if __name__ == "__main__":
    print("slice, off-slice", readouts())
    print("lists, cuts into distinguished block", boundaries())
