"""Finite falsification tests for first hits, cuts and the two prefix estimates."""

from fractions import Fraction as F
from itertools import product


def move(heads, mask, end):
    return tuple(min(end, p + ((mask >> i) & 1)) for i, p in enumerate(heads))


def short_run(bits, script):
    tape = "<" + bits + ">"
    heads = (0, 0, 0)
    for t, code in enumerate(script, 1):
        symbols = tuple(tape[p] for p in heads)
        # At each step the eight codes give all eight attempted move masks.
        mask = code ^ sum((bit == "1") << i for i, bit in enumerate(symbols))
        heads = move(heads, mask, len(bits) + 1)
        state = t if t < 4 else ("reject" if symbols[0] != "1" else "accept")
        yield heads, state


def first_hits():
    runs = hits = arrivals = terminal = 0
    for m in range(5):
        for letters in product("01", repeat=m):
            word = "".join(letters)
            for script in product(range(8), repeat=4):
                runs += 1
                peak, at_end = 0, False
                for t, (heads, state) in enumerate(short_run(word, script), 1):
                    high, low = max(heads), min(heads)
                    if high - low > peak:
                        assert not at_end and high - low == peak + 1
                        peak += 1
                        hits += 1
                        terminal += t == 4
                        arrivals += high == m + 1
                        for bit in "01":
                            # Test both choices at the fresh maximum.
                            prefix = word[:high-1] + bit
                            assert len(prefix) == high <= t
                            assert list(short_run(prefix, script))[t-1] == (heads, state)
                    at_end |= high == m + 1
    assert arrivals > 0 and terminal > 0
    print("runs, first hits, marker hits, terminal hits", runs, hits, arrivals, terminal)
    for k in range(1, 61):
        for delta in (-1, 0, 1):
            m = (1 << k) - 2 + delta
            if m >= 0:
                assert (m + 1).bit_length() == k + (delta > 0)
        d = k + 10
        for b in (0, 1, 7, 1000):
            # Sample fixed prefix a = 5 at the largest replay length.
            size = 5 + (1 << d) + d + b + 1
            assert (size + 1).bit_length() + b <= d + b + 1


def cut_trace(word):
    """A leader exchange, a stall, a return of span two, then a loop or halt."""
    tape = "<" + word + ">"
    heads, state = (0, 0, 0), "start"
    steps = {"start": (7, "one"), "one": (4, "two"), "two": (4, "cut"),
             "cut": (0, "stall"), "stall": (3, "look"), "look": (3, "tie"),
             "tie": (1, "pass"), "pass": (6, "one"), "loop": (0, "loop")}
    for _ in range(32):
        small = min(heads)
        record = state, tuple(p-small for p in heads), tape[small:max(heads)+1]
        yield record
        if state == "reject":
            break
        mask, dest = steps[state]
        if state == "look" and tape[heads[0]] == "1":
            mask, dest = 4, ("reject" if tape[heads[2]] == "0" else "loop")
        heads = move(heads, mask, len(word)+1)
        state = dest


def cuts():
    for last in "01":
        word = "00000001" + last
        records = list(cut_trace(word))
        i, j, k = [t for t, v in enumerate(records) if v[0] == "cut"]
        assert records[i] == records[j]
        # Keep the first closed interval. Supply the suffix beyond the second.
        replay = list(cut_trace(word[:3] + word[6:]))
        assert replay[i:i+len(records)-j] == records[j:]
        if last == "0":
            # At the third cut only the unscanned interior differs.
            assert records[i][0:2] == records[k][0:2]
            assert records[i][2] == "000" and records[k][2] == "010"
            assert records[i+3][0] == "tie" and records[k+3][0] == "reject"
        else:
            assert records[-1] == records[-2] and records[-1][0] == "loop"
    print("whole interval replays, scanned symbols alone fail")


def joins():
    probabilities = {}
    for j in range(1, 9):
        leading = [("".join(bits) + "1").index("1") for bits in product("01", repeat=j)]
        successes = sum(x+y >= j for x in leading for y in leading)
        probabilities[j] = F(successes, 4**j)
        assert probabilities[j] == F(j+2, 2**(j+1))
    for j in range(1, 5):
        assert probabilities[j]**2 / probabilities[2*j] == F((j+2)**2, 4*(j+1)) > 1
    print("one-step success squared, two-step success", probabilities[1]**2, probabilities[2])


def scores():
    # Cells of a 4 by 4 grid. One good bit and one forbidden bit per good bit.
    # Coordinates are prefix lengths. Every cell rule uses only earlier bits.
    n = 4
    strings = list(product(range(2), repeat=n))
    us, vs = {}, {}
    misses = 0
    for x, y in product(strings, repeat=2):
        marks, good, hit = set(), set(), set()
        for i, j in product(range(n), repeat=2):
            left, top = sum(x[:i]), sum(y[:j])
            if (left + top + i + 2*j) % 3:
                marks.add((i, j))
                if y[j] == (left + top + i + j) % 2:
                    good.add((i, j))
                    if x[i] == (top + y[j] + j) % 2:
                        hit.add((i, j))
        tried, reserved = set(), set()
        for j in range(n):
            for i in range(n):
                if (i, j) in marks and i not in reserved:
                    tried.add(j)
                    if (i, j) in good:
                        reserved.add(i)
                    break
        chosen = {min((a, b) for a, b in good if a == i) for i, _ in good}
        assert all(i in reserved or j in tried for i, j in marks)
        assert reserved <= {i for i, _ in chosen} and len(reserved) <= len(tried)
        u = F(1, 2)**len(reserved) / F(3, 4)**len(tried)
        v = 0 if chosen & hit else 2**len(chosen)
        us[x, y], vs[x, y] = u, v
        if not hit:
            misses += 1
            assert u*v >= F(4, 3)**len(tried)
    assert 0 < misses < len(us)
    assert all(sum(us[x, y] for y in strings) == len(strings) for x in strings)
    assert all(sum(vs[x, y] for x in strings) == len(strings) for y in strings)
    print("prefix grids, grids without hits, conditional score means", len(us), misses, 1)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    first_hits()
    cuts()
    joins()
    scores()
