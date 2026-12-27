"""Finite controls for the route count, crossing rectangles and exterior code."""
from collections import defaultdict
from itertools import product


def perm(m, i):
    return 2*(i % (m//2)) + i//(m//2)


def labels():
    total = balanced = intact = 0
    for m in range(2, 19, 2):
        d = (m-1).bit_length()
        image = [0]*(1 << m)
        even = sum(1 << j for j in range(0, m, 2))
        for mask in range(1 << m):
            if mask:
                last = mask & -mask
                image[mask] = image[mask-last] | (1 << perm(m, last.bit_length()-1))
            total += 1
            s = mask.bit_count()
            # Minimize F0+F1 over the second coloring, one target at a time.
            f = (mask ^ image[mask]).bit_count()
            r = (even & (mask ^ (mask >> 1))).bit_count()
            assert 2*s*(m-s) <= (1 << d)*d*(f+r)
            if m <= 4*s <= 3*m:
                balanced += 1
                if 16*d*r <= m:
                    assert 16*d*f >= m
                if f == 0:
                    assert r > 0
                    intact += 1
        if m == 8:
            mask = sum(1 << j for j in (0, 1, 2, 4))
            assert image[mask] == mask
            assert (even & (mask ^ (mask >> 1))).bit_count() == 2
    print('masks, balanced, balanced with both matchings intact', total, balanced, intact)


def truth(data, b):
    m = len(data)//2
    return sum(data[i]*data[m+(perm(m, i) if b else i)] for i in range(m)) % 2


def execute(m, data, b):
    """One toy control per fixed small m. All addresses in this harness are
    bounded and can be unrolled into states. Only the scanned cell is used.
    """
    feed = data+(b, 2)
    tape = [(1-i % 2, i % 2) for i in range(m+1)]
    head = cursor = 0
    log = []

    def step(state, move=0, take=False, write=None):
        nonlocal head, cursor
        assert -1 <= move <= 1
        if write is not None:
            tape[head] = write
        log.append((head, head+move, cursor, cursor+int(take), state))
        head += move
        cursor += int(take)
        assert 0 <= head <= m and 0 <= cursor <= 2*m+1

    def walk(target, state):
        # The schedule is determined by the bounded phase and index.
        while head != target:
            move = 1 if head < target else -1
            step((state, head+move), move)

    for block in (0, 1):
        walk(0, ('return', block))
        for i in range(m):
            assert head == i and cursor == block*m+i
            bit = feed[cursor]
            a, z = tape[head]
            cell = (a, bit) if block else (bit, z)
            # Sometimes leave the write cell before advancing. The holding
            # state does not carry the departing bit on even positions.
            if i % 2 == 0 or bit:
                step(('hold', block, i), 1, write=cell)
                step(('arrive', block, i+1), take=True)
            else:
                step(('arrive', block, i+1), 1, True, cell)
        if block == 0:
            after_x = (tuple(tape), tuple(log))
    assert feed[cursor] == b
    step(('select', b), take=True)
    out = 0
    for i in range(m):
        walk(i, ('get', b, i, out))
        u = tape[head][0]
        step(('saved', b, i, out, u))
        walk(perm(m, i) if b else i, ('pair', b, i, out, u))
        out ^= u & tape[head][1]
        step(('parity', b, i, out))
    step(('halt', out))
    assert out == truth(data, b)
    return out, after_x, log


def crosses(k, p, q):
    return (p <= k) != (q <= k)


def exterior(m):
    checked = simultaneous = 0
    codes, weakened, bare = {}, defaultdict(set), defaultdict(set)
    for x in product(range(2), repeat=m):
        _, (tape, history), _ = execute(m, x+(0,)*m, 0)
        owner = [p for p, _, i, j, _ in history if i < j]
        for left in range(-1, m):
            for right in range(left+1, m+1):
                outside = tuple(x[i] for i, p in enumerate(owner) if not left < p <= right)
                if 2*len(outside) >= m:
                    continue
                checked += 1
                events = []
                for p, q, i, j, state in history:
                    for k in (left, right):
                        if crosses(k, p, q):
                            events.append((k, q-p, state, j, x[j] if j < m else None))
                            simultaneous += j == m
                meta = (left, right, outside, history[-1][1], history[-1][-1])
                snapshot = tape[left+1:right+1]
                code = meta, tuple(events), snapshot
                assert codes.setdefault(code, x) == x
                weakened[meta, tuple(e[:-1] for e in events), snapshot].add(x)
                bare[meta, tuple(events)].add(x)
    ambiguous = [sum(len(v) > 1 for v in table.values()) for table in (weakened, bare)]
    assert all(ambiguous) and simultaneous
    return checked, simultaneous, *ambiguous

def records(m):
    cases = many = unequal = mixed_edges = marker = simultaneous = 0
    groups = {}
    count = 0
    for data in product(range(2), repeat=2*m):
        previous = {}
        for b in (0, 1):
            value, _, log = execute(m, data, b)
            feed = data+(b, 2)
            ordinary = [(p, i) for p, _, i, j, _ in log if i < j and i < 2*m]
            assert len(ordinary) == 2*m
            for k in range(-1, m+1):
                sides = tuple(p <= k for p, _ in ordinary)
                if b == 0:
                    previous[k] = sides
                assert sides == previous[k]
                marks = tuple((q-p, state, j, feed[j]) for p, q, i, j, state in log
                              if crosses(k, p, q))
                # Decode the sets from the fields, independently of old heads.
                active = 0 <= k
                decoded = []
                for move, _, j, _ in marks:
                    assert (move == 1) == active
                    decoded.extend([active]*(j-len(decoded)))
                    active = not active
                decoded.extend([active]*(2*m+1-len(decoded)))
                assert tuple(decoded[:2*m]) == sides
                assert sum(sides[i] != sides[i+1] for i in range(0, m, 2)) <= len(marks)
                marker += any(j == 2*m+1 for _, _, j, _ in marks)
                simultaneous += any(crosses(k, p, q) and j > i for p, q, i, j, _ in log)
                key = b, k, value, marks
                found, left, right, lengths, inputs = groups.setdefault(
                    key, (sides, set(), set(), set(), set()))
                assert sides == found
                left.add(tuple(x for x, flag in zip(data, sides) if flag))
                right.add(tuple(x for x, flag in zip(data, sides) if not flag))
                lengths.add(len(log))
                inputs.add(data)
                cases += 1
    for (b, k, value, marks), (sides, left, right, lengths, inputs) in groups.items():
        split = sum(sides[i] != sides[m+(perm(m, i) if b else i)] for i in range(m))
        assert len(inputs) == len(left)*len(right) <= 1 << (2*m-split)
        mixed_edges += split > 0
        unequal += len(lengths) > 1
        many += len(left) > 1 and len(right) > 1
        for u, v in product(left, right):
            a, z = iter(u), iter(v)
            mixed = tuple(next(a) if bit else next(z) for bit in sides)
            assert mixed in inputs and truth(mixed, b) == value
            count += 1
    assert count == cases
    return cases, len(groups), mixed_edges, many, unequal, marker, simultaneous


if __name__ == '__main__':
    labels()
    ext = [exterior(m) for m in (2, 4, 6, 8)]
    print('exterior tests, crossings on final advance, ambiguous without held bits or snapshot')
    print(ext)
    traces = [records(m) for m in (2, 4, 6)]
    print('paths with cut, records, split, both sides vary, unequal times, marker, concurrent')
    print(traces)
    assert all(map(sum, zip(*traces)))
