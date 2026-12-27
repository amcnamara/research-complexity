"""Local affine preprocessing and the comparison arithmetic. No external data."""

from itertools import combinations, product


def pair_circuit():
    # Integer wire numbers, 0..15 are free inputs.
    gates = []

    def emit(op, a, b):
        gates.append((op, a, b))
        return 15 + len(gates)

    def combine(bits):
        out = bits[0]
        for x in bits[1:]:
            out = emit("or", out, x)
        return out

    delta = {d: combine([emit("and", x, x ^ d) for x in range(16) if x < (x ^ d)])
             for d in range(1, 16)}
    row = list(range(16))
    for _ in range(2):
        row = [combine([row[t]] + [emit("and", u, row[t ^ d]) for d, u in delta.items()])
               for t in range(16)]
    assert len(gates) == 1185
    # Bit i of every Python integer is the value on local word i.
    wires = [int.from_bytes(bytes(sum(((8 * j + k) >> i & 1) << k for k in range(8))
                                  for j in range(8192)), "little") for i in range(16)]
    for op, x, y in gates:
        wires.append(wires[x] & wires[y] if op == "and" else wires[x] | wires[y])
    values = [wires[r].to_bytes(8192, "little") for r in row]
    hulls = []
    for mask in range(65536):
        # Independent linear span of lifted points, with final bit one.
        span = {0}
        for t in range(16):
            if mask >> t & 1:
                span |= {x ^ (16 | t) for x in span}
        want = sum(1 << (x - 16) for x in span if x >= 16)
        got = sum(((val[mask // 8] >> (mask % 8)) & 1) << t
                  for t, val in enumerate(values))
        assert want == got
        hulls.append(got)
    assert all(hulls[x] == x for x in hulls)
    # A word in the gap has three tuples at one vertex, no zero.
    assert hulls[14] == 15
    print("gates per row", len(gates), "local masks", len(hulls))
    return hulls


def global_checks(hulls):
    # Degree four, ten independent address bits. Only vertex zero is charged.
    from random import Random
    rng = Random(1931)
    edges = list(combinations(range(5), 2))
    inc = [[i for i, e in enumerate(edges) if w in e] for w in range(5)]
    rows = [[1 << sum(((x >> e) & 1) << j for j, e in enumerate(star))
             for star in inc] for x in range(1024)]
    vec = [[(w == 0) + sum(2 << (2*e + ((t >> j) & 1)) for j, e in enumerate(star))
            for t in range(16)] for w, star in enumerate(inc)]

    def span_test(word):
        pivots = {}
        for w, z in enumerate(word):
            for t, a in enumerate(vec[w]):
                if z >> t & 1:
                    while a and a.bit_length() in pivots:
                        a ^= pivots[a.bit_length()]
                    if a:
                        pivots[a.bit_length()] = a
        return 1 in pivots

    inputs = [[14, 1, 1, 1, 1], [0, 65535, 65535, 65535, 65535]]
    for row in rows:
        inputs.append(row)
        tables = rng.getrandbits(20) << 1 | 1
        inputs.append([sum(1 << t for t, a in enumerate(v) if (tables & a).bit_count() % 2 == 0)
                       & rng.getrandbits(16) for v in vec])
        inputs.append([rng.getrandbits(16) & rng.getrandbits(16) for _ in inc])
    counts = [0, 0, 0]
    for word in inputs:
        y = [hulls[z] for z in word]
        good = any(all(a & b for a, b in zip(row, y)) for row in rows)
        raw = any(all(a & b for a, b in zip(row, word)) for row in rows)
        assert good == span_test(word)
        counts[int(good)+int(raw)] += 1
    assert min(counts) > 0
    print("K5 below Bob, free, above Alice", *counts)


def price():
    counts = [0, 0]
    for q in [128, 1 << 32784]:
        for d in [3, 4, 17, 1001]:
            for B in [d, d+1, 2*d-1, 2*d, 17*d, 1024*d]:
                step = 10 * (4 * B + 6) * q**3
                power = 1 << (step*B).bit_length()
                for v in [step*B, step*(B+1), power-1, power, power+1, 3*power]:
                    n = v // step
                    batches = (n+B-1)//B
                    l = v // (1000*B+1)  # upper bound, charge all v as core
                    extra = 2*(1000*B+3)*batches + 41 + (d+6)*l
                    for split in [False, True]:
                        ranks = d*n*(q if split else q**3) + extra
                        assert (320 if split else 100)*B*ranks <= (1 if split else 3)*d*v
                        for w in [1, 2, 3, 4, 5, 8, 17]:
                            saving = (12 if split else 9) + (w*B//d).bit_length()-1
                            k = (16*v-1).bit_length() - saving
                            assert ranks <= w * (1 << k)
                            counts[int(split)] += 1
    # A first bad power of two for the arbitrary-matching estimate at width four.
    v = 1 << 20
    assert 1201*v//1000 + 1 > 4*(16*v//64)
    # An eighth raw layer at width four cannot be absorbed by rounding here.
    assert (16*v + 3)//4 > 16*v//8
    print("exact selector comparisons, arbitrary and split", *counts)


if __name__ == "__main__":
    global_checks(pair_circuit())
    price()
