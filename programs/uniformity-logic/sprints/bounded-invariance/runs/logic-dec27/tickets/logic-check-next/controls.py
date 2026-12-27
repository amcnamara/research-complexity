"""Fixed path controls for logic-check-next. Run with assertions enabled.

Supply the tables directly. Build S by inverting the code on the fixed path
0 -> 1 -> ... -> n-1. Only the sentence and its evaluator come from the
parent. The parent and its direct imports must match the review revisions.
"""

from itertools import combinations, permutations
from pathlib import Path
from subprocess import check_output
import sys

TICKETS = Path(__file__).resolve().parent.parent
DIRECT = TICKETS / "logic-symmetry-next"
GRID = TICKETS / "logic-symmetry-fo"


def verify(folder, revision, names):
    for name in names:
        data = check_output(["git", "show", revision + ":./" + name], cwd=folder)
        if (folder / name).read_bytes() != data:
            raise RuntimeError(f"Review input has changed: {folder.name}/{name}")


verify(DIRECT, "6aa4f69c10aae28283de9f2ed77721915c438a35", ["direct.py"])
verify(GRID, "f7b97b91586ae220bc5232f376214b3cb1caca4e", ["grid.py", "machine.py", "geometry.py"])
sys.path.insert(0, str(DIRECT))
from direct import compile_machine
from machine import Machine, Step


def table(t, data, width=None):
    """Prepend the seven flags. Column t is the origin."""
    w = 2*t + 1 if width is None else width
    return [[[x == 0, x == w-1, y == 0, y == t, x == t, x == t-y, x == t+y]
             + data(y, x) for x in range(w)] for y in range(t+1)]


def traversal(rows, k):
    """S ranks to E positions. No path or block routines from the parent."""
    order = []
    w = len(rows[0])
    for x in range(w):
        for y, row in enumerate(rows):
            base = (y*w + x)*k
            assert 3*len(row[x]) + 3 == k
            order.extend((base, base+1, base+k-1))
            for j, bit in enumerate(row[x]):
                a = base + k - 4 - 3*j
                order.extend((a, a+2, a+1) if bit else (a+2, a+1, a))
    assert sorted(order) == list(range(len(rows)*w*k))
    assert order[:2] == [0, 1]
    return order


def path(n):
    return {(i, i+1) for i in range(n-1)}


def witness(sentence, rows, k):
    order = traversal(rows, k)
    n = len(order)
    assert k == sentence.width
    edges = path(n)
    assert not sentence.violations(n, edges, order)
    assert "cover" in sentence.violations(n, edges, [1, 0] + order[2:])
    return order


def initial():
    rows = table(0, lambda y, x: [0, 1, 0])
    accept = compile_machine(Machine(1, 1, 0, (0,), ()))
    assert accept.violations(0, set(), [])
    order = witness(accept, rows, 33)
    edges = path(33)
    for states, rule in [((), "valid tag"), ((1,), "initial state")]:
        reject = compile_machine(Machine(1, 1, 0, states, ()))
        assert rule in reject.violations(33, edges, order)
    count = 0
    for j in range(3, 33, 3):
        for p in permutations(order[j:j+3]):
            if list(p) != order[j:j+3]:
                altered = order[:j] + list(p) + order[j+3:]
                assert accept.violations(33, edges, altered)
                count += 1
    assert count == 50
    print("Immediate halt, no tags, wrong start, 50 within-triple mutations")


def duplicate_indices():
    step = Step(0, (0,), (0,), (-1,), 1)
    test = compile_machine(Machine(1, 1, 0, (1,), (step, step)))
    # The only free field in these supplied rows is the low bit of the
    # transition index. Try all eight patterns across the three top cells.
    orders = []
    n, k = 216, 36
    for mask in range(8):
        rows = table(1, lambda y, x: [0, x == 1-y, 0 if y else (mask >> x) & 1, y])
        if mask in (0, 7):
            orders.append(witness(test, rows, k))
        else:
            assert test.violations(n, path(n), traversal(rows, k)) == {"one tag per row"}
    a, b = orders
    assert sum(i != j for i, j in zip(a, b)) == 9
    for i, j in combinations(range(6), 2):
        twisted = a.copy()
        twisted[i*k:(i+1)*k], twisted[j*k:(j+1)*k] = a[j*k:(j+1)*k], a[i*k:(i+1)*k]
        assert test.violations(n, path(n), twisted)
    rows[1][1][-2] = 1  # index 3 is unused
    assert "valid tag" in test.violations(n, path(n), traversal(rows, k))
    print("Two indexed traversals, six mixed tags, 15 block swaps, one unused code")


def joint():
    # Tape one goes to the left edge. Tape two stays on a write, reads
    # that symbol and overwrites it before moving right.
    first = Step(0, (0, 0), (1, 1), (-1, 0), 1)
    second = Step(1, (0, 1), (1, 0), (-1, 1), 2)
    test = compile_machine(Machine(2, 2, 0, (2, 3), (first, second)))

    def fields(y, x):
        return [2-y < x <= 2, x == 2-y, y == 1 and x == 2, x == 2 + (y == 2),
                y & 1, y >> 1]

    rows = table(2, fields)
    order = witness(test, rows, 42)
    n = 630
    assert len(order) == n
    edges = path(n)
    for y, x, j, rule in [(1, 2, 9, "read"), (2, 1, 7, "write"), (2, 2, 7, "copy"),
                          (2, 4, 8, "next head"), (2, 0, 5, "arrival")]:
        rows[y][x][j] ^= 1
        assert rule in test.violations(n, edges, traversal(rows, 42))
        rows[y][x][j] ^= 1
    # Another genuine stop, but for the wrong final state.
    for cell in rows[-1]:
        cell[-2] = 1
    assert test.violations(n, edges, traversal(rows, 42)) == {"state link"}
    padded = traversal(table(2, fields, width=6), 42)
    assert "arrival" in test.violations(len(padded), path(len(padded)), padded)
    # Keep all cell bits and degrees. Split off the whole middle row as a cycle.
    broken = edges - {(209, 210), (419, 420)} | {(209, 420), (419, 210)}
    assert test.violations(n, broken, order) == {"wrap"}
    print("Two tapes, five field mutations, wrong stop, extra column, detached cycle")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    initial()
    duplicate_indices()
    joint()
