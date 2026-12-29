"""Small exact checks for Joint and Cycle, with optional Lean replay."""
from collections import Counter
from itertools import combinations, product
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def endpoints(nodes, s, nxt, prev):
    assert prev(s) == s != nxt(s) and prev(nxt(s)) == s
    edges = {(u, nxt(u)) for u in nodes if prev(nxt(u)) == u}
    return ({u for u, _ in edges} ^ {v for _, v in edges}) - {s}


def passes(x, j):
    return x[j] == (x[j+1] if j+1 < len(x) else 1-x[0])


def step(n, j):
    return tuple(int(i > j) for i in range(n))


def repair(x, j):
    bits = list(x)
    bits[j] = x[j+1] if j+1 < len(x) else 1-x[0]
    return tuple(bits)


def graphs(n, r):
    digits = tuple(range(n))
    block = list(product(range(2), repeat=n))
    for x in block:
        assert not all(passes(x, j) for j in digits)
    for j in digits:
        assert [i for i in digits if not passes(step(n, j), i)] == [j]
    zeros = ((0,)*n,)*r
    source = (0, 0, zeros)
    loads = Counter()
    indices = list(product(digits, repeat=r))
    common = [set() for _ in range(r)]
    for z in indices:
        def g(x):
            return tuple(repair(u, j) for u, j in zip(x, z))

        a = g(zeros)

        def successor(v):
            c, _, x = v
            return 1, c, x if c else a

        def predecessor(v):
            c, t, x = v
            return c & t, 0, g(x) if t else zeros

        data = list(product(block, repeat=r))
        valid = {x for x in data if all(passes(u, j) for u, j in zip(x, z))}
        labels = endpoints(product(range(2), range(2), data),
                           source, successor, predecessor)
        assert labels == {(1, t, x) for t in range(2) for x in valid} - {(1, 0, a)}
        assert len(labels) == 2**(1+(n-1)*r) - 1
        assert successor(successor(source)) in labels
        loads.update(labels)
        for k in range(r):
            outcomes = {next(j for j in digits if not passes(x[k], j))
                        for _, _, x in labels}
            assert outcomes == set(digits) - {z[k]}
            if z == indices[0]:
                common[k] = outcomes
            else:
                common[k] &= outcomes
        # One hidden coordinate per block. Check agreement with public words.
        for omitted in indices:
            w = tuple(step(n, d) for d in omitted)
            y = g(w)
            assert (1, 1, y) in labels
            assert all(x == u or (z[k] == omitted[k] == j)
                       for k, (v, s) in enumerate(zip(y, w))
                       for j, (x, u) in enumerate(zip(v, s)))
            if all(d != j for d, j in zip(omitted, z)):
                assert (1, 1, w) in labels
    assert all(not c for c in common)
    assert max(loads.values()) == (n-1)**r
    print("length, blocks, instances, largest hit count:", n, r, len(indices), max(loads.values()))


def colours(n):
    # Restrict to the n one-failure representatives on one block.
    # Each input excludes just its own representative.
    for q in (n-1, n):
        conflicts = 0
        for f in product(range(q), repeat=n):
            images = [set(f[:i] + f[i+1:]) for i in range(n)]
            if not set.intersection(*images):
                conflicts += 1
                assert q == n and min(map(len, images)) == n-1
        assert (conflicts == 0) == (q < n)


def skirting(n, r):
    words = list(product(range(n), repeat=r))
    boxes = [{w for w in words if all(i != j for i, j in zip(w, d))}
             for d in words]
    return next(k for k in range(1, len(words)+1)
                if any(len(set.union(*b)) == len(words) for b in combinations(boxes, k)))


