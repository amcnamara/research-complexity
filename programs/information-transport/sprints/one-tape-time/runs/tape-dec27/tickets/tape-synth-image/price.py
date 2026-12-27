"""Check translated consumer tracks and a coordinatewise regular control."""

from machines import produce, target, words, consume, pair


def translate(size, b, delta):
    """Only the test harness knows the full size and absolute coordinates."""
    assert abs(delta) <= b
    base = b
    old = {base + i: (i == 0, i == size - 1, i == size // 2, i % 2)
           for i in range(size)}
    expected = {i + delta: v for i, v in old.items()}
    new = {}
    moves, head = 0, base

    def walk(distance):
        nonlocal head, moves
        assert abs(distance) <= 2 * b
        for _ in range(abs(distance)):
            head += 1 if distance > 0 else -1
            assert head >= 0
            moves += 1

    while True:
        buf = []
        for _ in range(b):
            buf.append(old.pop(head))
            if buf[-1][1] or len(buf) == b:
                break
            walk(1)
        # From last cell read to the translated start.
        walk(delta - len(buf) + 1)
        for i, cell in enumerate(buf):
            if i:
                walk(1)
            assert head not in new
            new[head] = cell
        if buf[-1][1]:
            break
        walk(1 - delta)
    while not new[head][0]:
        walk(-1)
    assert not old and new == expected and head == base + delta
    assert moves <= 6 * (size + b)
    return moves


def xor(x, y):
    return "".join("1" if a != b else "0" for a, b in zip(x, y, strict=True))


def flips():
    trials = 0
    for n in range(13):
        y = target(n)
        for s in words(n):
            other = xor(s, y)
            assert xor(other, y) == s
            assert consume(produce(s)) == (produce(other) == "0" * n)
            trials += 1
    pairs = 0
    for n in range(8, 129):
        y = target(n)
        m = n // 8
        x = ("01" * m)[:m]
        for z in (x, "1" + x[1:]):
            s = pair(y, x, z)
            other = xor(s, y)
            assert consume(produce(s)) == (x == z) == (produce(other) == "0" * n)
            pairs += 1
    return trials, pairs


def check():
    count = 0
    for b in range(1, 18):
        for delta in range(-b, b + 1):
            for size in range(1, 35):
                translate(size, b, delta)
                count += 1
    print("translations, raw flips, paired flips", count, *flips())


if __name__ == "__main__":
    check()
