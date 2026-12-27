"""Compare the pointed reads of the published timer with a flat bit stream."""
from hashlib import sha256
from pathlib import Path
import sys

folder = Path(__file__).resolve().parent.parent / "logic-clock-sparse"
digest = "2c0b5c087843b0dbfc3013fe1576cde88e86a6633e13b013a1b11950fe1dce39"
assert sha256((folder / "timer.py").read_bytes()).hexdigest() == digest
sys.path.insert(0, str(folder))
from timer import clock  # noqa: E402


def reference(r, h):
    """Decode a bit by division of its offset, without a carry or lap counter."""
    base = 1 << r
    s = r + 1
    yield from "0" * base
    for width in range(1, h + 1):
        for offset in range(s * width * base**(width + 1)):
            block, digit_bit = divmod(offset, s)
            serial, column = divmod(block, width)
            if digit_bit == 0:
                yield "1" if column + 1 == width else "0"
            else:
                bit = column*r + digit_bit - 1
                yield "1" if serial >> bit & 1 else "0"


def exercise(r, h):
    step = clock(r)
    s = r + 1
    data = "<" + "".join(reference(r, h))
    n = len(data) - 1
    expected = {}
    size = 1 << r
    for width in range(1, h + 1):
        size += s * width * 2**(r*(width+1))
        expected[size] = s * width
    assert size == n

    # Fresh leader cell j+1 after consuming j letters. All words sharing
    # those j letters have had the same moves and states. Permit a finite
    # number of stationary checks, detecting a cycle if there is one.
    state, back, front = step((), "<", "<")
    assert back == front == 1
    peak = 0
    seen = {}
    for j in range(n+1):
        def probe(symbol):
            q = state
            rear = symbol if back == front else data[back]
            idle = set()
            while True:
                assert q not in idle
                idle.add(q)
                q, i, b = step(q, rear, symbol)
                if q is False or q is True or i or b:
                    return q, i, b

        assert front == j + 1 and back <= front
        assert peak * r <= s * (j+1).bit_length()
        halt, dx, dy = probe(">")
        assert dx == dy == 0 and (halt is True or halt is False)
        if halt:
            seen[j] = peak
        if j == n:
            break
        expected_bit = data[front]
        # One failed read here excludes every suffix beyond a first error.
        stop, dx, dy = probe("1" if expected_bit == "0" else "0")
        assert stop is False and dx == dy == 0
        state, dx, dy = probe(expected_bit)
        assert dy == 1 and dx in (0, 1) and state is not True and state is not False
        back += dx
        front += dy
        if front - back > peak:
            peak = front - back
            attempted = (peak + s - 1) // s
            assert j >= 2**(r*attempted)
    assert seen == expected
    print("digit bits", r, "EOF tests", n+1, "wrong bits", n, "accepted", seen)


if __name__ == "__main__":
    for example in [(3, 3), (4, 2), (5, 2), (8, 1)]:
        exercise(*example)