def printed():
    # Three bits per cycle. Store an extra gate on the first two bits.
    # Inspect every data, auxiliary and two-bit output value for both phases.
    zero = (0, 0, 0, 0)
    source = ((0, 0), 0, 0, zero, zero)
    words = list(product(range(2), repeat=4))
    for z, table in product(range(3), range(16)):
        def g(x):
            gate = (table >> (2*x[0]+x[1])) & 1
            return repair(x[:3], z) + (gate,)

        def left(x):
            return x[0], x[3]

        def right(x):
            return x[3], x[2]

        a = g(g(zero))
        assert g(a) == a

        def successor(v):
            _, c, _, x, _ = v
            return right(x) if c else left(a), 1, c, x if c else a, g(x)

        def predecessor(v):
            _, c, t, x, y = v
            return (left(x) if t else (0, 0), c & t, 0,
                    y if t else zero, g(zero) if t else zero)

        nodes = product(product(range(2), repeat=2), range(2), range(2), words, words)
        got = endpoints(nodes, source, successor, predecessor)
        fixed = [x for x in words if g(x) == x]
        want = {(right(x), 1, 1, x, x) for x in fixed}
        want.update((left(x), 1, 0, x, g(zero)) for x in fixed if x != a)
        assert got == want and len(got) == 7
    print("Printed controls: 48 maps, 4096 vertices each")


def slices(n, r, expected):
    # Is there a colouring of the one-failure representatives that has
    # no colour legal on an entire one-coordinate slice?
    words = list(product(range(n), repeat=r))
    f = {d: f"c{i}" for i, d in enumerate(words)}
    formulas = ["(set-logic QF_LIA)"]
    for name in f.values():
        formulas.append(f"(declare-const {name} Int)")
        formulas.append(f"(assert (and (<= 0 {name}) (< {name} {n})))")
    formulas.append("(assert (= c0 0))")  # rename the colours
    for a, j, v in product(range(n), range(r), range(n)):
        misses = []
        for z in words:
            if z[j] == v:
                avoid = [f"(distinct {f[d]} {a})" for d in words
                         if all(x != y for x, y in zip(d, z))]
                misses.append("(and " + " ".join(avoid) + ")")
        formulas.append("(assert (or " + " ".join(misses) + "))")
    formulas.append("(check-sat)")
    status = subprocess.run(["z3", "-in"], input="\n".join(formulas),
                            capture_output=True, text=True, timeout=60, check=True)
    print("No-slice test:", n, r, status.stdout.strip())
    assert status.stdout.strip() == expected


def slice_tests():
    for n, r, expected in [(2, 1, "unsat"), (2, 2, "sat"), (3, 2, "unsat"),
                           (3, 3, "unsat"), (3, 4, "sat")]:
        slices(n, r, expected)
    for n in range(3, 7):
        for d in product(range(n), repeat=n+1):
            a = next(t for t in range(n) if d.count(t) >= 2)
            # No index equal to a in all but one position can avoid d.
            hits = [j for j, t in enumerate(d) if t == a]
            assert hits[0] != hits[1]
    print("Repeated failure checked for 3 to 6 symbols")


def lean():
    here = Path(__file__).resolve().parent
    root = next(p for p in here.parents if (p / "GOAL.md").is_file())
    with TemporaryDirectory() as build:
        for name in ("Colour", "Observations", "Joint", "Cycle", "Printed"):
            folder = here.parent / "bit-selection" if name in ("Colour", "Observations") else here
            subprocess.run([Path.home()/".elan/bin/lean", "--root="+str(folder),
                            "--trust=0", "-DwarningAsError=true",
                            "-o", Path(build)/(name+".olean"), folder/(name+".lean")],
                           cwd=root/"lean", env=dict(os.environ, LEAN_PATH=build), check=True)


if __name__ == "__main__":
    for size in range(2, 7):
        colours(size)
        for count in range(1, min(3, 9//size) + 1):
            graphs(size, count)
    for size, costs in ((2, [1, 2, 4, 8]), (3, [1, 2, 3, 5]), (4, [1, 2, 3])):
        assert [skirting(size, k) for k in range(len(costs))] == costs
        print("Alphabet and initial cover costs:", size, costs)
    printed()
    if "--slices" in sys.argv:
        slice_tests()
    if "--lean" in sys.argv:
        lean()
