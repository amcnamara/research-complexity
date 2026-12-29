"""Finite controls for the index forest and the post-inspection distribution."""

from collections import Counter
from itertools import product
from random import Random


def parity(k):
    return k.bit_count() % 2


def forest():
    # 2 constants + six coordinate inputs. All data wires have aligned bases.
    F, G = 4, 16
    ops = []
    def emit(table, x=0, y=0):
        i = 8+len(ops)
        assert max(x, y) < i
        ops.append((table, x, y))
        return i
    bank = [emit("1111" if parity(v) else "0000") for v in range(F)]
    old = []
    layers = []
    for width in (G, G//2, F):
        if not old:
            pairs = [(bank[0], bank[parity(x)]) for x in range(G)]
        else:
            halves = [[x for i, x in enumerate(old) if parity(i) == bit] for bit in (0, 1)]
            pairs = []
            for i in range(width):
                a = 0 if parity(i) else int(i >= width//2)
                b = a ^ parity(i)
                pairs.append((halves[a].pop(), halves[b].pop()))
            assert not any(halves)
        old = [emit("0110", x, y) for x, y in pairs]
        layers.append(old)
    gates = len(ops)
    w = (gates+7).bit_length()
    rec = 4+2*w
    raw = "".join(tt+format(l, f"0{w}b")+format(r, f"0{w}b") for tt, l, r in ops)
    def evaluate(bounds):
        bits = list(raw)
        for p in bounds:
            if p is not None:
                bits[p] = "1" if bits[p] == "0" else "0"
        values = [0, 1]+[0]*6
        for start in range(0, len(bits), rec):
            tt = bits[start:start+4]
            j = start+4
            x = int("".join(bits[j:j+w]), 2)
            y = int("".join(bits[j+w:j+2*w]), 2)
            values.append(int(tt[2*values[x]+values[y]]))
        return values
    ref = evaluate([])
    assert all(ref[x] == parity(i) for layer in layers for i, x in enumerate(layer))
    owner = {x: x for x in layers[-1]}
    total = 0
    for layer in reversed(layers):
        choose = {out: [None] for out in layers[-1]}
        for x in layer:
            root = owner[x]
            for side in (1, 2):
                end = (x-8)*rec+4+side*w
                choose[root].extend((end-1, end-2))
            if layer != layers[0]:
                for v in ops[x-8][1:]:
                    assert v not in owner
                    owner[v] = root
        assert len(set(map(len, choose.values()))) == 1
        for setting in product(*choose.values()):
            val = evaluate(setting)
            assert all((val[x] ^ ref[x]) == (at is not None)
                       for x, at in zip(layers[-1], setting))
            total += 1
    print("simultaneous low-index changes", total)


def mul(x, y, size=8, modulus=11):
    z = 0
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        if x >= size:
            x ^= modulus
        y >>= 1
    return z


def moments(symbols, m):
    result = [0]*m
    for i, a in enumerate(symbols):
        for d in range(m):
            result[d] ^= a
            a = mul(a, i)
    return tuple(result)


def projection():
    # Five independently selectable symbols, two moments, up to three reads.
    # The second and third reads, including repeats, depend on previous replies.
    counts = Counter()
    for v in product(range(8), repeat=5):
        a = v[0]
        b = v[(a+2) % 5]
        c = v[(a+3*b) % 5]
        counts[moments(v, 2), (a, b, c)] += 1
    baseline = Counter({key: c for (out, key), c in counts.items() if out == (0, 0)})
    for out in product(range(8), repeat=2):
        observed = Counter({key: c for (t, key), c in counts.items() if t == out})
        assert observed == baseline and sum(observed.values()) == 8**3
    print("moment targets", 8**2, "adaptive transcripts per target", len(baseline))
    # Without the surplus, reading three entries may reveal the output.
    for x in product(range(8), repeat=3):
        vals = {moments(x+(last,), 2) for last in range(8)}
        assert len(vals) == 8
    for fixed in range(24):
        assert {(fixed+i) % 8 for i in range(8)} == set(range(8))


def polynomial_value(coeff, x):
    total = 0
    for r in reversed(coeff):
        total = mul(total, x, 16, 19) ^ r
    return total


def divisor(points):
    # Product of the linear factors, low coefficients first.
    p = [1]
    for x in points:
        q = [0]+p
        for i, c in enumerate(p):
            q[i] ^= mul(x, c, 16, 19)
        p = q
    assert all(i == 0 or (i & (i-1)) == 0 or val == 0 for i, val in enumerate(p))
    return p


def evaluate_tree(coeff, points):
    if len(points) == 1:
        return [coeff[0]]
    h = len(points)//2
    out = []
    for group in (points[:h], points[h:]):
        d = divisor(group)
        v = list(coeff)
        for i in range(len(v)-1, h-1, -1):
            for shift, c in enumerate(d):
                v[i-h+shift] ^= mul(v[i], c, 16, 19)
            assert not v[i]
        out.extend(evaluate_tree(v[:h], group))
    return out


def linear():
    rng = Random(2571)
    points = list(range(16))
    matrix = [evaluate_tree([int(j == i) for j in points], points) for i in points]
    for _ in range(256):
        coeff = [rng.randrange(16) for _ in points]
        assert evaluate_tree(coeff, points) == [polynomial_value(coeff, x) for x in points]
        sums = []
        for row in matrix:
            value = 0
            for c, a in zip(row, coeff):
                value ^= mul(c, a, 16, 19)
            sums.append(value)
        z = coeff[:]
        for expected in sums:
            y = 0
            for v in z:
                y ^= v
            assert expected == y
            z = [mul(v, i, 16, 19) for i, v in enumerate(z)]
    print("evaluation and transposed moments", 256)


if __name__ == "__main__":
    forest()
    projection()
    linear()
