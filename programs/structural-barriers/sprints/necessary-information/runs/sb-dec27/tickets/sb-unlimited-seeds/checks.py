"""Run python3 -B checks.py from the checkout root.

All assertions are finite tests. The toy programs may err arbitrarily.
They stress the implications for good diagonal addresses, without
assuming a whole toy program meets the ticket's error guarantee.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
from subprocess import check_output


def parent():
    sha = "9eab9d53cd3c8b62ac3d73db466125e209b26d73"
    path = Path(__file__).resolve().parents[1] / "sb-rare-errors" / "scan.py"
    pinned = f"{sha}:{path.relative_to(Path.cwd())}"
    source = check_output(["git", "show", pinned])
    module = {"__name__": "pinned_scan"}
    exec(compile(source, pinned, "exec"), module)
    return module


def run(n, nodes, start, x, i, table):
    data = x | (i << n) | (table << (2*n))
    path = []
    v = start
    while v >= 2:
        path.append(v)
        wire, low, high = nodes[v]
        v = high if (data >> wire) & 1 else low
    return tuple(path), v


def first_test(scan):
    # All ordered samples of length four on five bits, one-bit chunks.
    n, c = 5, 4
    failures = Counter()
    for order in permutations(range(n), c):
        nodes, start, s = scan["compile_scan"](n, order, 1)
        scan["audit"](n, nodes, start, s)
        for a, b in combinations(range(n), 2):
            i = (1 << a) | (1 << b)
            _, error = run(n, nodes, start, 0, i, (1 << (1 << n))-1)
            assert error == (a in order[1:] and b in order[1:])
            failures[a, b] += error
    assert set(failures.values()) == {36}
    assert sum(failures.values()) == 120 * comb(c-1, 2)
    print("First test, 120 orders, bad orders per fixed pair", sorted(failures.values()))


def adaptive():
    # Test x[0], optionally discard V[0], then merge. Other probes
    # depend on both table and address replies. Stored state is the gate.
    nodes = [0, 1]

    def put(w, low, high):
        nodes.append((w, low, high))
        return len(nodes)-1

    @cache
    def make(rest, flag):
        if not rest:
            return flag
        wire = rest[-1 if flag else 0]
        tail = tuple(w for w in rest if w != wire)
        return put(wire, make(tail, flag), make(tail, flag ^ 1))

    tail = make(tuple(w for w in range(1, 14) if w != 6), 0)
    return nodes, put(0, tail, put(6, tail, tail)), 1


def finished_pairs():
    # Collapse all diagonal histories by keeping equality, then return
    # its conjunction with V[0]. Other diagonal targets can be wrong.
    nodes = [0, 1]

    def put(w, low, high):
        nodes.append((w, low, high))
        return len(nodes)-1

    suffix = (0, 1)
    for wire in range(13, 6, -1):
        suffix = tuple(put(wire, w, w) for w in suffix)
    tail = tuple(put(6, suffix[0], suffix[b]) for b in range(2))
    for p in reversed(range(3)):
        tail = tuple(put(p, put(3+p, tail[b], tail[0]), put(3+p, tail[0], tail[b]))
                     for b in range(2))
    return nodes, tail[1], 0


def check_merges(scan, name, diagram):
    n, h = 3, 8
    nodes, start, s = diagram
    scan["audit"](n, nodes, start, s)
    past = {start: 0}
    for v in range(start, 1, -1):
        if v not in past:
            continue
        wire, low, high = nodes[v]
        for child in {low, high}:
            extended = past[v] | (1 << wire)
            if child in past:
                assert (past[child] ^ extended) & 63 == 0
            past[child] = past.get(child, 0) | extended
    ranks = {v: mask.bit_count() for v, mask in past.items()}
    paths = {}
    answers = {}
    good = mixed = closed = gaps = 0
    for V, x, i in product(range(1 << h), range(h), range(h)):
        path, answer = run(n, nodes, start, x, i, V)
        answers[V, x, i] = answer
        if x == i:
            paths[V, i] = path
        assert len(path) >= 2*n+h-s
        for a, b in zip(path, path[1:]):
            assert ranks[a] < ranks[b]
            gaps += ranks[b] > ranks[a]+1

    for V in range(1 << h):
        visiting = defaultdict(set)
        for i in range(h):
            for v in paths[V, i]:
                visiting[v].add(i)
        for i in range(h):
            flip = V ^ (1 << i)
            if not all(answers[T, i, i] == (T >> i & 1) for T in (V, flip)):
                continue
            good += 1
            for v in paths[V, i]:
                mask = past[v]
                assert not (mask >> (2*n+i) & 1)
                if nodes[v][0] == 2*n+i:
                    break
                left, right = mask & 7, (mask >> n) & 7
                touched = left | right
                neighbors = {(j ^ i) & touched for j in visiting[v]}
                for diff in neighbors:
                    if diff.bit_count() not in (1, 2):
                        continue
                    assert i ^ diff in visiting[v]  # fill untouched bits from i
                    x, y = i ^ (diff & left), i ^ (diff & right)
                    assert (x, y) != (i, i)
                    for T in (V, flip):
                        assert answers[T, x, y] == answers[T, i, i]
                    assert any(answers[T, x, y] != (int(x == y) & (T >> y))
                               for T in (V, flip))
                    mixed += 1
                    closed += x == y
            else:
                raise AssertionError("missing pivot")
    print(name, "good diagonals", good, "splices", mixed,
          "fully closed differences", closed, "rank jumps", gaps)
    return mixed, closed, gaps


def share(edges, m):
    # Rows are sets of destinations. Witness a covered edge by ANY
    # selected source incident to its destination.
    X = range(len(edges))
    Y = set.union(*edges)
    high = {y for y in Y if sum(y in row for row in edges) >= m*m}
    low = Y - high
    take = set()
    for u in X:
        if len(edges[u] & high) >= m:
            take.add(u)
            high -= edges[u]
        if len(edges[u] & low) >= m**3:
            take.add(u)
    assert m*(len(take)+len(high)) <= len(edges)+2*len(Y)
    covered = high.union(*(edges[u] for u in take))
    assert all(len(row - covered) < m**3 for row in edges)
    return take, high


def test_cover():
    configs = [{i for i in range(4) if (bits >> i) & 1} for bits in range(16)]
    for graph in product(configs, repeat=4):
        share(graph, 2)
    # Force both a replacement by a different ancestor and an expensive
    # source with at least eight low-degree destinations.
    take, high = share([{0, 1}]*4 + [set(range(2, 10))], 2)
    assert take == {0, 4} and not high
    take, high = share([{0}]*4, 2)
    assert not take and high == {0}
    print("Cover, 65536 labelled graphs and two boundary cases")


def test_delays():
    # Arbitrary sparse addresses through both adjacent intervals, with
    # a sentinel just beyond. Missing times can only shrink a counted set.
    d = 6
    count = 0
    for mask in range(1 << (2*d)):
        addresses = [p for p in range(2*d) if mask >> p & 1] + [2*d]
        rows = []
        for u in range(d):
            v = u+d
            q = sum(u <= y < v for y in addresses)
            lag = tuple(1+min(y-z for y in addresses if y >= z) for z in (u, v))
            rows.append((q, lag))
        for Q in range(d+1):
            for C in (1, 2, 3, d):
                for side in (0, 1):
                    short = sum(q <= Q and lag[side]*C < d for q, lag in rows)
                    assert short*C <= (Q+1)*d
                    count += 1
    print("Delay inequalities", count)


def test_bins():
    # An adaptive bin can double the event rate. In every fixed bin,
    # conditional on the preceding symbols, exactly one value hits.
    k = 5
    words = list(product(range(4), repeat=k))
    record = Counter()
    for word in words:
        best = 0
        for b in range(1 << k):
            hits = sum(1 << j for j, c in enumerate(word)
                       if (c - (word[j-1] if j else 0)) % 4 == (b >> j & 1))
            record[b, hits] += 1
            best = max(best, hits.bit_count())
        record["chosen"] += best
    for b, subset in product(range(1 << k), repeat=2):
        joint = sum(record[b, mask] for mask in range(1 << k) if mask & subset == subset)
        assert joint * 4**subset.bit_count() == len(words)
    assert 2*record["chosen"] == len(words)*k
    print("Adaptive bin, mean hits 5/2 vs fixed 5/4, 1024 intersections")


def costs():
    # Use exact integer ratios, avoiding a table of 2^n cells.
    for t in range(32, 257):
        n, k = 1 << (4*t), t//2
        assert t <= 3*k
        # (4h/n+4B+24n)/h <= 28/n + 4/2^t.
        assert (28 + 4*(n >> t)) * 2**k <= n
        assert 64*3*2**k <= 2**t
        assert 32*(2**k+1)*2**k <= 2**(18*((k+3)//4))
    # Check the geometric upper bound for the number of eligible endpoints.
    J = 128
    used = sum(3*(52+8*j)*2**(J-j) for j in range(J))
    assert used + 360 + 48*J == 360*2**J
    assert 6*(7*369 + 2) == 15510
    print("Costs, parameters 32 through 256 and 128 group prices")


if __name__ == "__main__":
    scan = parent()
    first_test(scan)
    parity = scan["compile_scan"](3, (0, 1, 2), 1)
    assert check_merges(scan, "parent", parity)[0] > 0
    assert check_merges(scan, "adaptive", adaptive())[2] > 0
    assert check_merges(scan, "finished", finished_pairs())[1] > 0
    test_cover()
    test_delays()
    test_bins()
    costs()
