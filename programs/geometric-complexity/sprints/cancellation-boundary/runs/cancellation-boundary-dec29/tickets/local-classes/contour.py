"""Triangular input and stress test for the published contour schedule.

Run with Python 3.12+ and assertions. The check ends at paths and permutations,
before expanding the PL blocks or doing the hyperbolic replacement.
"""

from collections import Counter
from itertools import combinations, pairwise
from pathlib import Path
from subprocess import check_output
import sys


PRIOR = (Path(__file__).resolve().parents[5] /
         "marked-covers/runs/marked-covers-dec29/tickets/unique-loops")
PIN = "0b11c8d638ede05f612345783e455e955aa9975e"
for file in ("layout.py", "stress.py", "verify.py"):
    if (PRIOR / file).read_bytes() != check_output(
            ["git", "show", f"{PIN}:./{file}"], cwd=PRIOR):
        raise RuntimeError(f"Expected {file} at {PIN}")
sys.path.insert(0, str(PRIOR))
import layout
import stress
import verify


def host(n):
    """Grid, stems and distinct marked leaves in s0,a1,s1,... order by row."""
    assert n >= 4
    hubs = n*n
    mark = {}
    home = {}
    pairs = []
    extra = []
    tree = []
    for v in range(hubs):
        if v:
            tree.append((v-1 if v % n else v-n, v))
    for col in range(1, n):
        for top in range(col, hubs-n, n):
            extra.append((top, top+n, [top, top-1, top+n-1, top+n]))

    def leaf(name, cell):
        assert name not in mark
        v = hubs + len(mark)
        mark[name] = v
        home[v] = cell
        tree.append((cell, v))
        return v

    for i in range(n):
        for t, j in enumerate((j for j in range(n) if j != i), start=1):
            h = min(i, j)*n + max(i, j)
            if t == 1:
                pre = leaf(("s", i, 0), h)
            a = leaf(("a", i, j), h)
            post = leaf(("s", i, t), h)
            pairs.extend(combinations((pre, a, post), 2))
            if t > 1:
                pairs.append((previous, a))
            if j < i:
                pairs.append((mark["a", j, i], a))
            pre, previous = post, a

    for v, w in pairs:
        start, end = home[v], home[w]
        cells = [start]
        if start != end:
            if end-start == n+1:
                # The preceding cell is (i-1,i). Route through (i,i).
                assert start % n == start//n + 1
                cells.append(start+n)
            else:
                assert end-start in (1, n)
            cells.append(end)
        extra.append((v, w, [v, *cells, w]))
    return dict(s=hubs+len(mark), tree=tree, extra=extra,
                marked=list(home), pairs=pairs), mark


def check_traffic(n, data):
    k = n*(2*n-1)
    e = n*(9*n-11)//2
    assert len(data["marked"]) == k and data["s"] == k+n*n
    assert len(data["pairs"]) == e and e+k == 13*n*(n-1)//2
    tree, circles, _, pairs, degree = layout.prepare(data, 9, 4)
    assert degree == 9 and len(tree) == data["s"]
    loads = Counter()
    pivots = []
    for walk in circles:
        assert walk[0] == walk[-1] and len(set(walk)) == len(walk)-1
        edges = [layout.edge(a, b) for a, b in pairwise(walk)]
        loads.update(edges)
        pivots.append(edges)
    assert len(pivots) == (n-1)**2 + e
    assert max(loads.values()) == 5
    assert all(loads[p] == 1 for p in pairs)
    assert max(loads[layout.edge(*p)] for p in data["tree"] if max(p) >= n*n) == 5
    assert max(z for (v, w), z in loads.items() if w < n*n) == 5
    # Descending elimination: at its turn the pivot sphere has one puncture.
    for edges in reversed(pivots):
        assert loads[edges[0]] == 1
        loads.subtract(edges)
    assert not any(loads.values())
    lengths = Counter(len(path)-1 for v, w, path in data["extra"] if v >= n*n)
    assert lengths == {2: e-3*n*(n-2), 3: 3*(n-1)*(n-2), 4: 3*(n-2)}
    # Expanding vertical dependencies into the comb instead would be cubic.
    assert sum((n-1)*(2*j+1) for j in range(1, n)) == (n-1)*(n*n-1)
    return lengths


def physical(plan, words, bits):
    """The seed, windows, oriented path traversal and slit words use one frame."""
    seam = verify.M, verify.X, verify.Y
    z = {v: verify.Z if b else verify.Y for v, b in bits.items()}
    raw, preferred, readings = verify.walk(plan, seam, z)
    assert preferred == verify.M and (raw == verify.one) == (len(bits) % 2 == 1)
    verify.read_marks(words, readings, bits)
    # Form all traces in the label order of the printed dictionary.
    marks = {}
    for (v, w), word in words.items():
        if w is not None and w < v:
            continue
        value = verify.replay["read"](readings[v], word)
        if w is not None:
            value = verify.mul(value, verify.replay["read"](readings[w], words[w, v]))
        marks[v, w] = (5-verify.fixed(value))//4
    return marks


def adverse(data, n):
    new = data["extra"].copy()
    i = next(i for i, (v, _, path) in enumerate(new) if v >= n*n and len(path) == 5)
    v, w, path = new[i]
    new[i] = (v, w, path[:2]+path[-2:])  # Jump over the diagonal.
    try:
        layout.prepare(data | dict(extra=new), 9, 4)
    except ValueError as err:
        assert "unavailable" in str(err)
    else:
        raise AssertionError("Accepted a missing grid edge")

    # A spare window at the unobserved diagonal hub changes the fiber.
    spare = data | dict(marked=[0] + data["marked"])
    plan = layout.layout(spare, 9, 4)
    words = stress.check_grid(spare, plan)
    output = []
    for choice in range(2):
        bits = {v: 0 for v in data["marked"]} | {0: choice}
        reading = physical(plan, words, bits)
        assert reading.pop((0, None)) == choice
        output.append(reading)
    assert output[0] == output[1]


def run():
    if not __debug__:
        raise SystemExit("Assertions required")
    verify.block_test()
    for n in (4, 5, 6, 12, 22, 80):
        data, mark = host(n)
        lengths = check_traffic(n, data)
        if n == 80:
            print("routing only", n, sorted(lengths.items()))
            continue
        plan = layout.layout(data, 9, 4)
        words = stress.check_grid(data, plan)
        assert stress.traffic(plan) == (5, 5)
        order = [w["vertex"] for w in plan["windows"]]
        assert sorted(order) == list(mark.values()) != order
        assert min(order) >= n*n
        assert plan["slope"] == [1, 15] and plan["transfer"] == 60
        for pattern in (lambda v: 0, lambda v: 1, lambda v: (v ^ (v >> 3)) & 1):
            bits = {v: pattern(v) for v in order}
            assert len(physical(plan, words, bits)) == 13*n*(n-1)//2
        if n == 4:
            adverse(data, n)
        print(n, len(mark), len(data["pairs"]), plan["period"], plan["intervals"],
              sorted(lengths.items()))


if __name__ == "__main__":
    run()
