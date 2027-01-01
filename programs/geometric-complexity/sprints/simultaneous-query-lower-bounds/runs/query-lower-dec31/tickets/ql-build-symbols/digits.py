"""Combine sign responses by a common union, including the offset and tail tile."""

from itertools import product


def bank(u, m):
    rows = (u + m - 1)//m
    # A simple sign system with u directions and 2^m symbols per slot.
    # Distinct labels remain allocated even on a short row block.
    assert 2**m <= u
    return {(t, j, mask): tuple((t*m+i, j, (-1)**((mask >> i) & 1))
                                for i in range(m) if t*m+i < u)
            for t in range(rows) for j in range(u) for mask in range(1 << m)}


def decode(u, m, request, dictionary):
    b = (u**4-1).bit_length()
    tiles = (u + m - 1)//m
    calls = []
    for t in range(tiles):
        row = tuple(request[t*m:(t+1)*m])
        for bit in range(b):
            mask = sum((1 - ((x >> bit) & 1)) << i for i, x in enumerate(row))
            calls.append((t, mask, 1 << bit))
        calls.append((t, 0, (1 << b)-1))
    selected = {(t, j, mask) for t, mask, _ in calls for j in range(u)}
    assert len(selected) <= tiles*u*(b+1)
    # All coefficients are doubled to keep this exact and integral.
    for j in range(u):
        result = [0]*u
        for t, mask, coeff in calls:
            label = (t, j, mask)
            assert label in selected
            for i, col, value in dictionary[label]:
                assert col == j
                result[i] += coeff*value
        assert result == [2*x for x in request]
    return len(selected)


def examples(u):
    maximum = u**4-1
    yield from ((0,)*u, (maximum,)*u, tuple(range(u)),
                tuple(maximum if i % 2 == 0 else 0 for i in range(u)))
    for k in range(maximum.bit_length()):
        yield tuple(min(maximum, (1 << k) + (i%3)-1) for i in range(u))


if __name__ == "__main__":
    for u, m in ((2, 1), (3, 1), (4, 2), (5, 2), (8, 3), (9, 3), (17, 4)):
        dictionary = bank(u, m)
        assert len(dictionary) <= u**3
        cases = product(range(u**4), repeat=u) if u < 4 else examples(u)
        counts = [decode(u, m, r, dictionary) for r in cases]
        print("u", u, "m", m, "requests", len(counts), "stored", len(dictionary),
              "largest tested union", max(counts))
