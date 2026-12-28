"""Finite adverse checks for marker menus. These tapes model the continuation only."""

from collections import Counter, defaultdict
from itertools import product
from math import comb

Q, W = 32, 4
# The third row has no recorded copy. The first and second touch.
STRIPS = ((0, 0, False), (32, 1, True), (67, 0, True))
HEAD = 5
END = 67 + Q - 1 - HEAD
RIGHT = 67 + Q
SITES = {p + i: (row, Q - 1 - i if rev else i, copy)
         for copy, (p, row, rev) in enumerate(STRIPS) for i in range(Q)}
ORDER = ((0, 2), (0, 3), (1, 3), (1, 4), (2, 1))
GO = ('go', 0, 0, 0)
PATTERNS = ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def block(row, i, shift):
    return row, ((i - shift) % Q) // W


def mask(shift, choices):
    data = [[(j + 3 * r) % 5 == 1 for j in range(Q)] for r in range(3)]
    for (r, b), c in zip(ORDER, choices, strict=True):
        for a, val in enumerate(PATTERNS[c]):
            data[r][(shift + b * W + a) % Q] = val
    return tuple(tuple(map(int, row)) for row in data)


def encoded(data, tag):
    tape = {-1: ('L', 0, 0), RIGHT: ('R', 0, 0)}
    for p in range(RIGHT):
        if p not in SITES:
            tape[p] = ('gap', 0, 0)
            continue
        r, i, copy = SITES[p]
        flip = (p + i // 3 + copy) % 2
        kind = 'H' if p == HEAD else 'E' if p == END else 'cell'
        salt = (p // 7 + i * copy) % 2
        payload = data[r][i] ^ salt ^ (flip * tag)
        if kind == 'H':
            # The second cut is recognizable from this strip symbol.
            payload += 2 * tag
        tape[p] = (kind, payload, flip)
    return tape


def step(q, letter):
    """A local rule. Return next control, written symbol and signed movement."""
    mode, tag, parity, pending = q
    kind, val, flip = letter
    if mode == 'go':
        assert kind == 'H'
        return ('left', val >> 1, 0, 0), letter, -1
    if mode == 'left':
        if kind == 'L':
            return ('right', tag, 0, 0), letter, 1
        return q, letter, -1
    if mode == 'back':
        if not tag and kind == 'H':
            return GO, letter, 0
        if tag and kind == 'E':
            return ('halt', tag, parity, 0), letter, 0
        return q, letter, -1
    assert mode == 'right'
    if kind == 'R':
        return ('back', tag, parity, 0), letter, -1
    # Write on a hold. A marked one incurs another hold before restoration.
    if pending > 1:
        return (mode, tag, parity, pending - 1), letter, 0
    if pending:
        val ^= 1
    elif val & 1:
        return (mode, tag, parity, 1 + flip), (kind, val ^ 1, flip), 0
    new = val if tag else val ^ flip ^ (2 if kind == 'H' else 0)
    return (mode, tag, parity ^ (val & 1), 0), (kind, new, flip), 1


def continuation(data, tag, shift, perturb=False):
    tape = encoded(data, tag)
    if perturb:
        tape[64] = ('gap', 1, 0)
    q, p = GO, HEAD
    ex = {block(r, i, shift) for r in range(3) for i in (0, Q - 1)}
    ex.update(block(*SITES[x][:2], shift) for x in (HEAD, END))
    assert not ex.intersection(ORDER)

    def region(x):
        if x in SITES:
            r, i, copy = SITES[x]
            b = block(r, i, shift)
            if b not in ex:
                return copy, b
        return None

    assert region(HEAD) is region(END) is None
    lists = defaultdict(list)
    crossings = Counter()
    holds = moves = adjacent = resets = 0
    entry = None
    while q[0] != 'halt':
        nq, tape[p], delta = step(q, tape[p])
        a, b = region(p), region(p + delta)
        if delta and p in SITES and p + delta in SITES:
            _, i, c = SITES[p]
            _, j, d = SITES[p + delta]
            if c == d:
                assert abs(i - j) == 1
                crossings[max(i, j) % W] += 1
                if a != b:
                    assert max(i, j) % W == shift
        if a != b:
            if a is not None:
                assert entry is not None
                lists[a].append((entry, (delta, nq)))
                entry = None
            if b is not None:
                entry = (-delta, nq)
                adjacent += a is not None
        moves += abs(delta)
        holds += not delta
        p, q = p + delta, nq
        assert moves + holds < 2000
        if q == GO:
            assert not tag and not perturb and p == HEAD
            assert tape == encoded(data, 1)
            resets += 1
    assert p == END and resets == 1 - tag
    assert entry is None and sum(map(len, lists.values())) <= crossings[shift]
    assert sum(crossings.values()) <= moves and W * min(crossings[j] for j in range(W)) <= moves
    record = tuple(sorted((k, tuple(v)) for k, v in lists.items()))
    return (record, q), (holds, moves, adjacent, resets)


def replay():
    counts = Counter()
    for shift in range(W):
        runs, groups = {}, defaultdict(list)
        for x in product(range(3), repeat=len(ORDER)):
            data = mask(shift, x)
            # One logical pin in every varying block. Weights stay constant.
            for r, b in ORDER:
                s = b * W + shift
                assert data[r][s] == 0 and sum(data[r][s:s+W]) == 1
            for tag in range(2):
                record, cost = continuation(data, tag, shift)
                runs[x, tag] = record, cost
                counts['completed visits'] += sum(len(l) for _, l in record[0])
                counts['direct transfers'] += cost[2]
                counts['actual returns to GO'] += cost[3]
            chosen = sum(x) % 2
            groups[chosen, runs[x, chosen][0]].append(x)
        for (tag, record), family in groups.items():
            counts['classes'] += 1
            donors = [{x[j]: x for x in family} for j in range(len(ORDER))]
            own = set(family)
            fixed = runs[family[0], tag][1]
            for x in product(*donors):
                hybrid, duration = runs[x, tag]
                assert hybrid == record
                counts['replays'] += 1
                counts['outside class'] += x not in own
                counts['changed duration'] += duration[0] != fixed[0]
                for (copy, b), visits in hybrid[0]:
                    if b in ORDER:
                        j = ORDER.index(b)
                        donor = donors[j][x[j]]
                        assert dict(runs[donor, tag][0][0])[copy, b] == visits
            if tag:
                # One unconstrained exterior cell can flip the final verdict.
                other = continuation(mask(shift, family[0]), tag, shift, True)
                assert other[0][1][2] != record[1][2]
                counts['exterior controls'] += 1
    assert counts['outside class'] and counts['changed duration'] and counts['direct transfers']
    return dict(counts)


def adverse():
    # Every site of 01 is available separately, but no joint 01 occurs.
    arrays = [(0, 0), (1, 1)]
    assert (0, 1) in set(product(*zip(*arrays))) - set(arrays)
    # A single arbitrary language containing 00 and 11 need not admit mixing.
    a = {(0, 0), (1, 1)}
    assert set(product(*zip(*a))) - a == {(0, 1), (1, 0)}
    # Without recording block weights, row weight alone can fail under mixing.
    r = [((1, 0), (0, 0)), ((0, 0), (0, 1))]
    assert {sum(map(sum, word)) for word in product(*zip(*r))} == {0, 1, 2}
    # One very cheap grid can be the only grid without a compatible product.
    for w in (2, 4, 8, 16):
        visits = [0] + [w] * (w - 1)
        assert min(visits[1:]) * w > sum(visits)
    # Illustrate sparse stops and the 60-round constant without real-valued logs.
    for n in range(1, 2049):
        size = sum(comb(n, d) for d in range(n // 10 + 1))
        assert size**2 <= 2**n
    assert 33 * 16 * 9**60 < 10**60 and 9**10 < 2**5 * 8**9
    assert 2 * 7 < 16  # up to seven state-sized fields, two charges per crossing
    assert 32 + 64 + 16 < 128  # pin, product, visit allowance in 4096ths
    assert 5 * (256 + 256 + 62 + 128) < 4096


if __name__ == '__main__':
    adverse()
    print(replay())
