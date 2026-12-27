"""Enumerate short traces, interval partitions, and the induced value wires."""
from itertools import product, groupby


def traces(n, end):
    for delta in product(range(-1, 2), repeat=n):
        pos = [0]
        for step in delta:
            pos.append(pos[-1]+step)
            if not 0 <= pos[-1] <= end:
                break
        else:
            yield pos


def streams(pos, end):
    phase = []
    j = 0
    for a, b in zip(pos, pos[1:]):
        if a != b and ((b < a) != bool(j % 2)):
            if a != (0 if j % 2 else end):
                return False
            j += 1
        phase.append(j)
    records = [[] for _ in range(j+1)]
    # Each step prints the tuple (step number, departure cell).
    for cell in range(end+1):
        ids = [t for t, p in enumerate(pos[:-1]) if p == cell]
        for k, block in groupby(ids, phase.__getitem__):
            seq = list(block)
            assert seq == list(range(seq[0], seq[-1]+1))
            records[k].extend((t, cell) for t in (seq[::-1] if k % 2 else seq))
    readout = [bit for k, row in enumerate(records)
               for bit in (row[::-1] if k % 2 else row)]
    assert readout == list(enumerate(pos[:-1]))
    return True


def phase_test(pos, names):
    n = len(names)
    live = [set(names[:t]) & set(names[t:]) for t in range(n+1)]
    cut = [min(a, b) if a != b else None for a, b in zip(pos, pos[1:])]
    width = {}
    for a in range(n):
        seen = {}
        for t in range(a, n):
            if cut[t] is not None:
                seen.setdefault(cut[t], set()).update(live[t+1])
            width[a, t+1] = max(map(len, seen.values()), default=0)
    bound = max(1, max(len(s) for s in live))
    best = [0]
    for b in range(1, n+1):
        best.append(1+min(best[a] for a in range(b) if width[a, b] <= bound))
    phase = []
    while len(phase) < n:
        a = len(phase)
        b = max(b for b in range(a+1, n+1) if width[a, b] <= bound)
        phase.extend([1+max(phase, default=-1)]*(b-a))
    assert phase[-1]+1 == best[-1]

    # Contract copies of a slot in successive rows. Each gate below
    # equates the ports for one name, through all three kinds of boundary.
    def port(t, j):
        assert j in live[t]
        if phase[t-1] != phase[t]:
            return "endpoint", phase[t-1], j
        if cut[t-1] is None:
            return "stay", t, j
        return "slot", phase[t-1], cut[t-1], j

    parent = {}

    def find(v):
        while v != parent.setdefault(v, v):
            v = parent[v]
        return v

    order = sorted(range(n), key=lambda t: (phase[t], pos[t], t))
    for t in order:
        for j in live[t] | live[t+1] | {names[t]}:
            row = []
            if j in live[t]:
                row.append(port(t, j))
            if j in live[t+1]:
                row.append(port(t+1, j))
            if j == names[t]:
                row.append(t)
            for v in row[1:]:
                parent[find(v)] = find(row[0])
    for t in range(n):
        for u in range(t):
            assert (find(t) == find(u)) == (names[t] == names[u])
    return best[-1] > 1, order != list(range(n))


if __name__ == "__main__":
    legal = sum(streams(p, e) for e in (1, 2, 3) for p in traces(9, e))
    cases = split = reordered = 0
    for path in traces(6, 3):
        for labels in product(range(2), repeat=6):
            multi, changed = phase_test(path, labels)
            cases += 1
            split += multi
            reordered += changed
    assert min(legal, split, reordered) > 0
    print(legal, "sweeping traces,", cases, "wire tests,", split,
          "multiple phases,", reordered, "changed orders")
