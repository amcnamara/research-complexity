"""Shifted cell tests on packed probe answers and explicit K=2 descriptions."""
from itertools import product
from pathlib import Path
import sys

# The dependency is the published record encoder of bit-observable.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bit-observable"))
from wiring import example


def masks(k, r, exact_not=False):
    full = (1 << k)-1
    hit = set()

    def issue(y):
        hit.add(y ^ r)
        return y ^ (full if y == r else 0)

    grow, prune = {0: 0}, {full: full}
    issue(0)
    issue(full)
    for x in range(1, full+1):
        low = x & -x
        grow[x] = issue(grow[x ^ low] | low)
    neg = {1 << i: full ^ (1 << i) if exact_not else issue(full ^ (1 << i))
           for i in range(k)}
    for x in range(full-1, -1, -1):
        low = (full ^ x) & -(full ^ x)
        prune[x] = issue(prune[x | low] & neg[low])
    assert hit == set(range(full+1))


def fanout():
    # Four terminals on two probes. Every unordered input pair including repeats.
    count, prices = [0]*4, [[0]*4 for _ in range(4)]

    def extend(states, touched, first):
        s = len(first)
        count[s] += 1
        for r in range(4):
            assert (0 in touched[r]) == (r in first)
            if r not in first:
                assert touched[r] == {u ^ r for u in first}
        for cell in range(4):
            p = sum(cell in t for t in touched)
            prices[s][cell] = max(prices[s][cell], p)
            assert p <= (s if cell == 0 else s+max(0, s-1))
        if s == 3:
            return
        for i in range(4+s):
            for j in range(i+1):
                for op in (int.__and__, int.__or__):
                    step(states, touched, first, [op(row[i], row[j]) for row in states])
            step(states, touched, first, [row[i] ^ 3 for row in states])

    def step(states, touched, first, vals):
        outputs = [(y ^ 3) if y == r else y for r, y in enumerate(vals)]
        extend([row+[v] for row, v in zip(states, outputs)],
               [h | {vals[r] ^ r} for r, h in enumerate(touched)], first + [vals[-1]])

    # Last trace is exact because its index is outside the four shifts.
    extend([list(range(4)) for _ in range(5)], [set() for _ in range(4)], [])
    print("circuits by size", count, "maximum shifts hit by cell", prices)


def gray(k):
    full = (1 << k)-1
    values = [0]*(full+1)
    seen = set()
    previous = 0
    for i in range(1 << (k-1)):
        word = i ^ (i >> 1)
        mask = previous ^ word
        assert i == 0 or mask.bit_count() == 1
        for r, x in enumerate(values):
            y = (x | mask) if word & mask else x & (full ^ mask)
            if (y ^ r) == full:
                seen.add(r)
            values[r] = y ^ (full if y == r else 0)
        assert len(seen) == 2*i + 1
        previous = word


def printed():
    # Eight vertex coordinates with four flags, one low address bit per name.
    m, w, width = 8, 3, 12
    active = [4, 5, 6, 7]
    a = [2*w+1+i*width+2+w-1 for i in active]
    b = [j+m*width for j in a]
    rows = [format(i, "08b") for i in range(256)]

    def evaluate(word, offset, vertex):
        out = 0
        for i in range(offset, offset+m):
            start = 2*w+1+i*width
            rec = word[start:start+width]
            arity = int(rec[:2], 2)
            args = [int(rec[t:t+w], 2) for t in range(2, 2+w*arity, w)]
            idx = int("0" + "".join(vertex[j] for j in args), 2)
            out = 2*out + int(rec[-4+idx])
        return out

    probes = []
    for j in (0, 1):
        names = [v for i in range(4) for v in (0, (i >> j) & 1)]
        probes.append(example(w, 1, "11", names)[0])
    for r in range(4):
        assert sum(int(z[b[r]]) << j for j, z in enumerate(probes)) == r
    counts, labels = [0]*4, {}
    for d in ("11", "01"):
        for names in product(range(2), repeat=8):
            word, slots = example(w, 1, d, names)
            assert set(slots) == set(a+b)
            A = evaluate(word, 0, rows[0])
            assert A and evaluate(word, m, rows[0]) == 0
            edges = []
            for i, v in enumerate(rows):
                j = evaluate(word, 0, v)
                if evaluate(word, m, rows[j]) == i:
                    edges.append((i, j))
            assert edges[0] == (0, A) and len(edges) in (1, 2)
            if len(edges) == 2:
                assert edges[1][0] == A and edges[1][1] not in (0, A)
            colour = edges[-1][1] >> 7
            assert colour == all(d[i]+d[j] != "11" for i, j in zip(names[::2], names[1::2]))
            regular = int(word[a[0]]) + 2*int(word[a[1]])
            cell = regular if d == "11" and all(word[j] == "0" for j in b) else 0
            counts[cell] += 1
            labels[d, names] = colour
            for r in range(4):
                original = int(word[b[r]])
                approx = original ^ (cell == 0)
                assert (approx == colour or (original == colour and approx != colour))
    assert all(any(labels["01", x] != labels["01", x[:i]+(x[i]^1,)+x[i+1:]]
                   for x in product(range(2), repeat=8)) for i in range(8))
    print("printed restricted cell sizes", counts)


if __name__ == "__main__":
    for k in range(1, 11):
        gray(k)
        for r in range(1 << k):
            for exact in (False, True):
                masks(k, r, exact)
    print("Gray paths and two mask trees passed, k=1..10, both NOT conventions")
    fanout()
    printed()
