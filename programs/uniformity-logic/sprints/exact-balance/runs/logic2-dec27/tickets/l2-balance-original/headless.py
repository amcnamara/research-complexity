"""Finite controls for the original product rule. Run python3 -B headless.py."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
from random import Random
import sys

here = Path(__file__).resolve()
clock = here.parents[1] / "l2-clock"
old = (here.parents[5] / "bounded-invariance" / "runs" / "logic-dec27" /
       "tickets" / "logic-clock-squares")
for path, digest in [
    (clock / "controls.py", "aeb535fd418d9474e88a4add61566c684915578e7a85ec9ebd9c67746d272d8c"),
    (old / "replay.py", "41a1921e6d76802a5478d8f53781a438df3962a733fdaba9a7423a1792ed392a"),
    (old / "pointed.py", "6b46a8c73b647fab7add5e50482c51a9070661d7c2565e3a117b1e2a8e171565"),
]:
    assert sha256(path.read_bytes()).hexdigest() == digest
sys.path[:0] = [str(clock), str(old)]
from controls import fields, pack, check_trace
from replay import positions, rule, make, size, voters
from integration import Letter
from squares import digits

# Two-tape control. Every instruction expects a nonblank on both tapes.
# These choices include left/stay/right, and would fail with heads on blanks.
table = {
    "begin": (0, 1, ((1, 2, -1), (2, 1, 1))),
    "loop": (1, 1, ((2, 1, 0), (1, 2, -1))),
    "end": (1, 2, ((1, 2, 1), (2, 1, 0))),
    "stop": (2, None, None),
}
check = rule(table)


def square(w):
    tags = ["begin"] + ["loop"] * (w - 3) + ["end", "stop"]
    grid = digits(w, w)
    return [Letter(i == 0, j == 0, (i > j) - (i < j), grid[j][i],
                   (tags[j], 0, 0, 0, 0)) for j in range(w) for i in range(w)]


def defects(xs, w):
    h, v = positions(w)
    failed = set()
    for i, letter in enumerate(xs):
        try:
            check(letter, xs[h.index(i)], xs[h[i]], xs[v.index(i)], xs[v[i]])
        except ValueError:
            failed.add(i)
    return failed


def probe():
    word = pack(fields(1, 1, 3, 0), "", 0)
    assert len(word) == 20 and check_trace(word, [])
    print("inner immediate acceptance, length and index", len(word), int("1" + word, 2))
    for w in range(3, 33):
        xs = square(w)
        assert defects(xs, w) == {0}
        # Restore the heads at the corner only. The corner still fails
        # (reads and a left exit), and the right neighbour now sees an arrival
        # from tape two that is absent in the next row.
        xs[0] = replace(xs[0], data=("begin", 0, 0, 1, 1))
        assert defects(xs, w) == {0, 1}
        xs = square(w)
        # An instruction in place of the stop fails the last row and the
        # end instruction's target comparison on the penultimate row.
        for i in range(w*w-w, w*w):
            xs[i] = replace(xs[i], data=("loop", 0, 0, 0, 0))
        assert defects(xs, w) == {0} | set(range(w*w-2*w, w*w))
    print("local checks and two mutations on 30 sides")


def replay(widths, j, seed, alphabet):
    letters, h, v = [], [], []
    for w in widths:
        a, b = positions(w)
        h.extend(len(letters) + x for x in a)
        v.extend(len(letters) + x for x in b)
        letters.extend(square(w))
    k = len(alphabet) + 10
    c = size(k)
    g, blocks = make([alphabet.index(x) for x in letters], h, v, k, seed)
    expected, drop = set(), set()
    for x, (_, tail, _) in zip(letters, blocks):
        if x.x and x.y:
            drop.add(tail[-1])
        else:
            expected.update(tail)
    if j == 1:
        expected.add(len(g))
    g.extend(set() for _ in range(j))
    order = [i for i in range(len(g)) if i not in drop]
    Random(seed + 1).shuffle(order)
    code = {v: i for i, v in enumerate(order)}
    graph = [{code[u] for u in g[i] - drop} for i in order]
    assert all(i not in ns and len(ns) <= 3 and all(i in graph[t] for t in ns)
               for i, ns in enumerate(graph))
    observed = voters(graph, alphabet, check, 1)
    assert observed == {code[i] for i in expected}
    area = sum(w*w for w in widths)
    assert len(graph) == 2*c*area - len(widths) + j
    assert len(observed) == c*(area - len(widths)) + int(j == 1)
    print("widths, isolates, c, vertices, votes, signed difference",
          widths, j, c, len(graph), len(observed), len(graph) - 2*len(observed),
          flush=True)


if __name__ == "__main__":
    probe()
    abc = list(dict.fromkeys(x for w in (3, 4) for x in square(w)))
    replay((3,), 1, 317, abc)
    replay((4,), 3, 249, abc)
    replay((3, 4), 2, 935, abc)
    replay((3,) * 8, 12, 763, abc)
