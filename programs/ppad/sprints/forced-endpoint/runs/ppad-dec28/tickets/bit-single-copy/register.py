"""Exercise the memory construction on a fixed synthetic two-map core.
Names and table entries are serialized, including the change of origin.
No external data or modules are required.
"""

X, Y, U, TAG, A, B, R, Z, W = 0, 1, 2, 3, 4, 7, 10, 11, 12
M = 13
WIDTH = 4
AND, NOT_SECOND, COPY, UNION = 8, 4, 12, 14


def describe(program, reset="tag"):
    # Table codes have bit 2*x+y at row (x,y). Before the change of
    # origin the warm program is read twice in S and once in P.
    zero = (Z, W, 0)
    s = [(R, Y, AND), (R, X, AND), zero, (U, W, COPY)]
    p = [(R, Y, AND), zero, (U, TAG, UNION), zero]
    for i, obj in [(A, X), (B, Y)]:
        guard = [(U, obj, AND), (i, i+2, NOT_SECOND), (i+1, W, COPY)]
        s.extend(guard)
        p.extend(guard)
    s.extend([(Z, W, program), zero, zero])
    p.extend([(R, TAG, {"tag": NOT_SECOND, "never": COPY, "always": 0}[reset]),
              zero, zero])
    bits = []
    for block in (s, p):
        assert len(block) == M
        for j, (a, b, t) in enumerate(block):
            assert a != b and 0 <= a < M and 0 <= b < M
            for index in (a, b):
                bits.extend((index >> k) & 1 for k in reversed(range(WIDTH)))
            for v in range(4):
                row = v ^ (2*(a == U)) ^ (b == U)
                bits.append(((t >> row) & 1) ^ (j == U))
    assert len(bits) == 2*M*(2*WIDTH+4)
    return bits


def read(bits):
    records = []
    for j in range(0, len(bits), 12):
        word = bits[j:j+12]
        a, b = (sum(u << (3-k) for k, u in enumerate(word[i:i+4]))
                for i in (0, 4))
        records.append((a, b, word[8:12]))
    return records[:M], records[M:]


def apply(records, x):
    return sum(table[2*((x >> a) & 1)+((x >> b) & 1)] << j
               for j, (a, b, table) in enumerate(records))


def check(program):
    s, p = read(describe(program))
    # In integer notation bit zero is the physical first bit.
    warm = (1 << U) | (program << R)
    target = warm | (1 << TAG)
    assert apply(p, 0) == 0 and apply(s, 0) == target and apply(p, target) == 0
    expected = {(0, target), (warm, warm)}
    if program:
        expected.add((warm | (1 << X), warm | (1 << Y)))
    # Check each alleged sender against the expected list, including
    # all wrong tags, guard bits, program values and padding.
    seen = set()
    for u in range(1 << M):
        v = apply(s, u)
        if apply(p, v) == u:
            assert (u, v) in expected
            seen.add((u, v))
    assert seen == expected
    print("program", program, "senders", 1 << M, "mutual pairs", sorted(seen))


if __name__ == "__main__":
    f, g = describe(0), describe(1)
    assert [(i, x, y) for i, (x, y) in enumerate(zip(f, g)) if x != y] == [(128, 0, 1)]
    print(len(f), "printed bits, one positive literal at offset 128")
    for bit in (0, 1):
        check(bit)
    s, p = read(describe(1, "never"))
    assert apply(p, apply(s, 0)) != 0
    s, p = read(describe(1, "always"))
    detached = (1 << U) | (1 << R) | (1 << X)
    assert apply(p, apply(s, detached)) != detached
    print("Never resetting breaks the source. Always resetting loses the detached edge.")
