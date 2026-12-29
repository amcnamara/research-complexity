"""Symbolically replay the folding of 512 Beneš networks into one sweep.

Only combinatorial dimensions are tested. The smaller N is below the
large-parameter threshold. Signed labels encode a logical site or its
complement, with 1 for the constant one and -1 for zero.
"""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import subprocess
import sys

OLD = Path("programs/guaranteed-existence/sprints/proofs-and-total-search/"
           "runs/total-dec25/tickets/ge-unary-sparse-cost")
PIN = "ab31d097a0f201e4a3538f630ba4c8fdc12df86e"
source = OLD / "slice.py"
assert source.read_bytes() == subprocess.check_output(["git", "show", f"{PIN}:{source}"])
sys.path.insert(0, str(OLD))
from slice import ports, route


def abstract_order(width, consumed):
    """Physical index to abstract index after the indicated outward splits."""
    m = width.bit_length()-1
    assert 0 <= consumed < m
    low = [int(f"{i:0{consumed}b}"[::-1], 2) for i in range(1 << consumed)]
    return [((i << consumed) % width) | low[i >> (m-consumed)] for i in range(width)]


def cell(pair, output):
    return tuple(sorted(pair)), tuple(sorted(output))


def logical(k):
    w = 1 << k
    levels = [list(range(2, w+2))]
    serial = w+2
    switches = Counter()
    table = ports(w)
    for _ in range(512):
        inputs = levels[-1]
        for j, row in enumerate(table):
            outputs = list(range(serial, serial+w))
            serial += w
            for a, b, c, d in row:
                switches[cell((inputs[a], inputs[b]), (outputs[c], outputs[d]))] += 1
            view = abstract_order(w, min(j+1, 2*k-2-j))
            labels = [None]*w
            for i, x in enumerate(view):
                labels[x] = outputs[i]
            levels.append(labels)
            inputs = outputs
        assert levels[-1] == inputs
    return levels, switches


