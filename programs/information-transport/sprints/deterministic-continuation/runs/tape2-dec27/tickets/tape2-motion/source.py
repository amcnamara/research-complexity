"""Finite tests of the selector, the substitution order and the gate estimates."""

from itertools import combinations
from math import comb


def circuit_test():
    # Eight inputs, with only the final 128-entry region enabled.
    # Tables are integers, with address i represented by bit i.
    n = 8
    mask = (1 << (1 << n)) - 1
    wires = [sum(((i >> bit) & 1) << i for i in range(1 << n)) for bit in range(n)]
    raw = set(wires + [0, mask])

    def add_gate(inputs):
        outputs = {mask ^ a for a in inputs}
        for a, b in combinations(inputs, 2):
            outputs.update([a | b, a & b])
        return outputs | set(inputs)  # self pairs duplicate existing wires

    one = add_gate(raw)
    two = set(one)
    for g in one:
        two.update(add_gate(raw | {g}))
    ends = set()
    yes = [0, 0]
    for i, j in combinations(range(4), 2):
        table = wires[7] & (wires[i] | wires[j])
        assert table in two - one and table % (1 << 129) == 0
        end = table >> 130
        ends.add(end)
        for bit in range(2):
            word = (end << 130) | (bit << 129)
            assert (word in two) == (bit == (i == 0))
            assert (word ^ table).bit_count() == int(bit != (i == 0))
            yes[bit] += word in two
            for x in range(256):
                if x & 16:
                    assert (word ^ table) >> x & 1 == 0
    assert len(ends) == 6 and yes == [3, 3]
    print("Eight inputs, up to two gates:", len(two), "tables, 12 decisions,", yes, "YES")


def substitutions(d=3):
    # Function positions use the low two bits for r1 and r2, respectively.
    indices = range(4 << d)

    def replace(f, coordinate, value):
        return tuple(f[(i & ~(1 << coordinate)) | (value(i) << coordinate)] for i in indices)

    seen = set()
    for labels in range(1 << (1 << d)):
        f = tuple(i & 1 for i in indices)
        for point in range(1 << d):
            if not (labels >> point & 1):
                continue
            f = replace(f, 0, lambda i: (i | (i >> 1)) & 1)
            for pos in range(d):
                if point >> pos & 1:
                    f = replace(f, 1, lambda i: (i >> 1) & (i >> (pos + 2)) & 1)
                else:
                    f = replace(f, 1, lambda i: 1 - (i >> 1 & 1))
                    f = replace(f, 1, lambda i: ((i >> 1) | (i >> (pos + 2))) & 1)
                    f = replace(f, 1, lambda i: 1 - (i >> 1 & 1))
            f = replace(f, 1, lambda i: 1)
        assert all(f[i] == ((i & 1) | (labels >> (i >> 2) & 1)) for i in indices)
        seen.add(f)
    assert len(seen) == 1 << (1 << d)
    print("Distinct substitution endpoints:", len(seen))


def rounding(x, y=1):
    return 1 << ((x + y - 1) // y - 1).bit_length()


def cube_root(x):
    lo = 1 << ((x.bit_length() + 2) // 3)
    while (candidate := (2*lo + x//(lo*lo))//3) < lo:
        lo = candidate
    hi = lo + 1
    assert lo ** 3 <= x < hi ** 3
    return lo


def budgets(n, size):
    L = (size - 1).bit_length()
    k = cube_root(size * L // ((1 << 20) * n))
    a, b, q = rounding(8*n*k, L), rounding(8*k*L), rounding(k)
    f, j = a.bit_length() - 1, q.bit_length() - 1
    t = a * b
    K = k // 16
    h = K*t // 2
    assert size >= 128*n*L and 4*f >= L >= f
    assert 64*n*k*k <= t < 256*n*k*k and t*q*2048 <= size*L
    assert (t.bit_length() - 1) < n - 9 and b >= 8*k*L
    assert 2*n*k <= f*a and 2*f*k < b  # outer roots, inner matrix union bound
    assert K >= 2 and K*t*k - comb(K, 2)*5*t >= h*k
    low = 1 << ((L//2).bit_length() - 1)
    # Upper estimates allow zero XOR inputs, decoding, fan-out and the initial test.
    outer = 14*n*f
    matrices = b*(4*f*j + 2*j + 2) + b.bit_length() + 2
    lookup = 4*t*q//low + 2*low + (1 << low) + (t*q).bit_length() + 1
    assert outer + matrices + lookup < size // 2
    assert outer + matrices + lookup + 4*n + 32 <= size
    print("Budget (n bits, L, K bits, h bits):", n.bit_length(), L, K.bit_length(), h.bit_length())


if __name__ == "__main__":
    circuit_test()
    substitutions()
    m = 1 << 34
    budgets(m, m*m)
    budgets(1 << 16384, 256 * (1 << 16384) * 16384)
    for exponent in (1, 3, 7):
        budgets(1 << 15, 1 << (4096 * exponent))
