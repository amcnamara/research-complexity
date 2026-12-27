"""Exact one-run program. Generate reachable gates, then replay physical jumps."""

from itertools import product
from random import Random


def step(n, r, state):
    """A query in logical rank r. State fields have a rank-dependent meaning."""
    j, f = state
    if r < 2*n:
        k = r // 2
        if r % 2 == 0:
            return k, ((2*j, f), (2*j+1, f))
        return n+k, ((j, f & (j % 2 == 0)), (j, f & (j % 2 == 1)))
    z = r-2*n
    if z == 0:
        return 2*n+j, ((j, 0), (j, f))
    b = 1 << (z.bit_length()-1)
    wire = 2*n+(j ^ 1)*b+(z-b)
    nxt = (j//2 if z+1 == 2*b else j, f)
    return wire, (nxt, nxt)


def ranks(n):
    length = 2*n+(1 << n)
    rows = []
    states = {(0, 1)}
    for r in range(length):
        row = {s: step(n, r, s) for s in sorted(states)}
        rows.append(row)
        states = {u for _, moves in row.values() for u in moves}
    assert states == {(0, 0), (0, 1)}
    rows.append({s: s[1] for s in sorted(states)})
    return rows


def labels(sizes, width):
    return sum((m-1)//width+1 for m in sizes)


def layout(rows, width):
    """All public control is compiled into (layer, position) and edges."""
    pos = []
    layer = 0
    for row in rows:
        pos.append({s: (layer+j//width, j % width) for j, s in enumerate(row)})
        layer += (len(row)-1)//width+1
    gates = {}
    for r, row in enumerate(rows[:-1]):
        for s, (wire, nxt) in row.items():
            here = pos[r][s]
            ends = tuple(pos[r+1][u] for u in nxt)
            assert all(there[0] > here[0] for there in ends)
            gates[here] = wire, ends
    for s, ans in rows[-1].items():
        gates[pos[-1][s]] = ans
    assert len(gates) == sum(map(len, rows))
    assert layer <= 2*(len(rows)-1)+1
    return gates


def audit(n, rows):
    """Universal freshness at merges by propagating sets over both successors."""
    length = 2*n+(1 << n)
    past = {(0, 1): 0}
    for r, row in enumerate(rows[:-1]):
        after = {}
        assert past.keys() == row.keys()
        for state, (wire, nxt) in row.items():
            assert 0 <= wire < length
            assert (r < 2*n) == (wire < 2*n)
            bits = past[state]
            assert not bits & (1 << wire)
            for v in nxt:
                new = bits | (1 << wire)
                assert after.setdefault(v, new) == new
        past = after
    assert past.keys() == rows[-1].keys()
    assert set(past.values()) == {(1 << length)-1}


def replay(gates, n, i, x, v):
    """Execution has only the physical position. Other variables are monitors."""
    length = 2*n+(1 << n)
    node = (0, 0)
    trail = []
    slack = 0
    while isinstance(gates[node], tuple):
        wire, nxt = gates[node]
        trail.append(wire)
        if wire < n:
            b = i >> (n-1-wire)
        elif wire < 2*n:
            b = x >> (2*n-1-wire)
        else:
            b = v >> (wire-2*n)
        dest = nxt[b & 1]
        slack += dest[0] - node[0] - 1
        node = dest
    assert len(trail) == length and set(trail) == set(range(length))
    assert trail[2*n] == 2*n+i and min(trail[2*n:]) == 2*n
    assert slack == node[0]-length and 0 <= slack <= length
    assert gates[node] == ((i == x) & (v >> i))
    return slack


def main():
    rng = Random(712)
    for n in range(2, 13):
        h = 1 << n
        length = 2*n+h
        rows = ranks(n)
        sizes = list(map(len, rows))
        assert sum(sizes) <= (2*n+8)*h-4
        assert labels(sizes, 2*n+8) <= 2*length+1
        width = next(w for w in range(1, 2*n+9)
                     if labels(sizes, w) <= 2*length+1)
        audit(n, rows)
        gates = layout(rows, width)
        if n <= 3:
            samples = product(range(h), range(h), range(1 << h))
        else:
            samples = ((i, i if j % 2 else rng.randrange(h), rng.getrandbits(h))
                       for j in range(32) for i in [rng.randrange(h)])
        jumps = [replay(gates, n, *sample) for sample in samples]
        print(n, sum(sizes), max(sizes), width, labels(sizes, width), 2*length+1,
              len(jumps), min(jumps), max(jumps))
        if n == 2:
            print("logical widths", sizes)
            print("physical widths", [sum(a == t for a, _ in gates)
                                       for t in range(labels(sizes, width))])
            # Keeping the whole address for V[i XOR z] would miss this merge.
            assert rows[2*n+2][(0, 1)][0] == 2*n+2
            assert (0 ^ 2) != (1 ^ 2)
            assert len({i ^ 2 for i in range(h)}) == h


if __name__ == "__main__":
    main()