def layout(k):
    w = 1 << k
    size = 2048*w
    words, required = logical(k)
    rows = [[-1]*size for _ in range(k+12)]
    idx = 0
    lanes = []
    turns = defaultdict(list)
    for j in range(513):
        g = j ^ (j >> 1)
        base = g + (j % 2)*(size//2)
        lanes.append(base)
        if j:
            back = lanes[-2]
            xor = base ^ back
            assert xor.bit_count() == 1 and xor < 1024
            turns[xor.bit_length()-1].append((base, back))
        if j == 512:
            for level in range(10, 11+k):
                rows[level][base:base+w*1024:1024] = words[idx]
            break
        mirror = base ^ (size//2)
        lanes.append(mirror)
        for a in range(k+1):
            rows[10+a][base:base+w*1024:1024] = words[idx+a]
            dst = idx+k + max(0, k-1-a)
            rows[10+a][mirror:mirror+w*1024:1024] = [-v for v in words[dst]]
        idx += 2*k-1
    assert idx == len(words)-1 and len(set(lanes)) == 1025
    rows[-1] = rows[-2].copy()
    for front, back in zip(lanes[::2], lanes[1::2]):
        rows[-1][front:front+w*1024:1024] = [-1]*w
        rows[-1][back:back+w*1024:1024] = [1]*w
    for t in reversed(range(10)):
        rows[t] = rows[t+1].copy()
        for next_lane, prev_lane in turns[t]:
            rows[t][next_lane:next_lane+w*1024:1024] = [-1]*w
            rows[t][prev_lane:prev_lane+w*1024:1024] = [1]*w
    for face, data in ((rows[0], words[0]), (rows[-1], words[-1])):
        assert face.count(1) == 512*w and face.count(-1) == size-513*w
        assert sorted(x for x in face if x > 1) == sorted(data)
    return rows, required, words[0], words[-1]


def physical(k, m, start):
    rows, required, inputs, outputs = layout(k)
    h, size, width = k+11, len(rows[0]), 1 << m
    assert start+h <= m
    active = (size-1) << start
    outside = width-1-active  # Choose all other label bits equal to one.
    actual = ports(width)
    totals = Counter()
    for i in range(h):
        t = i+start
        before = abstract_order(width, t)
        after = abstract_order(width, min(m-1, t+1))
        found = 0
        for a, b, c, d in actual[t]:
            names = before[a], before[b], after[c], after[d]
            inside = [(x & ~active) == outside for x in names]
            if not any(inside):
                continue
            assert all(inside)
            u, v, x, y = [(z & active) >> start for z in names]
            left, right = cell((rows[i][u], rows[i][v]), (rows[i+1][x], rows[i+1][y]))
            found += 1
            if left == right:
                totals["straight"] += 1
            elif sum(left) == sum(right) == 0:
                totals["turn"] += 1
            else:
                descent = max(left+right) < 0
                if descent:
                    left, right = cell([-z for z in right], [-z for z in left])
                assert required[left, right] == 1
                del required[left, right]
                totals["down" if descent else "up"] += 1
        assert found == size//2
    assert not required and totals["turn"] == 1024*(1 << k)
    # Every mismatch at the first suffix row forces a discrepancy at a
    # specified logical output. Check both choices of that row's setting.
    before = abstract_order(width, min(m-1, start+h))
    active_exit = set(outputs)
    checked = 0
    for a, b, _, _ in actual[start+h]:
        def exit_port(i):
            u = before[i]
            return ((u & ~active) == outside and
                    rows[-1][(u & active) >> start] in active_exit)
        exit_flags = exit_port(a), exit_port(b)
        if not any(exit_flags):
            continue
        for swap, x, y, z, v in product((0, 1), repeat=5):
            intended = (v, z) if swap else (z, v)
            changed = [i for i in range(2) if (x, y)[i] != intended[i]]
            if x+y != z+v and all(exit_flags[i] for i in changed):
                assert changed and exit_flags[changed[0]]
                checked += 1
    assert checked
    print("logical width, m, offset, gates, exit tests", 1 << k, m, start, dict(totals), checked)
    return rows, inputs, outputs


def permute(source, destination):
    locations = defaultdict(list)
    for i, x in enumerate(source):
        locations[x].append(i)
    p = tuple(locations[x].pop() for x in destination)
    assert all(not v for v in locations.values())
    assert [source[i] for i in route(p)[-1]] == destination


def endpoints(k):
    # Match variable names and constants in the true outer permutations,
    # with one selected window in the upper half of all positions.
    rows, labels, out = physical(k, k+12, 0)
    N = 1 << (k-3)
    n, width = 4096*N, 32768*N
    prev = list(range(2, 2+2*N))
    new = [x+2*N for x in prev for _ in range(2)]
    cases = ["first", "main", "terminal"] if N > 1 else ["first", "terminal"]
    for kind in cases:
        left = ([1]*(2*n+1) if kind == "first" else
                [1]*n + prev + [1]*(n-N) + [-1]*(n-N))
        target = new + [1]*(2*n-2*N) if kind != "terminal" else [1]*(2*n)
        arg = {"first": [1]*(2*N+1), "main": [1]*N+prev, "terminal": prev}[kind]
        desired = new if kind != "terminal" else [1]*N

        def pad(word, length):
            assert len(word) <= length
            return word + [-1]*(length-len(word))

        lower = dict(zip(labels, pad(arg, 8*N)))
        upper = dict(zip(out, pad(desired, 8*N)))
        unreserved = left.count(1)-arg.count(1)-rows[0].count(1)
        bypass = pad([1]*unreserved, width-len(rows[0]))
        permute(pad(left, width), bypass + [lower.get(x, x) for x in rows[0]])
        permute(bypass + [upper.get(x, x) for x in rows[-1]], pad(target, width))
        print(kind, "bypass ones", unreserved)


if __name__ == "__main__":
    endpoints(3)
    physical(3, 15, 1)
    endpoints(4)
