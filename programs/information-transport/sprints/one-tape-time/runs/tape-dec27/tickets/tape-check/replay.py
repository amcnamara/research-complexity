"""Independent tests for the pinned alternating-block statement. Run with Python 3.12+."""

from itertools import product

BITS = "01"
BLANK = "_"
END = "$"
STATES = ("init", "first", "header", "load", "second", "odd", "even", "bad")
TURN = {"load": "second", "second": "odd", "odd": "even", "even": "odd"}
LEFTWARD = {"load", "odd"}


def transition(q, symbol, cell):
    """Return a final bit or (control, write, work step, input advance)."""
    if q == "init":
        return "first", cell, 1, 0
    if symbol == END:
        return cell == BLANK and q in ("odd", "even")
    if q in ("first", "header") and symbol == "1":
        return "header", "0", 1, 1
    if q == "header":  # delimiter
        return "load", cell, -1, 1
    if q in TURN:
        step = -1 if q in LEFTWARD else 1
        if cell == BLANK:
            return TURN[q], BLANK, -step, 0
        if q == "load" or cell == symbol:
            return q, symbol, step, 1
    return "bad", cell, 1, 1  # consume this bit and drain through EOF


TABLE = {key: transition(*key) for key in product(STATES, BITS + END, BITS + BLANK)}


def run(word):
    """Only a table lookup sees the scanned symbols. The harness checks time."""
    tape = {}
    stream = word + END
    i = h = 0
    q = "init"
    for t in range(1, 2 * len(word) + 3):
        action = TABLE[q, stream[i], tape.get(h, BLANK)]
        if isinstance(action, bool):
            assert i == len(word)
            return action, t
        q, tape[h], step, advance = action
        h += step
        i += advance
        assert h >= 0
    raise AssertionError(("timeout", word))


def member(word):
    """Independent definition by adjacent block comparisons."""
    m = word.find("0")
    data = word[m + 1:]
    if m <= 0 or len(data) < 3 * m or len(data) % m:
        return False
    return all(data[i:i + m] == data[i - m:i][::-1] for i in range(m, len(data), m))


def check(word, expected=None):
    result, steps = run(word)
    assert result == member(word), word
    if expected is not None:
        assert result == expected, word
    if result:
        m = word.index("0")
        k = (len(word) - m - 1) // m
        assert steps == len(word) + k + 1
    return result


def words(n):
    return map("".join, product(BITS, repeat=n))


def encode(x, k):
    return "1" * len(x) + "0" + (x + x[::-1]) * (k // 2) + x * (k % 2)


def exhaustive(limit):
    """Also reconstruct all nonempty rows from raw short inputs, without encode."""
    rows = {}
    accepted = 0
    for n in range(limit + 1):
        for word in words(n):
            if not check(word):
                continue
            accepted += 1
            m = word.index("0")
            for cut in range(2 * m + 1, n - m + 1):
                bucket = rows.setdefault((n, m, cut), {})
                bucket.setdefault(word[:cut], set()).add(word[cut:])
    expected = {(n, m, c) for n in range(limit + 1) for m in range(1, n)
                if n >= 4 * m + 1 and (n - 1) % m == 0
                for c in range(2 * m + 1, n - m + 1)}
    assert rows.keys() == expected
    for (_, m, _), matrix in rows.items():
        assert all(len(row) == 1 for row in matrix.values())
        assert len(matrix) == len(set(map(frozenset, matrix.values()))) == 2**m
    print(f"raw inputs {2**(limit+1)-1}, accepted {accepted}, complete slices {len(rows)}")


def splices():
    cuts = pairs = controls = 0
    for m in range(1, 6):
        for k in range(3, 7):
            legal = [encode(x, k) for x in words(m)]
            lo, hi = 2 * m + 1, len(legal[0]) - m
            for c in range(lo, hi + 1):
                cuts += 1
                for a, b in product(legal, repeat=2):
                    check(a[:c] + b[c:], a == b)
                    pairs += 1
            # A one-symbol error in either inclusive limit breaks injectivity.
            assert len({w[:lo - 1] for w in legal}) == 2**(m - 1)
            assert len({w[hi + 1:] for w in legal}) == 2**(m - 1)
            controls += 2
    print(f"eligible cuts {cuts}, ordered splices {pairs}, adjacent controls {controls}")


def stress():
    cases = 0
    for x, k in [("0", 4097), ("1", 4096), ("011", 71), ("01" * 64, 5),
                 ("0" * 256 + "1", 4)]:
        w = encode(x, k)
        check(w, True)
        cases += 1
        m = len(x)
        for j in range(1, min(k, 6)):
            c = m + 1 + j * m
            for pos in (c - 1, c):
                check(w[:pos] + ("0" if w[pos] == "1" else "1") + w[pos + 1:], False)
                cases += 1
        for length in range(1, m + 1):
            check(w[:-length], length == m and k >= 4)
            cases += 1
    for tail in ("", "0", "0" + "1" * 8191, "0" + "0" * 8192):
        check("1" * 8192 + tail, False)
        cases += 1
    print(f"long or perturbed words {cases}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that checks are enabled")
    exhaustive(16)
    splices()
    stress()
