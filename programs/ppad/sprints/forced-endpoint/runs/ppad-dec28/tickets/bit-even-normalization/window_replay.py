"""Symbolic check of the two-link fold. Only the geometry is tested at N=2."""
from array import array
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import subprocess
import sys

OLD = Path(__file__).resolve().parents[1] / "bit-even-violations" / "fold.py"
PIN = "68459ded0026aeff2f53e06d6feadd1285b29908"
assert OLD.read_bytes() == subprocess.check_output(
    ["git", "show", f"{PIN}:{OLD.relative_to(Path.cwd())}"])
sys.path.insert(0, str(OLD.parent))
# Signed labels use 1 for one and -1 for zero. Negation implements complementation.
from fold import abstract_order, cell, logical, ports, route

N = 2
W, P, tags = 8*N, 32*N, 4096
l, d = W.bit_length()-1, P.bit_length()-1
h, B = d+13, tags*P*2
A = 2048*P
u = list(range(2, 2+2*N))
v = list(range(2+2*N, 2+4*N))


def pad(word, width=P):
    assert len(word) <= width
    return list(word)+[-1]*(width-len(word))


def logical_chain():
    # Build exact wire labels for both logical links using the fixed ports.
    # Check multiplicity two for the second link without new wire identifiers.
    levels, required = logical(l)
    first_in = pad([1]*(2*N+1), W)
    second_in = pad([1]*N+u, W)
    first_target, second_target = [pad([y for x in word for y in (x, x)], W)
                                   for word in (u, v)]
    verify = Counter()
    names = 4*N+2
    copies = []
    bad_turns = Counter()
    for inputs, target, multiplicity in ((first_in, first_target, 1),
                                          (second_in, second_target, 2)):
        offset = names

        def label(a):
            return inputs[a-2] if a <= W+1 else a+offset

        for (left, right), count in required.items():
            verify[cell(map(label, left), map(label, right))] += multiplicity*count
        extra = [1]*(2*N) if multiplicity == 1 else []
        words = [pad([label(x) for x in row]*multiplicity+extra) for row in levels]
        for i in range(512):
            # Extra central directions of the wider network go straight.
            j = i*(2*l-1)
            walk = [words[j]]
            for step in range(2*d-1):
                if step < l or step >= 2*d-l:
                    j += 1
                walk.append(words[j])
            assert j == (i+1)*(2*l-1)
            copies.append(walk)
        actual = words[-1][:W]
        for x, y in zip(actual, target):
            bad_turns[cell((-1, 1), (-x, y))] += multiplicity
        names += max(levels[-1])

    exit_word = [-1]*P
    for i, bit in enumerate(v):
        for pos in (2*i, 2*i+1, P//2+2*i, P//2+2*i+1):
            exit_word[pos] = bit
    copies.insert(512, permutation(pad(first_target+[1]*(2*N)), pad(second_in*2)))
    copies.append(permutation(pad(second_target*2), exit_word))
    assert len(copies) == 1026
    copies.extend([[exit_word]*(2*d)]*(2048-len(copies)))
    return copies, verify, bad_turns, exit_word


def permutation(start, end):
    at = defaultdict(list)
    for j, x in enumerate(start):
        at[x].append(j)
    wiring = tuple(at[x].pop() for x in end)
    levels = [start]
    for j, step in enumerate(route(wiring)):
        labels = abstract_order(P, min(j+1, 2*d-2-j))
        after = [None]*P
        for p, label in enumerate(labels):
            after[label] = start[step[p]]
        levels.append(after)
    assert levels[-1] == end
    return levels


def rows_in_window(copies, exit_word):
    rows = [array("i", [-1])*B for _ in range(h+1)]
    lanes, joins = [], defaultdict(list)
    sites = defaultdict(set)
    for j in range(2049):
        top = (j ^ (j >> 1)) + (j % 2)*(B//2)
        up = slice(top, top+P*tags, tags)
        if j:
            change = top ^ lanes[-1].start
            assert change.bit_count() == 1 and change < tags
            joins[change.bit_length()-1].append((lanes[-1], up))
        lanes.append(up)
        if j == 2048:
            for level in range(12, 12+d+1):
                rows[level][up] = array("i", exit_word)
            break
        down = slice(top ^ (B//2), (top ^ (B//2))+P*tags, tags)
        lanes.append(down)
        words = copies[j]
        for i in range(d+1):
            rows[12+i][up] = array("i", words[i])
            reverse = words[d+max(0, d-1-i)]
            rows[12+i][down] = array("i", [-x for x in reverse])
    assert len(set(s.start for s in lanes)) == 4097
    rows[-1] = rows[-2][:]
    for up, down in zip(lanes[::2], lanes[1::2]):
        sites[h-1].update(range(min(up.start, down.start), min(up.start, down.start)+P*tags, tags))
        rows[-1][up] = array("i", [-1])*P
        rows[-1][down] = array("i", [1])*P
    for j in reversed(range(12)):
        rows[j] = rows[j+1][:]
        for down, up in joins[j]:
            first = min(up.start, down.start)
            sites[j].update(range(first, first+P*tags, tags))
            rows[j][down] = array("i", [1])*P
            rows[j][up] = array("i", [-1])*P
    return rows, lanes[-1], sites


def inspect(rows, verify, bad_turns, sites):
    # Walk every physical switch in abstract labels. Match the actual signed
    # ports to logical switches or the expected comparison pairs, then consume.
    assert rows[0].count(1) == A+4*N+1 and rows[-1].count(1) == A
    assert all(abs(z) == 1 for z in rows[0])
    assert sum(verify.values()) == 3*512*(2*l-1)*W//2
    assert sum(bad_turns.values()) == 3*W
    totals = Counter()
    for j, (x, y) in enumerate(zip(rows, rows[1:])):
        step = 1 << j
        for base in range(0, B, 2*step):
            for a in range(base, base+step):
                b = a+step
                if a in sites[j] and x[a]+x[b] == 0 and y[a]+y[b] == 0:
                    totals["balanced turn"] += 1
                elif (x[a] == y[a] and x[b] == y[b]) or (x[a] == y[b] and x[b] == y[a]):
                    assert a not in sites[j]
                    totals["straight or crossed"] += 1
                else:
                    left, right = (x[a], x[b]), (y[a], y[b])
                    key = cell(left, right)
                    if j < 12:
                        assert a in sites[j] and bad_turns[key] > 0
                        bad_turns[key] -= 1
                        totals["comparison turn"] += 1
                    else:
                        if verify[key]:
                            totals["up"] += 1
                        else:
                            key = cell((-y[a], -y[b]), (-x[a], -x[b]))
                            totals["down"] += 1
                        assert verify[key] > 0
                        verify[key] -= 1
    assert not any(verify.values()) and not any(bad_turns.values())
    assert sum(totals.values()) == h*B//2
    assert totals["balanced turn"]+totals["comparison turn"] == 4096*P
    for x, y in product((0, 1), repeat=2):
        assert 1-((1-x)+y) == x-y
    print("active switches", h*B//2, dict(totals))


def inactive(rows, exit_lane, exit_word):
    after = rows[-1][:]
    before = after[:]
    for i in range(P//2):
        x, y = exit_lane.start+tags*i, exit_lane.start+tags*(i+P//2)
        if after[x] > 1:
            assert after[x] == after[y]
            after[y] *= -1
            before[x], before[y] = 1, -1
        assert ((before[x], before[y]) == (after[x], after[y]) or
                before[x]+before[y] == after[x]+after[y] == 0)
    assert all(abs(x) == 1 for x in before) and before.count(1) == A+4*N
    assert all((abs(x) == abs(y)) for x, y in zip(rows[-1], after))
    assert list(rows[-2][exit_lane]) == list(rows[-1][exit_lane]) == exit_word
    assert Counter(x for x in after if abs(x) > 1) == Counter(
        {y: 2 for bit in v for y in (bit, -bit)})
    assert after.count(1) == rows[-1].count(1)
    assert after.count(-1) == rows[-1].count(-1)
    # All other dummy switches are straight. The same fixed allocation of
    # the 8N variable occurrences into 4N target pairs works on either word.
    assert all((a == b) for a, b in zip(after[exit_lane][::2], after[exit_lane][1::2]))
    for n in (B, 3*B, 3*B+17):
        M = 1 << (8*n-1).bit_length()
        b = n//B
        bypass = 2*n-b*(A+4*N)
        assert 0 <= bypass <= M-b*B and bypass % 2 == 0
        assert rows[0].count(1)+(b-1)*before.count(1)+bypass == 2*n+1
        fixed = (b*A+bypass)//2
        assert fixed+4*N*b == n+2*N*b <= 2*n
        assert b*rows[-1].count(-1)+(M-b*B-bypass) == M-8*N*b-2*fixed
    print("inactive ones, variable columns, target pairs", before.count(1), 8*N, 4*N)


if __name__ == "__main__":
    # Compare the abstract labels used above with the actual port table.
    for width in (W, P):
        l0 = width.bit_length()-1
        for j, row in enumerate(ports(width)):
            before = abstract_order(width, min(j, 2*l0-1-j))
            after = abstract_order(width, min(j+1, 2*l0-2-j))
            for a, b, x, y in row:
                assert before[a] ^ before[b] == 1 << min(j, 2*l0-2-j)
                assert {before[a], before[b]} == {after[x], after[y]}
    copies, verify, turns, word = logical_chain()
    rows, final_lane, sites = rows_in_window(copies, word)
    inspect(rows, verify, turns, sites)
    inactive(rows, final_lane, word)
