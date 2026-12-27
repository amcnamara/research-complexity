"""Replay the triangle layout using packed truth tables, no search.

With one bit per word, check every occupied site including all unit steps.
With two bits and a spare Bob word, check every ordered operation, omitting
the long interpolations. All Boolean functions are built on each side.
"""
from collections import Counter
from functools import reduce
from itertools import product
from operator import or_


def local(op, x, y):
    return tuple(op(a, b) for a, b in zip(x, y))


def delta(x):
    return x[0] ^ x[1]


def xor(x, y):
    return local(int.__xor__, x, y)


def replay(side, d, m, spare, physical):
    count = side*(side+1)//2
    pairs = list(product(product(range(m), repeat=count),
                         product(range(m+spare), repeat=count)))
    one = (1 << len(pairs))-1
    bits = [[tuple(sum(((z[e][v] >> i) & 1) << j for j, z in enumerate(pairs))
                   for e in range(2)) for i in range(d)] for v in range(count)]
    w = [reduce(or_, map(delta, word)) for word in bits]
    cap = 2*d*d*2**(2*d)+2
    gap = 8*(cap+1)
    steps = 4*gap
    operations = Counter()
    depth = 0
    # Lane entries are local bit pairs. Every transition carries all lanes.
    lanes = [(one, 0)]
    positions = [0]
    answer = [0]*(count+1)

    def pack(blocks):
        used = Counter()
        result = []
        for k in blocks:
            result.append(k*gap+8*used[k])
            used[k] += 1
            assert used[k] <= cap
        return result

    def advance(out, edges, dest=None, marked=None):
        nonlocal depth, positions, lanes
        if dest is None:
            blocks = {j: positions[i]//gap for i, j in edges}
            assert all(blocks[j] == positions[i]//gap for i, j in edges)
            dest = pack([blocks[j] for j in range(len(out))])
        assert len(out) == len(dest) and all(y-x >= 8 for x, y in zip(dest, dest[1:]))
        assert edges == sorted(edges) and edges == sorted(edges, key=lambda edge: edge[1])
        assert {i for i, _ in edges} == set(range(len(lanes)))
        assert {j for _, j in edges} == set(range(len(out)))
        src = [i for i, _ in edges]
        dst = [j for _, j in edges]
        incoming = Counter(dst)
        outgoing = Counter(src)
        start, end, signals = [], [], []
        for k, (i, j) in enumerate(edges):
            assert incoming[j]*outgoing[i] <= 2
            start.append(positions[i]+(-1 if src[k+1:k+2] == [i] else 1))
            end.append(dest[j]+(-1 if dst[k+1:k+2] == [j] else 1))
            assert abs(start[-1]-end[-1]) <= steps
            if incoming[j] > 1:
                assert lanes[i] == out[j]
            signals.append(delta(out[j]))
        for line in (start, end):
            assert all(b-a >= 2 for a, b in zip(line, line[1:]))
        ports = dict(zip(start, signals))
        for i, (q, val) in enumerate(zip(positions, lanes)):
            failure = delta(val) & ~(ports.get(q-1, 0) | ports.get(q+1, 0))
            if marked is not None and i == marked[0]:
                answer[marked[1]] |= failure
            else:
                assert not failure
        if physical:
            # Equal values on a path and identical copies at merges.
            # These assertions account for both neighboring successor slots.
            prev = start
            for t in range(1, steps+1):
                now = [r+t+2*(t*(s-r-steps)//(2*steps)) for r, s in zip(start, end)]
                assert all(abs(a-b) == 1 for a, b in zip(prev, now))
                assert all(a < b for a, b in zip(now, now[1:]))
                assert -depth-1-t <= now[0] and now[-1] <= depth+1+t
                prev = now
            assert prev == end
        depth += steps+2
        positions, lanes = dest, out
        operations["frames"] += 1

    def edit(i, length, values, marked=None):
        new = lanes[:i]+values+lanes[i+length:]
        edges = [(k, k) for k in range(i)]
        edges += [(k, j) for k in range(i, i+length) for j in range(i, i+len(values))]
        edges += [(k, k+len(values)-length) for k in range(i+length, len(lanes))]
        advance(new, edges, marked=marked)

    def split(i, values):
        if len(values) == 1:
            assert lanes[i] == values[0]
            return
        rest = reduce(lambda x, y: local(int.__or__, x, y), values[1:])
        edit(i, 1, [values[0], rest])
        split(i+1, values[1:])

    def expose(i, x):
        # Expand a conjunction into its literal discrepancies.
        if len(x) == 1:
            assert delta(lanes[i]) == delta(x[0])
            return
        rest = reduce(lambda a, b: local(int.__and__, a, b), x[1:])
        edit(i, 1, [x[0], rest])
        expose(i+1, x[1:])

    def compare(i, child, label):
        x = [bits[v][k] for v, k in child]
        patterns = list(product(range(2), repeat=len(x)))
        literals = [[a if t else xor(a, (one, one)) for a, t in zip(x, pattern)]
                    for pattern in patterns]
        guards = [reduce(lambda a, b: local(int.__and__, a, b), row) for row in literals]
        split(i, [local(int.__and__, lanes[i], g) for g in guards])
        for j in reversed(range(len(patterns))):
            edit(i+j, 1, [guards[j]], (i+j, label))
            operations["gates"] += 1
            expose(i+j, literals[j])
            # Complemented and ordinary occurrences have the same delta.
            for k in range(len(x)):
                assert delta(lanes[i+j+k]) == delta(x[k])
                lanes[i+j+k] = x[k]
        return child*len(patterns)

    def exchange(i):
        u, v = lanes[i:i+2]
        s = xor(u, v)
        edit(i+1, 1, [u, s])
        edit(i, 2, [u])
        t = xor(u, s)
        edit(i, 1, [t, s])
        edit(i+1, 2, [s])
        edit(i+1, 1, [t, xor(t, s)])
        edit(i, 2, [t])
        assert lanes[i:i+2] == [v, u]
        operations["exchanges"] += 1

    def collect(keys, offset):
        assert len(keys)+offset <= len(lanes)
        for j in range(1, len(keys)):
            i = j
            while i > 0 and keys[i] < keys[i-1]:
                exchange(offset+i-1)
                keys[i-1], keys[i] = keys[i], keys[i-1]
                i -= 1
        for i in reversed(range(1, len(keys))):
            if keys[i] == keys[i-1]:
                assert lanes[offset+i-1] == lanes[offset+i]
                edit(offset+i-1, 2, [lanes[offset+i]])
                keys.pop(i)
        assert lanes[offset:offset+len(keys)] == [bits[v][k] for v, k in keys]
        return keys

    assert delta(lanes[0]) == one
    collect(compare(0, [(0, i) for i in range(d)], 0), 0)
    expected = [one ^ w[0]]
    for t in range(side-1):
        first = t*(t+1)//2
        arrivals = []
        for i in reversed(range(t+1)):
            left = first+i+t+1
            targets = [(v, k) for v in [left, left+1] for k in range(d)]
            keys = []
            for k in reversed(range(d)):
                keys[:0] = compare(i*d+k, targets, first+i+1)
            arrivals[:0] = collect(keys, i*d)
        for v in range(first, first+t+1):
            expected.append(w[v] & ~(w[v+t+1] | w[v+t+2]))
        base = first+t+1
        advance(lanes, [(i, i) for i in range(len(lanes))],
                pack([2*(v-base)-t-1 for v, _ in arrivals]))
        for i in reversed(range(t+2)):
            block = [key for key in arrivals if key[0] == base+i]
            collect(block, arrivals.index(block[0]))
    bottom = count-side
    assert lanes == [x for word in bits[bottom:] for x in word]
    for i, bit in enumerate(lanes):
        answer[bottom+1+i//d] |= delta(bit)
    expected.extend(w[bottom:])
    assert answer == expected
    assert reduce(or_, answer) == one
    assert depth <= side*32*cap**2*(steps+2)
    print("side", side, "bits", d, "pairs", len(pairs), "physical", physical,
          "depth", depth, dict(operations))


if __name__ == "__main__":
    replay(3, 1, 2, 0, True)
    replay(2, 2, 3, 1, False)
