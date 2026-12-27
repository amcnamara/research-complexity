"""Finite tests of the two clock constructions. Run with Python 3, assertions on."""

from dataclasses import dataclass
from itertools import product


def encode(bucket, index, level, accept):
    assert bucket > 0 and bucket.bit_count() == 1 and 0 <= index < bucket
    assert level >= 1
    return 4 * (4 * (bucket + index) + 2) ** level + (1 if accept else 3)


def decode(length):
    """Decode an all-ones address independently, without floating point."""
    suffix = length % 4
    if suffix not in (1, 3) or length < 25:
        return None
    multiple = length - suffix
    j = (multiple & -multiple).bit_length() - 3
    if j < 1:
        return None
    target = multiple // 4
    left, right = 1, 1 << ((target.bit_length() + j - 1) // j)
    while left < right:
        x = (left + right) // 2
        if x**j < target:
            left = x + 1
        else:
            right = x
    if left**j != target or left % 4 != 2 or left < 6:
        return None
    w = left // 4
    bucket = 1 << (w.bit_length() - 1)
    return bucket, w - bucket, j, suffix == 1


def addresses():
    lengths = set()
    for w, level, polarity in product(range(1, 401), range(1, 20), (False, True)):
        bucket = 1 << (w.bit_length() - 1)
        data = bucket, w - bucket, level, polarity
        length = encode(*data)
        assert decode(length) == data and length not in lengths
        assert length % 4 != 0 and length > 2 * bucket - 2
        lengths.add(length)
    canonical = set()
    for w in range(1, 4096):
        b = 1 << (w.bit_length() - 1)
        level = 1
        while encode(b, w - b, level, True) < 65536:
            canonical.update(encode(b, w - b, level, sign) for sign in (False, True))
            level += 1
    assert {l for l in range(65536) if decode(l) is not None} == canonical
    print("distinct tested addresses", len(lengths), "canonical below 65536", len(canonical))


def through():
    tests = 0
    for n, first in product(range(257), [None, *range(514)]):
        b = 1 << ((n + 1).bit_length() - 1)
        u = 2 * b - 2
        assert n <= u <= 2 * n
        hit = first is not None and first <= u
        answer = (first <= n) if hit else False
        assert answer == (first is not None and first <= n)
        if n >= 1 and first != 0:
            if first is None or 3 * n <= first:
                assert not hit
            elif 3 * first <= n:
                assert hit
        tests += 1
    print("threshold tests", tests)


@dataclass(frozen=True)
class Window:
    start: int
    cap: int
    e: int
    d: int


def interval(m, e, d, width):
    assert m >= max(16, width + 3) and m % 4 == 0
    cap = (m + 3 + width) ** d
    assert m <= cap <= m ** (2 * d)
    # The shortest column payload still has more choices than all probes.
    max_column = e * (e + 1) // 2 + e
    assert m - max_column - 2 >= cap.bit_length()
    return Window(m, cap, e, d)


def fresh(t):
    return 4 * (1 + t // 4)


@dataclass(frozen=True)
class World:
    windows: tuple
    # Symbolic raw words (length, column, payload integer).
    raw: tuple = ()

    def extend(self, gap):
        assert not self.windows or self.windows[-1].cap < gap.start
        return World(self.windows + (gap,), self.raw)

    def add(self, r):
        m = self.windows[-1].start
        e = self.windows[-1].e
        col = e * (e + 1) // 2 + r
        assert 0 <= r <= e and all(a != col for _, a, _ in self.raw)
        return World(self.windows, self.raw + ((m, col, 1),))

    def level(self, bucket, index):
        base = encode(bucket, index, 1, True) - 1
        for g in self.windows:
            if g.start <= base <= g.cap and index >= g.e:
                j = 4 * g.d + 2
                assert encode(bucket, index, j, True) > g.cap
                return j
        return 1

    def accepts(self, index, u):
        # Abstract local monotone predicates, with charged horizons.
        if index == 1:
            # The negative indicator of another source can turn OFF.
            q = encode(16, 0, 1, False)
            return q + 1 <= u and self.reply(q)
        if index in (0, 2):
            return any(l + 1 <= u for l, _, _ in self.raw)
        return False

    def reply(self, q):
        if isinstance(q, tuple):
            return q in self.raw
        fields = decode(q)
        if fields is None:
            return False
        b, i, j, polarity = fields
        return j == self.level(b, i) and self.accepts(i, 2 * b - 2) == polarity


def adaptive(world, m, index, bucket, polarity, column):
    """Probe an inactive address, a raw candidate, then a live indicator."""
    path = []

    def ask(q):
        bit = world.reply(q)
        path.append((q, bit))
        return bit

    b = 1 << m.bit_length()
    if ask(encode(b, 2, 1, True)):
        result = False
    elif ask((m, column, 0)):
        result = False
    else:
        result = not ask(encode(bucket, index, 1, polarity))
    return path, result


def compare(base, alt, r, index, bucket, polarity):
    gap = base.windows[-1]
    assert gap.e == 2
    args = gap.start, index, bucket, polarity, 3 + r
    path, absence = adaptive(base, *args)
    assert absence and len(path) == 3
    assert sum(1 + (q[0] if isinstance(q, tuple) else q) for q, _ in path) <= gap.cap
    changed = [q for q, bit in path if alt.reply(q) != bit]
    if not changed:
        assert adaptive(alt, *args) == (path, True)
        assert (gap.start, 3 + r, 1) in alt.raw
        return alt, None
    q = changed[0]
    b, i, _, _ = decode(q)
    u = 2 * b - 2
    assert gap.start <= u < q <= gap.cap and i < gap.e
    assert base.accepts(i, u) != alt.accepts(i, u)
    retained = base if base.accepts(i, u) else alt
    assert retained.accepts(i, u)
    return retained, i


def charges():
    # Requirement 2 has three independent columns. Use abstract code widths.
    g = interval(28, 2, 3, 12)
    lo = World((g,))
    hi = lo.add(0)
    assert lo.reply(encode(16, 0, 1, False)) and not hi.reply(encode(16, 0, 1, False))
    assert not lo.reply(encode(16, 2, 1, True)) and not hi.reply(encode(16, 2, 1, True))
    old = encode(16, 2, 4 * g.d + 2, True)
    assert old > g.cap and hi.reply(old) and not lo.reply(old)
    # Negative polarity on a nested summary. Keep the unmarked side.
    first, i = compare(lo, hi, 0, 1, 256, False)
    assert (first, i) == (lo, 1)
    m = fresh(g.cap)
    lo = first.extend(interval(m, 2, 2, 12))
    b = 1 << m.bit_length()
    second, i = compare(lo, lo.add(1), 1, 0, b, True)
    assert i == 0 and len(second.raw) == 1
    assert second.accepts(1, 510) and second.accepts(0, m + 1)
    assert not second.accepts(0, m)
    # Earlier charges survive. A hidden alternative changes no path reply.
    m = fresh(lo.windows[-1].cap)
    lo = second.extend(interval(m, 2, 2, 12))
    hi = lo.add(2)
    b = 1 << m.bit_length()
    for idx, polarity in product(range(2), (False, True)):
        for k in range(1, m.bit_length() + 3):
            q = encode(2**k, idx, 1, polarity)
            assert lo.reply(q) == hi.reply(q)
    third, i = compare(lo, hi, 2, 0, b, False)
    assert third == hi and i is None
    # Later windows can cover a delayed address without changing its level.
    ext = third.extend(interval(old - 1, 0, 1, 12))
    assert ext.level(16, 2) == 14 and ext.reply(old) == third.reply(old)
    assert all(first.reply(q) == ext.reply(q) for q in range(g.cap + 1))
    print("charges 1 then 0, then uncharged replay, preserved first prefix", g.cap)


def endpoints():
    count = 0
    for w, d in product(range(1, 1025), range(1, 10)):
        m = 16 * w + 8
        assert 4 * (m // 4) ** (4 * d + 2) > m ** (2 * d)
        count += 1
    # e=0 has no protected source, even at the left or right endpoint.
    for first, last in [(24, 160), (16, 24), (16, 23), (28, 160)]:
        world = World((Window(first, last, 0, 2),))
        assert world.level(1, 0) == (10 if first <= 24 <= last else 1)
    print("delay inequalities", count, "interval endpoints", 4)


def paths():
    # Simulate only the size and pair encoding on small stopping trees.
    cases = 0
    for k in (1, 2, 3):
        for t in range(4):
            size = 2 * (1 + k * t)
            for bits in product((0, 1), repeat=k * t):
                def names(flag):
                    out = []
                    for i, b in enumerate((flag,) + bits):
                        out.extend([2 * i + 2 - b, 2 * i + 1 + b])
                    return out

                yes, no = names(1), names(0)
                assert sorted(yes) == list(range(1, size + 1))
                assert yes[2:] == no[2:] and yes[:2] == no[:2][::-1]
                for labels, flag in [(no, 0), (yes, 1)]:
                    decoded = tuple(int(x < y) for x, y in zip(labels[::2], labels[1::2]))
                    assert decoded == (flag,) + bits
                for n in range(5):
                    assert (size <= 2 * (1 + k * n)) == (t <= n)
                cases += 1
    print("path encodings with both flags", cases)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    addresses()
    through()
    endpoints()
    charges()
    paths()
