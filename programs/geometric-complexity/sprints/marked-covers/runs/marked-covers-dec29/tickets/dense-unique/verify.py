"""Adverse tests for the literal cap sweep, label frames and signed closure."""

from itertools import combinations, permutations, product

from actions import (D, X, Y, Z, ONE, SEEDS, apply_crossing, backward, decode,
                     encode, forward, inv, mul, read, slits, vector)
from layout import bounds, levels, old_letters, rectangle
from test_triangle import published


source = published("single-fibers/family.py")
frame = published("framed-period/replay.py")
sym = list(permutations(ONE))


def window_test():
    assert slits(1) == (3, 2) and slits(-1) == (-2, -3)
    positive = dict(first=1, direction=1)
    negative = dict(first=1, direction=-1)
    wrong = lost = 0
    for a, b in product(sym, repeat=2):
        block = [a, inv(a), b, inv(b)]
        assert read(block, positive) == mul(b, inv(a))
        assert read(block, negative) == mul(a, inv(b))
        wrong += mul(inv(a), b) != read(block, positive)
        stripped = [a, b]
        apply_crossing(stripped, 1)
        lost += stripped[1] != a
        for sign in (1, -1):
            labels = block.copy()
            for i in (2, 1, 3, 2):
                apply_crossing(labels, sign*i)
            assert labels == block[2:] + block[:2]
    assert wrong == lost > 0
    print("ordered pairs", len(sym)**2, "wrong from front", wrong, "one-leg failures", lost)


def check_layout(n):
    h = bounds(n)
    k = n + 1
    old = source["manifold"](n)
    assert list(old_letters(n)) == old["crossings"]
    for key in ("strands", "top_caps", "bottom_caps", "start_down", "slope"):
        assert h[key] == old[key]
    assert h["old_crossings"] == len(old["crossings"])
    word, seen = [], set()
    # Track all physical legs individually with no use of stage parity.
    at = [(j, direction) for j in range(-2, n+1) for direction in (1, -1)]
    init = at.copy()
    pos = 9
    writhe = 0
    forward_count = 4*h["marks"]
    for count, row in enumerate(levels(n), 1):
        assert pos == row["y"]
        if "crossings" in row:
            occupied = set()
            for a in row["crossings"]:
                j = abs(a)-1
                assert 0 <= j < h["strands"] - 1
                assert occupied.isdisjoint((j, j+1))
                occupied.update((j, j+1))
                writhe += (1 if a > 0 else -1) * at[j][1] * at[j+1][1]
                at[j], at[j+1] = at[j+1], at[j]
                word.append(a)
                if len(word) == forward_count:
                    assert at[:4] == init[:4]
                    assert at[4:] == [(i, d) for i in reversed(range(k)) for d in (1, -1)]
                    assert writhe == 0
                if len(word) == 2*forward_count:
                    assert at == init and writhe == 0
            pos += 16
            continue
        assert pos == 9 + 50*((count - 1)//4)
        right = -1
        for w in row["readings"]:
            f = w["first"]
            x, y, z = w["center"]
            assert right < x - 8 and x + 8 < h["width"] and y == pos + 1 and z == 0
            right = x+8
            assert [8*j+4-x for j in range(f, f+4)] == [-12, -4, 4, 12]
            left, right_item = at[f-1][0], at[f+1][0]
            assert at[f-1:f+3] == [(i, d) for i in (left, right_item) for d in (1, -1)]
            assert 0 <= left < right_item <= n and (left, right_item) not in seen
            seen.add((left, right_item))
            assert w["label"] == ([right_item] if left == 0 else [left, right_item])
            assert w["direction"] == (1 if left == 0 else -1)
            path = list(rectangle(w["direction"]))
            assert path[0] == path[-1] and len(set(path)) == len(path)-1 == 32
            for px, py, pz in path:
                assert py == 0 and all(max(abs(px-c), abs(pz)) > 1 for c in (-12, -4, 4, 12))
        pos += 2
    assert seen == set(combinations(range(k), 2))
    assert count == h["levels"] and pos+9 == h["height"]
    assert len(word) == h["crossings"] == 2401*n + 970 + 4*n*(n+1)
    assert word[forward_count:2*forward_count] == [-a for a in reversed(word[:forward_count])]
    assert word[2*forward_count:] == old["crossings"]
    assert h["intervals"] == h["strands"]*(pos-9+3)
    assert h["height"] == 38514*n + 15636
    assert h["width"] == 16*n + 64
    return old["crossings"], word


def action_test(n):
    orig, expanded = check_layout(n)
    probes = list(source["probes"](n))
    sample = list(product((0, 1), repeat=n)) if n <= 5 else [
        (0,)*n, (1,)*n, tuple(i % 2 for i in range(n)), tuple(int(i == n-1) for i in range(n))]
    tries = 0
    for bs in sample:
        for p in (sym if n <= 2 else (sym[(7*tries + 61) % 120],)):
            top = encode(bs, p)
            assert decode(top) == (bs, p)
            lift, marks = forward(top)
            assert backward(lift) == top
            assert marks == {tuple(a["indices"]): frame["read"](top, a["word"]) for a in probes}
            assert tuple(bs) == vector(marks, n)
            t = frame["pairs"](*top)
            old = frame["trace"](t, orig)
            new = frame["trace"](t, expanded)
            # Physical origins, tour, raw product, preferred product, writhe.
            assert old and old == new
            assert old[3] == top[0] and mul(top[0], frame["power"](old[3], 15)) == ONE
            tries += 1
    empty = (ONE,)*(n+3)
    lift, marks = forward(empty)
    assert decode(backward(lift)) is None and set(marks.values()) == {ONE}
    assert frame["trace"](frame["pairs"](*empty), orig) == frame["trace"](
        frame["pairs"](*empty), expanded)
    print("bits", n, "marks", len(probes), "letters", len(expanded),
          "active actions", tries, "plus trivial")


def wrong_input():
    for bad in [(D, X, Y, X), (D, D, D, D)]:
        try:
            forward(bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    (top, out), _ = forward(encode([0, 1]))
    try:
        backward((top, ((ONE, ONE),) + out[1:]))
    except ValueError:
        return
    raise AssertionError("accepted a changed crossing")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    assert len(SEEDS) == len(sym) == 120 and mul(Z, Y) == mul(Y, Z)
    window_test()
    wrong_input()
    for size in (1, 2, 3, 4, 5, 12, 31):
        action_test(size)
    for size in (6, 7, 8, 9, 10, 11, 32, 63, 64, 127, 128):
        check_layout(size)
    print("additional even and odd layouts through 128 passed")
