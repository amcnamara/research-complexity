"""All 18-bit words on one incoming flag, a fork and a single source edge."""


def check():
    # Incidences in port order, edge 3 is the source.
    edges = [(0,), (0, 1, 2), (1, 3), (2, 3)]
    count = 1 << 18
    full = (1 << count) - 1
    bit = [(full // ((1 << (1 << j)) + 1)) << (1 << j) for j in range(18)]
    ports = [bit[0:2], bit[2:10], bit[10:14], bit[14:18]]
    positive = negative = 0
    for a in range(16):
        row = full
        for star, local in zip(ports, edges):
            row &= star[sum(((a >> e) & 1) << j for j, e in enumerate(local))]
        positive |= row
    for table in range(256):
        column = full
        for u, (star, local) in enumerate(zip(ports, edges)):
            for p, enabled in enumerate(star):
                parity = sum((table >> (2 * e + ((p >> j) & 1))) & 1
                             for j, e in enumerate(local)) % 2
                if parity != (u == 0):
                    column &= ~enabled
        negative |= column
    assert positive & negative == 0

    def decode(guard):
        out = []
        for j, star in enumerate(ports[2:], 1):
            error = ports[0][0]
            for p, enabled in enumerate(ports[1]):
                if (p & 1) != ((p >> j) & 1):
                    error |= enabled
            if guard:
                error |= star[2]
            out.extend([error | star[1], error | star[3]])
        return out

    def is_positive(decoded):
        a, b, c, d = decoded
        return (a & c) | (b & d)

    # With a single source edge the two closures partition the source cube.
    safe = decode(True)
    pos = is_positive(safe)
    assert not positive & ~pos
    assert not (full ^ pos) & ~negative

    def face(word):
        y = (1 << 1) | (1 << 2) | (1 << 9) | (1 << 10) | (1 << 14)
        for i, j in enumerate((11, 13, 15, 17)):
            y |= ((word >> i) & 1) << j
        return y

    for x in range(16):
        y = face(x)
        assert sum(((o >> y) & 1) << j for j, o in enumerate(safe)) == x
    damaged = face(9) | (1 << 12)
    weak = is_positive(decode(False))
    assert not ((positive | negative) >> damaged) & 1
    assert not (weak >> damaged) & 1 and (pos >> damaged) & 1
    print("all words", count, "positive", positive.bit_count(), "negative", negative.bit_count())
    print("decoded negatives", (full ^ pos).bit_count(), "round trips", 16,
          "false negative certificates without guard", ((full ^ weak) & ~negative).bit_count())


if __name__ == "__main__":
    check()
