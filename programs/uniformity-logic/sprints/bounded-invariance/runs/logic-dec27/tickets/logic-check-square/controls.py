"""Adversarial inputs to the pinned forward verifier. Run from the repo root.

The generators are independent of the pinned encoder. Only the one-tape
decider is imported. The final packed-cell experiment is a separate model.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
import subprocess
import types


def load_control():
    path = Path(__file__).resolve().parents[1] / "logic-clock-square/square.py"
    rev = "3352be8b3eb7c38c18ca76192e0b9983cd5e2000"
    obj = rev + ":" + path.relative_to(Path.cwd()).as_posix()
    raw = subprocess.check_output(["git", "show", obj])
    assert sha256(raw).hexdigest() == "25b9c984ae74b2e871efb2c3085227fa18cd92799becae43290e5dfd55d23515"
    mod = types.ModuleType("pinned_square")
    exec(compile(raw, obj, "exec"), mod.__dict__)
    return mod


S = load_control()
B, D = 9, 8
assert (S.B, S.D, S.TIMER, S.STOP, S.STAY, S.RIGHT, S.LEFT) == (B, D, 0, 1, 2, 3, 4)


def layout(level):
    flags = []
    for _ in range(level):
        flags = [b for f in flags for b in ([1, 0, 0] if f else [0])] + [1]
    assert sum(flags) == level and len(flags) == level**2
    return flags


def row(level, value, tag=0, pos=-1):
    digits = []
    for i, selected in enumerate(layout(level)):
        digit = 0
        if selected:
            value, digit = divmod(value, 2 if tag else D)
        flags = 4 * (i == level**2 - 1) + 2 * selected + (i == pos)
        digits.append(format(64 * flags + 8 * tag + digit, "09b"))
    return "".join(digits)


def timer(level):
    lap = "".join(row(level, x) for x in range(D**level))
    return D * lap


def trace(level, moves):
    pos, out = 0, []
    for i, move in enumerate(moves + (1,)):
        out.append(row(level, i+1, move, pos))
        pos += (move == 3) - (move == 4)
    return "".join(out)


def accepts(bits):
    h = S.Heads(bits)
    try:
        S.verify(h)
        ok = True
    except S.Reject:
        ok = False
    assert h.peak <= (len(bits)+1).bit_length()**2
    return ok


def switches():
    prefix, trials = "0" * D, 0
    for j in (1, 2):
        prefix += timer(j)
        for level in (j, j+1):
            t = 2**(level-1) - 1
            suffix = (timer(level) if level > j else "") + trace(level, (2,)*t)
            for code in range(1 << B):
                candidate = format(code, "09b")
                assert accepts(prefix + candidate + suffix[B:]) == (candidate == suffix[:B])
                trials += 1
            # Remove/duplicate a whole old lap, preserving the digits at the seam.
            lap = B * j*j * D**j
            assert not accepts(prefix[:-lap] + suffix)
            assert not accepts(prefix + prefix[-lap:] + suffix)
    print(trials, "first-block replacements and 8 whole-lap edits passed")


def fragment(level, moves):
    final_timer = row(level, D**level - 1)
    h = S.Heads(final_timer + trace(level, moves), fragment_width=len(final_timer))
    try:
        S.history(h, h.pair())
        return "accept"
    except S.Reject as e:
        return str(e)


def histories():
    # At time 25 the terminal move can cross the budget. At time 31
    # exactly that early excursion is affordable, even if it ends at 25.
    early = (3,)*25
    assert fragment(5, early[:-1] + (2,)) == "accept"
    assert fragment(5, early) == "right exit"
    assert fragment(5, early + (2,)*5) == "right exit"
    assert fragment(6, early + (2,)*5) == "top bit"
    assert fragment(6, early + (2,)*6) == "accept"
    assert fragment(5, (2,)*31) == "overflow"
    assert fragment(6, (2,)*31) == "accept"
    assert fragment(7, early + (2,)*6) == "top bit"
    # Compare possible level guesses against a direct count of distinct cells.
    trials = 0
    for t in range(7):
        for moves in product((2, 3, 4), repeat=t):
            pos, seen = 0, {0}
            for a in moves:
                pos += (a == 3) - (a == 4)
                seen.add(pos)
            level = (t+1).bit_length()
            legal = min(seen) >= 0 and len(seen) <= level**2
            for j in range(1, 5):
                assert (fragment(j, moves) == "accept") == (legal and j == level)
                trials += 1
    print(trials, "short history fragments and 8 terminal/early budget cases passed")


def packed(old, new, moves, width):
    """Two tapes with two cells per block. Check a selected joint move
    locally, treating a left motion at the origin as clamped.
    """
    def flag(bits, p):
        return 0 <= p < width and bool(bits[p//2] & (1 << (p % 2)))

    for x, y, step in zip(old, new, moves, strict=True):
        if sum(v.bit_count() for v in y) != 1:
            return False
        for p in range(width):
            expected = any(flag(x, q) and max(0, q+step) == p for q in (p-1, p, p+1))
            if flag(y, p) != expected:
                return False
    return True


def packed_controls():
    def encode(p, w):
        return [int(p//2 == block) << (p % 2) for block in range(w//2)]

    trials = 0
    for j in (1, 2):
        width = 2*j*j
        # The choice is shared. Never allow one tape to take each rule.
        rules = ((1, -1), (-1, 1), (0, 0))
        for a, b in product(range(width), repeat=2):
            old = (encode(a, width), encode(b, width))
            for da, db in rules:
                want = max(0, a+da), max(0, b+db)
                for x, y in product(range(width), repeat=2):
                    new = (encode(x, width), encode(y, width))
                    assert packed(old, new, (da, db), width) == ((x, y) == want)
                    trials += 1
        if j == 2:
            old = encode(1, width), encode(3, width)
            mixed = encode(2, width), encode(4, width)
            assert all(not packed(old, mixed, move, width) for move in rules)
    print(trials, "packed two-tape comparisons and a mixed-rule rejection passed")


if __name__ == "__main__":
    assert __debug__
    switches()
    histories()
    packed_controls()
