"""Independent finite checks of crossing pivots and first-call records."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from random import Random


def dyadic(k):
    return k > 0 and k & (k-1) == 0


def parity(word):
    return sum(word) % 2


def target(data):
    return sum((row >> 1)*(data[j] & 1) for i, row in enumerate(data)
               for j in range(i) if dyadic(i-j)) % 2


def pivots(labels, start, size):
    if size == 1:
        return []
    half = size//2
    children = pivots(labels, start, half) + pivots(labels, start+half, half)
    opposite = [(i+half, i) for i in reversed(range(start, start+half))
                if labels[i+half] != labels[i]]
    return max(children, opposite, key=len)


@cache
def rank(labels):
    rows = {}
    for i, bit in enumerate(labels):
        row = sum(1 << j for j in range(i) if bit != labels[j] and dyadic(i-j))
        while row:
            j = row.bit_length()-1
            if j in rows:
                row ^= rows[j]
            else:
                rows[j] = row
                break
    return len(rows)


def geometry():
    rng = Random(274)
    counts = Counter()
    for n in [*range(2, 17), 31, 32, 34, 63, 64, 95, 128, 129, 256]:
        p = n.bit_length()-1
        b = 1 << p
        k = b//2
        if n <= 16:
            masks = range(1 << n)
        else:
            masks = [rng.getrandbits(n) for _ in range(96)]
            # Weight balls, periodic, concentrated and alternating cuts.
            masks += [sum(1 << i for i in range(n) if i.bit_count() <= j)
                      for j in range(p+1)]
            masks += [sum(1 << i for i in range(n) if i//j % 2)
                      for j in (1, 2, 3, 4, 5, k)]
            masks += [(1 << j)-1 for j in (k//2, k, n//2, n-1)]
        for mask in masks:
            labels = tuple((mask >> j) & 1 for j in range(n))
            s = sum(labels[:b])
            t = sum(labels[:k])
            cert = pivots(labels, 0, b)
            def hit(i, j):
                return labels[i] != labels[j] and dyadic(i-j)
            for row, (i, j) in enumerate(cert):
                assert hit(i, j)
                assert all(not hit(i, c) for _, c in cert[row+1:])
            r = rank(labels)
            assert r >= len(cert)
            assert p*(b*len(cert))**2 >= (s*(b-s))**2
            counts['cases'] += 1
            if k <= 4*t <= 3*k:
                assert 1024*p*r*r >= n*n
                counts['boundary'] += 1
            if t == sum(labels):
                assert r >= t
                counts['prefix only'] += 1
        rank.cache_clear()
    print('geometry', dict(counts))


# One bounded control, tested through n=6, with history for lags 1, 2 and 4.
# The two input bits are encoded by a symbol 0..3. Symbol 4 is the marker.
END = 4
SEND = 'submit'
Q = 6


@cache
def step(state, front, cell, answer):
    """Receive only local observations. Return new state, new cell,
    work step, input advance and at most one buffer operation.
    The caller checks the operation does not depend on the reply.
    """
    phase, i, old, acc, mode, count = state

    def out(tag, rem=0, move=0, take=0, action=None, write=cell,
            index=i, hist=old, total=acc, flag=mode):
        return (tag, index, hist, total, flag, rem), write, move, take, action

    if phase == 'data':
        if front == END:
            return out('end', move=1)
        x, z = front & 1, front >> 1
        bit = z & (old ^ (old >> 1) ^ (old >> 3))
        lag = ((old << 1)+x) & 15
        origin = 1-x if i == 0 else mode
        swing = (i+origin) % 4
        motion = (0, 1, 0, -1)[swing]
        phase2 = 'batch' if i == 3 else 'data'
        rem = 0
        if i == 0 and front == 3:
            phase2, rem = 'zeros', 4  # some submitted words exceed Q
        elif i == 2 and x:
            phase2, rem = 'zeros', 1
        return out(phase2, rem, motion, 1, bit, cell ^ x, (i+1) % 8, lag, acc, origin)
    if phase == 'zeros':
        return out('zeros' if count > 1 else 'data', count-1, action=0)
    if phase == 'batch':
        return out('local', 2+answer+cell, move=-1, action=SEND,
                   total=acc ^ answer, write=answer)
    if phase == 'local':
        # This includes empty submissions. Later operations depend on replies.
        return out('local' if count > 1 else 'back', count-1,
                   action=SEND, write=cell ^ answer)
    if phase == 'back':
        return out('resume', move=1, action=acc)
    if phase == 'resume':
        return out('data', action=SEND, write=answer)
    if phase == 'end':
        return out('tail', 10+cell, move=-1, action=SEND, total=acc ^ answer)
    assert phase == 'tail'
    return out('tail' if count > 1 else 'halt', count-1,
               move=1 if count % 2 else -1, action=cell, write=1-cell)


def execute(data):
    tape = defaultdict(int)
    word = []
    state = ('data', 0, 0, 0, 0, 0)
    cursor = head = 0
    trace = []
    capped = True
    while state[0] != 'halt':
        front = data[cursor] if cursor < len(data) else END
        local = state, front, tape[head]
        left, right = step(*local, 0), step(*local, 1)
        op = left[-1]
        assert op == right[-1] and (op == SEND or left == right)
        reply = size = None
        if op == SEND:
            reply, size = parity(word), len(word)
            capped &= size <= Q
            word.clear()
        elif op is not None:
            word.append(op)
        nxt, cell, move, inc, _ = right if reply else left
        assert abs(move) <= 1 and inc in (0, 1) and (not inc or front != END)
        tape[head] = cell
        post = nxt, head+move, cursor+inc
        trace.append(((state, head, cursor), post, op, size, reply,
                      min(Q+1, len(word)), cell))
        state, head, cursor = post
    assert len(word) > Q and state[3] == target(data)
    return trace, capped, state[3]

def log_for(data, trace, answer, tile, stats):
    """None selects the boundary 0|1. An integer selects one prefix cell."""
    n = len(data)
    k = 1 << (n.bit_length()-2)
    before_marker = data+(END,)
    def endpoint(position):
        return position+(before_marker[position[2]],)
    def side(position):
        _, head, cursor = position
        return int(head > 0) if tile is None else int(cursor >= k or head != tile)
    snapshot = 0
    fields, actions = [], []
    start = 0
    for i, (pre, post, op, length, response, level, write) in enumerate(trace):
        if tile is not None and pre[1] == tile and pre[2] < k:
            snapshot = write
        stop = tile is not None and pre[2] < k == post[2]
        if side(pre) == side(post) and not stop and i+1 < len(trace):
            continue
        group = side(pre)
        chunk = trace[start:i+1]
        assert all(side(line[0]) == group for line in chunk)
        history = tuple((line[2], line[3], line[4]) for line in chunk)
        first = next(((size, val) for token, size, val in history if token == SEND), None)
        fields.append((group, endpoint(chunk[0][0]), endpoint(post), first, level))
        actions.append(history)
        start = i+1
    owners = tuple(who for who, entry, leave, _, _ in fields
                   for _ in range(entry[2], leave[2]))
    assert len(owners) == n
    first_count = owners[:k].count(0)
    if tile is None:
        if not k <= 4*first_count <= 3*k:
            return
    elif 2*first_count < k:
        return
    stats['tile paths' if tile is not None else 'boundary paths'] += 1
    # Rebuild which side supplies each query bit from the fields alone.
    pending, tests = (), []
    for who, entry, leave, first, level in fields:
        if first is not None:
            size, expected = first
            assert len(pending) <= size <= Q
            layout = pending+(who,)*(size-len(pending))
            tests.append((layout, expected))
            pending = ()
        assert len(pending) <= level
        pending += (who,)*(level-len(pending))
    assert len(pending) == Q+1
    # Independently compare with the actual buffer operations.
    word, pieces = [], [[], []]
    count = 0
    local = [[], []]
    for field, history in zip(fields, actions):
        who = field[0]
        local[who].append(history)
        fresh = True
        for token, size, val in history:
            if token == SEND:
                assert size == len(word) and val == parity(b for _, b in word)
                if fresh:
                    layout, reply = tests[count]
                    assert reply == val and layout == tuple(t for t, _ in word)
                    for owner in (0, 1):
                        pieces[owner].append(tuple(b for t, b in word if t == owner))
                    count += 1
                    fresh = False
                else:
                    assert all(t == who for t, _ in word)
                    stats['further local calls'] += 1
                word = []
            elif token is not None:
                word.append((who, token))
    assert count == len(tests)
    key = tile, snapshot, answer, tuple(fields)
    return key, owners, tests, local, pieces


def replay(n):
    groups = {}
    stats = Counter()
    for data in product(range(4), repeat=n):
        trace, capped, answer = execute(data)
        if not capped:
            stats['over cap inputs'] += 1
            continue
        stats['under cap inputs'] += 1
        for tile in (None, 0, 1):
            observed = log_for(data, trace, answer, tile, stats)
            if observed is None:
                continue
            key, owners, tests, local, pieces = observed
            pattern, shape, accepts, by_side = groups.setdefault(key, (owners, tests, set(), [{}, {}]))
            assert (owners, tests) == (pattern, shape)
            accepts.add(data)
            for s in (0, 1):
                bits = tuple(b for b, a in zip(data, owners) if a == s)
                datum = local[s], pieces[s]
                assert by_side[s].setdefault(bits, datum) == datum
    for key, (owners, tests, accepts, (left, right)) in groups.items():
        stats['records'] += 1
        stats['both vary'] += len(left) > 1 and len(right) > 1
        # For parity, both reply indicators have price one across all splits.
        # Check the bound including the two projection densities.
        assert len(accepts)**2*(1 << rank(owners)) <= 4**n * len(left)*len(right)
        for a, b in product(left, right):
            raw = iter(a), iter(b)
            mixed = tuple(next(raw[s]) for s in owners)
            failures = set()
            for j, (layout, reply) in enumerate(tests):
                sides = iter(left[a][1][j]), iter(right[b][1][j])
                bits = tuple(next(sides[s]) for s in layout)
                assert all(next(it, None) is None for it in sides)
                if parity(bits) != reply:
                    failures.add(reply)
            assert (not failures) == (mixed in accepts)
            if not failures:
                assert target(mixed) == key[2]
            stats['tested products'] += 1
            stats['false without negative tests'] += failures == {0}
            stats['false without positive tests'] += failures == {1}
    return stats


if __name__ == '__main__':
    geometry()
    counts = sum((replay(n) for n in (4, 5, 6)), Counter())
    print('histories', dict(counts))
    assert counts['false without negative tests'] and counts['false without positive tests']
