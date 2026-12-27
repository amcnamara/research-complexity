"""Small exhaustive tests of the splicing template and expanded compiler.
Use prescribed displacements as finite control, printing the departure symbol.
The test isolates tape and time accounting from the CNF host.
"""
from itertools import product
from math import isqrt


def length(m):
    return (m + 1).bit_length()


def check_scale():
    for m in (*range(3000), *(2**i for i in range(1, 128))):
        ell = length(m)
        g = 1 + isqrt(isqrt((m+2)*ell - 1))
        assert (g-1)**4 < (m+2)*ell <= g**4
        for b in (1, 3, 19):
            visits = 1 + b*ell*((m+1)//g**3)
            assert visits <= 1+b*g
            assert 2*(1+g+2*visits)-1 <= (4*b+2)*g+5
    for j in range(10):
        d = 2**j
        t = 2**d
        n = (t*d)**3
        m = t*n
        assert length(m) == 4*d + 3*j + 1
        assert 2*d+3 <= length(m)
        assert 4*(t*d)**4 < (m+2)*length(m) < 9*(t*d)**4


def template(words):
    # For each assignment of the selector bits, try both values of Z.
    # Physical order is reversed within the second half.
    for first, reverse in words:
        for i in range(len(first)):
            for z in range(2):
                if first[i] == z and reverse[-1-i] != z:
                    return False
    return True


def check_pairs():
    count = 0
    for u, v, x, y in product(product(range(2), repeat=2), repeat=4):
        assert template([(u, v[::-1]), (x, y[::-1])]) == (u == v and x == y)
        count += 1
    return count


def replay(tape, path, block, slice_size, cap, logs, slots):
    """Check incident events then consume present records in simulated order."""
    steps = len(path)-1
    if max(map(len, logs)) > cap:
        return None
    for c, edges in enumerate(logs):
        prev = 0
        for t, to in edges:
            if not prev < t <= steps or to not in (c, c+1):
                return None
            prev = t
    for p in range(len(tape)):
        events = [(t, p == to) for c in (p-1, p) if 0 <= c < len(logs)
                  for t, to in logs[c]]
        if not p:
            events.append((0, True))
        if p == path[-1]:
            events.append((steps+1, False))
        events.sort()
        if len(events) % 2:
            return None
        for (a, into), (b, out) in zip(events[::2], events[1::2]):
            if not into or out or a >= b:
                return None
            if any(path[t] != p for t in range(a, min(b, steps+1))):
                return None
            if b <= steps and path[b] == p:
                return None
        if any(a[0] == b[0] for a, b in zip(events, events[1:])):
            return None
    for off in range(0, block, slice_size):
        for j, stream in enumerate(slots):
            lo = j*block + off
            bits = tape[lo:min(lo+slice_size, (j+1)*block)]
            for record in stream:
                if record is None:
                    continue
                p, v = record
                if p//block != j or p >= len(tape):
                    return None
                if 0 <= p-lo < len(bits) and bits[p-lo] != v:
                    return None
    t = 0
    output = []
    for _ in range(1+cap*(len(slots)-1)):
        if t == steps:
            break
        j = path[t]//block
        while t < steps and path[t]//block == j:
            entry = slots[j][t]
            if entry is None or entry[0] != path[t]:
                return None
            output.append(entry[1])
            t += 1
    return tuple(output) if t == steps else None


def test_paths():
    tests = late = corrupt = reordered = 0
    for m in range(4):
        for moves in product((-1, 0, 1), repeat=5):
            path = [0]
            logs = [[] for _ in range(m+1)]
            for t, delta in enumerate(moves, 1):
                p = path[-1]+delta
                if not 0 <= p < m+2:
                    break
                if delta:
                    logs[min(path[-1], p)].append((t, p))
                path.append(p)
            else:
                for x in product((0, 1), repeat=m):
                    tape = (2, *x, 3)
                    out = tuple(tape[p] for p in path[:-1])
                    cap = max(map(len, logs))
                    for block in (1, 2, 3, 4):
                        slots = [[None]*len(moves) for _ in range((m+1)//block+1)]
                        for t, p in enumerate(path[:-1]):
                            slots[p//block][t] = (p, tape[p])
                        args = tape, path, block, 2
                        assert replay(*args, cap, logs, slots) == out
                        tests += 1
                        reordered += out != tuple(v[1] for row in slots for v in row if v)
                        if cap and max(sum(t < len(moves) for t, _ in li) for li in logs) < cap:
                            assert replay(*args, cap-1, logs, slots) is None
                            late += 1
                        for t, p in enumerate(path[:-1]):
                            row = slots[p//block]
                            old = row[t]
                            for bad in (None, (p, tape[p]^1), (p+1, tape[p])):
                                row[t] = bad
                                assert replay(*args, cap, logs, slots) is None
                                corrupt += 1
                            row[t] = old
                        for j, li in enumerate(logs):
                            for i in range(len(li)):
                                bad = logs.copy()
                                bad[j] = li[:i]+li[i+1:]
                                assert replay(*args, cap, bad, slots) is None
                                corrupt += 1
    assert late and reordered
    print(tests, "replays,", late, "terminal overruns,", corrupt, "damaged certificates,",
          reordered, "order changes from simple sorting")


if __name__ == "__main__":
    check_scale()
    print(check_pairs(), "template instances")
    test_paths()
