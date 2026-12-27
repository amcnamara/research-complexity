"""Tiny history and hostile release controls, independent of the machine encoding."""
from itertools import product


def step(row):
    # Copy the source bit and the inert bit. The answer is a literal template.
    return row[0], row[1], 1-row[0]


def check():
    rows = list(product((0, 1), repeat=3))
    typed = kept = spurious = 0
    for a, b, c, d in product(rows, repeat=4):
        x = a[0]
        initial = (x, 0, 0)
        one = step(initial)
        two = step(one)
        source_true = two[2] == 1
        canonical = (a, b, c, d) == (initial, one, one, two)
        bad_local = a != initial or b != step(a) or d != step(c)
        mismatch = any(u != v for u, v in zip(b, c))
        aux_true = not (bad_local or mismatch or d[2] == 0)
        assert aux_true == (canonical and source_true)
        typed += 1
        kept += aux_true
        spurious += source_true and not bad_local and not aux_true
    assert kept == 1 and spurious
    print("two pairs, true representations, local successes losing truth", typed, kept, spurious)


def frames():
    checked = naive = 0
    # One proof system can only return a true comparison formula.
    for old_true, aux_true, valid, matches in product((False, True), repeat=4):
        if matches and not aux_true:
            continue
        if valid and aux_true and not old_true:
            continue  # Link hypothesis.
        assert not (valid and matches) or old_true
        naive += matches and not old_true
        checked += 1
    assert naive > 0
    print("legal target outcomes, unsafe if validity is skipped", checked, naive)


if __name__ == "__main__":
    check()
    frames()
