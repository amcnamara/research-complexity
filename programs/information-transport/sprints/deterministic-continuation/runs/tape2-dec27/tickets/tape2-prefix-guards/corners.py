"""Finite gate audit, doubling the exact core examples from the pinned review."""

from collections import Counter
from itertools import product
from pathlib import Path
import runpy
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "lean" / "lean-toolchain").is_file())
PIN = "b0da71b40278269c5fb385cd4785a949ae98cabe"
SOURCE = (HERE.parent / "tape2-check-choices" / "labels.py").relative_to(ROOT)


def parent():
    with tempfile.TemporaryDirectory() as scratch:
        path = Path(scratch) / "labels.py"
        path.write_bytes(subprocess.check_output(
            ["git", "show", f"{PIN}:{SOURCE.as_posix()}"], cwd=ROOT
        ))
        return runpy.run_path(str(path))


src = parent()
# Keep both copies of each truth vector. The new highest address bit is z.
HALF = src["N"]
ALL = (1 << (2 * HALF)) - 1
LOW = src["ONES"]
LAST = 1 << (2 * HALF - 1)
START = HALF + src["START"]
K, C = 2, 6
BUDGET = C + 2 * K + 3
PINS = [src["primary"](i, 2 * HALF) for i in range(15)]
X = range(4, 12)
D = (2, 3)
Z = 14


def twice(value):
    return value | (value << HALF)


def fix(word, j, value, essential=False):
    zero = word & (ALL ^ PINS[j])
    one = (word & PINS[j]) >> (1 << j)
    if essential:
        assert zero != one
    chosen = one if value else zero
    return chosen | (chosen << (1 << j))


def guard_loss(word, core, items):
    # Try every choice of last selected bit for the mixed corner lemma.
    bits = [j for j in X if items & (1 << ((j - 4) // 2))]
    assert len(bits) == 2 * items.bit_count()
    for last in bits:
        partial = word
        for j in bits:
            if j != last:
                partial = fix(partial, j, 1, True)
                assert partial not in (0, ALL)
        for z, x in product(range(2), repeat=2):
            cofactor = fix(fix(partial, last, x), Z, z)
            assert (cofactor != core) == ((z, x) == (1, 0))
    return C + len(bits) - 1 + 3


def defect_loss(word, core, union):
    # First remove variables used by a mask, then test *every* unused variable.
    active = [j for j in X if union & (1 << ((j - 4) // 2))]
    for j in active + [i for i in X if i not in active]:
        word = fix(word, j, 1, True)
        assert word not in (0, ALL)
    word = fix(word, D[0], 1, True)
    assert word not in (0, ALL)
    assert fix(word, D[1], 0, True) == core
    return C + len(X) + len(D)


def decode(suffix, u, a, beta):
    """On a structurally verified prefix of exact core cost.

    Two-bit payload, then 256 values of X, eight repetitions of p per X.
    A malformed column requests fallback. This is a functional test only.
    """
    payload = suffix & 3
    stream = suffix >> 2
    live = 0xffff if beta else 0x5555
    first = None
    for x in range(256):
        block = (stream >> (16 * x)) & 0xffff
        if first is None and block & 1:
            first = x
            if (first ^ (first >> 1)) & 0x55:
                return None
        expected = live if first is not None and x & first == first else 0
        diff = expected ^ block
        if diff and (x != 255 or diff != 0x8000):
            return None
    if first is None or stream >> 4096:
        return None
    selected = sum(3 << (2 * i) for i in range(4) if a >> i & 1)
    return payload == u and first & selected == first and not diff


def audit():
    counts = Counter()
    for beta in range(2):
        rows, columns = set(), set()
        for u, a in product(range(4), (5, 6, 9, 10)):
            base = src["build"](beta, u, tuple(src[s] for s in "PRYZ"), LOW)
            core = twice(base)
            amask = twice(src["guard"](a))
            prefix = core & (LOW | amask) & ((1 << START) - 1)
            assert prefix & LOW == base
            rows.add(prefix)
            for v, t in product(range(4), range(16)):
                # Use the actual old suffix bits without altering any entry.
                live = LOW if beta else LOW ^ src["P"]
                table = live & src["guard"](t) & src["Y"] & src["Z"]
                suffix = (table | (v << src["START"])) >> src["START"]
                columns.add(suffix)
                word = prefix | (suffix << START)
                assert (word & LAST != 0) == bool(beta)
                assert word >> START == suffix
                assert decode(suffix, u, a, beta) == (u == v and t & a == t)
                assert decode(suffix ^ (LAST >> START), u, a, beta) is False
                assert decode(suffix ^ 4, u, a, beta) is None
                if v != u:
                    assert defect_loss(word, core, a | t) > BUDGET
                    assert defect_loss(word ^ LAST, core, a | t) > BUDGET
                    counts["wrong payload"] += 1
                    counts["both changes"] += 1
                    continue
                lower = guard_loss(word, core, a | t)
                if t & ~a:
                    assert lower > BUDGET
                    assert defect_loss(word ^ LAST, core, a | t) > BUDGET
                    counts["flipped forbidden"] += 1
                    if (t & ~a).bit_count() == 1:
                        assert lower == BUDGET + 1
                        counts["one forbidden"] += 1
                    counts["forbidden"] += 1
                    continue
                # Formula (2), including the empty and full requests.
                extra = a & ~t
                keep = twice(src["guard"](t))
                condition = twice(src["Y"] | src["guard"](extra))
                assert word == core & (LOW | (keep & condition))
                assert lower <= C + 2 * K + 2 + bool(extra) <= BUDGET
                if not extra:
                    assert lower == BUDGET - 1
                    counts["full set"] += 1
                counts["matching"] += 1
                assert defect_loss(word ^ LAST, core, a) > BUDGET
                counts["flipped"] += 1
        assert (len(rows), len(columns)) == (16, 64)
    assert counts == {"matching": 128, "flipped": 128, "full set": 32,
                      "wrong payload": 1536, "both changes": 1536,
                      "forbidden": 384, "one forbidden": 256, "flipped forbidden": 384}
    return counts


if __name__ == "__main__":
    src["exact_cores"]()
    print("guarded labels at", BUDGET, dict(audit()))
