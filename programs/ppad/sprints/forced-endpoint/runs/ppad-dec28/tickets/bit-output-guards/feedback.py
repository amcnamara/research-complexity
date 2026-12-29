"""Exhaust the two independent feedback tests at m=8 with two-element blocks."""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
from subprocess import check_output

ROOT = Path(__file__).resolve().parents[8]
BASE = Path(__file__).resolve().parent.parent / "bit-shared-guards"
PIN = "90fcafbbd474108f2c84d584852fa9257830e2a2"


def fixture(stem):
    src = BASE / (stem + ".py")
    assert src.read_bytes() == check_output(
        ["git", "show", f"{PIN}:{src.relative_to(ROOT)}"], cwd=ROOT)
    spec = spec_from_file_location(stem, src)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cases = fixture("cases")
p, Z, O = cases.p, cases.Z, cases.O
cases.width(3)
M, W, q = p.M, p.W, 2
FLAGS = range(4, 8)
KEYS = list(product((0, 1), FLAGS))
DIGITS = list(product((0, 1), repeat=len(KEYS)))
AND, NAND, TEST, REV = "0001", "1110", "0100", "0010"


def offset(key, slot):
    side, j = key
    return len(p.HEADER) + (side*M+j)*p.BITS + 2 + (slot+1)*W - 1


def check_word(word, feedback, answer):
    assert tuple(int(word[offset(k, 1)]) for k in KEYS) == feedback
    edges, colours = p.graph(word)
    assert colours == {int(answer)} and len(edges) == 1+int(answer)


def opposite(assignment, key):
    fixed = {k: (k[1] ^ 2) & ~1 | value for k, value in zip(KEYS, assignment)}
    side, j = key
    b = 1
    i = fixed[key]
    s, r = [Z]*M, [Z]*M
    for a in FLAGS:
        s[a] = ((b, fixed[0, a]), AND)
        r[a] = ((b, fixed[1, a]), AND)
    if side == 0:
        s[0] = ((i,), "01")
        s[i] = ((b, fixed[0, i]), NAND)
        h = fixed[1, i]
        r[i] = ((b, h), TEST) if h == j else ((j, h), REV)
    else:
        s[0] = ((j,), "01")
        s[j] = ((b, fixed[0, j]), NAND)
        h = fixed[0, i]
        s[i] = ((b, h), TEST) if h == j else ((j, h), REV)
    words = []
    for delta in (0, 1):
        (r if side else s)[j] = ((b, i ^ delta), TEST)
        word = p.pack(s, r)
        digits = tuple(v ^ (delta if k == key else 0) for k, v in zip(KEYS, assignment))
        check_word(word, digits, 1-delta)
        words.append(word)
    assert [t for t, (a, c) in enumerate(zip(*words)) if a != c] == [offset(key, 1)]


def parity(block_swaps):
    sigma = {j: j ^ 2 ^ block_swaps[(j-4)//2] for j in FLAGS}
    inverse = {v: k for k, v in sigma.items()}
    fixed = tuple((sigma if side == 0 else inverse)[j] & 1 for side, j in KEYS)
    for digits in DIGITS:
        data = dict(zip(KEYS, digits))
        s = [((1,), "01"), ((1,), "10"), Z, O] + [Z]*4
        r = [Z, ((0,), "01"), Z, ((0,), "01")] + [Z]*4
        for j, h in sigma.items():
            s[j] = ((q+data[0, j], h), REV)
            r[h] = ((q+data[1, h], j), AND)
        word = p.pack(s, r)
        assert tuple(int(word[offset(k, 0)]) for k in KEYS) == digits
        check_word(word, fixed, not any(data[0, j] & data[1, sigma[j]] for j in FLAGS))
    return fixed


def run():
    for assignment in DIGITS:
        for key in KEYS:
            opposite(assignment, key)
    print(f"m=8, q=2, {len(DIGITS)*len(KEYS)} prescribed opposite pairs")
    frames = [parity(x) for x in product((0, 1), repeat=2)]
    assert all(a != b for a, b in zip(frames[0], frames[-1]))
    print(f"{len(frames)} frames, {len(DIGITS)} parity assignments each, "
          "two complementary fixed words")
    labels, essential = cases.family()
    assert {offset(k, 1) for k in KEYS} <= essential
    print(f"{len(KEYS)} feedback positions covered separately in {len(labels)} error rows")


if __name__ == "__main__":
    run()
