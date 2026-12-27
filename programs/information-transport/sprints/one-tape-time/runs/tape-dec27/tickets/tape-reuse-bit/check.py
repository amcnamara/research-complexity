"""Check the two linear scans and the label inequality on small instances."""

from collections import Counter
from itertools import product


def route(m, i):
    return 2 * (i % (m // 2)) + i // (m // 2)


def answer(x, y, b):
    return sum(t * y[route(len(x), i) if b else i] for i, t in enumerate(x)) % 2


def direct(word, early):
    try:
        m = word.index(0)
    except ValueError:
        return False
    if m < 2 or m % 2 or len(word) != 3 * m + 2:
        return False
    bits = word[m+1:]
    data = bits[1:] if early else bits[:-1]
    return answer(data[:m], data[m:], bits[0] if early else bits[-1])


def scan(word, guess=None):
    """One branch. None reads the early bit. Exhaustion is a permanent marker."""
    stream = iter(word)
    first = next(stream, None)
    cells = []
    while first == 1:
        if next(stream, None) != 1:
            return False
        cells.append([None, None])
        first = next(stream, None)
    if not cells or first is None:
        return False
    mode = next(stream, None) if guess is None else guess
    if mode is None:
        return False
    if mode == 0:
        for cell in cells:
            for lane in (0, 1):
                cell[lane] = next(stream, None)
    else:
        for lane in (0, 1):
            for cell in cells:
                cell[lane] = next(stream, None)
    out = 0
    for cell in cells:
        for bit in cell:
            current = next(stream, None)
            if bit is None or current is None:
                return False
            out ^= bit & current
    if guess is not None and next(stream, None) != guess:
        return False
    return out == 1 and next(stream, None) is None


def controls():
    words = well = 0
    for n in range(15):
        for word in product(range(2), repeat=n):
            assert scan(word) == direct(word, True)
            assert [scan(word, g) for g in range(2)] == [
                bool(direct(word, False) and word[-1] == g) for g in range(2)]
            words += 1
    for m in (2, 4, 6, 8):
        header = (1,) * m + (0,)
        for data in product(range(2), repeat=2*m):
            for b in (0, 1):
                x, y = data[:m], data[m:]
                want = answer(x, y, b)
                assert scan(header + (b,) + data) == want
                assert scan(header + data + (b,), b) == want
                assert not scan(header + data + (b,), 1-b)
                well += 1
    print("all short words, additional format tests", words, well)


def partitions(n, prefix=(), free=0):
    if len(prefix) == n:
        yield prefix
    else:
        for v in range(free+1):
            yield from partitions(n, prefix + (v,), max(free, v+1))


def labels():
    count = light = cycles = 0
    for m in (2, 4, 6, 8):
        d = (m - 1).bit_length()
        pairs = partitions(2*m) if m <= 4 else product(range(2), repeat=2*m)
        for labels_ in pairs:
            count += 1
            a, b = labels_[:m], labels_[m:]
            if max(Counter(a).values()) > m // 2:
                continue
            light += 1
            f0 = sum(x != y for x, y in zip(a, b))
            f1 = sum(x != b[route(m, i)] for i, x in enumerate(a))
            r = sum(a[i] != a[i+1] for i in range(0, m, 2))
            crossing = sum(a[i] != a[(2*i+z) % m] for i in range(m) for z in range(2))
            assert crossing <= 2*(f0+f1+r)
            assert 4*d*(f0+f1+r) >= m
            cycles += f0 + f1 == 0 and r > 0
    assert cycles
    print("labelings, light, two intact matchings with adjacent changes", count, light, cycles)


def routing():
    tests = 0
    for m in range(2, 257, 2):
        d = (m-1).bit_length()
        assert len({route(m, i) for i in range(m)}) == m
        incoming = Counter((route(m, i) & ~1) + z for i in range(m) for z in range(2))
        assert all(incoming[i] == 2 for i in range(m))
        for i in range(m):
            cur = [i]
            for _ in range(d):
                cur = [(route(m, v) & ~1) + z for v in cur for z in range(2)]
            assert cur == [((i << d) + j) % m for j in range(1 << d)]
            assert len(set(cur)) == m
            tests += len(cur)
    print("start and choice-string pairs", tests)


if __name__ == "__main__":
    controls()
    labels()
    routing()
