"""Exercise ring records on small histories, without a recognition task."""
from collections import Counter, defaultdict
from itertools import product


def geometry(B, turns):
    """Entry cursor and every landing count, including a terminal landing."""
    slots, c = [], 0
    for r in turns:
        slots.append({(c+i) % B for i in range(r+1)})
        c = (c+r) % B
    active = set().union(*slots)
    links = sum(map(len, slots)) - len(active)
    j = len(turns)-1
    v = max(0, sum(turns)+1-B)
    assert len(active) == min(B, sum(turns)+1)
    assert links == sum(max(0, sum(i in s for s in slots)-1) for i in range(B))
    assert links <= min(j*B, j+v)
    return slots, links


def oracle(w):
    # Fixed out-of-order pairs have a short violation. Swap the
    # palindrome reply with its complement at every odd length.
    return int(w == w[::-1]) ^ (len(w) % 2)


def label(word, owners):
    # An actual mismatch with orientation, or the common crossing bits.
    for i in range(len(word)//2):
        j = len(word)-1-i
        if word[i] != word[j]:
            return i, word[i]
    return tuple(word[i] for i in range(len(word)//2)
                 if owners[i] != owners[-1-i])


def scripts(B, x, y):
    # Each function generates a whole visit using its own private bits
    # and replies to its own submissions. No buffer inspection.
    def local(w):
        for _ in range(1+2*int(w[4])):
            yield '?'
            yield from w[2:4]
            yield '?'

    def open_all():
        yield from local(x)
        for a in range(B):
            yield x[a % 2]
            yield '>'
        yield from '>' * (B * int(x[4]))

    def change_zero():
        yield y[0]
        answer = yield '?'
        yield from local(y)
        yield y[1+answer]
        yield '>'
        yield y[1]

    def change_one():
        yield x[2]
        answer = yield '?'
        yield x[2+answer]
        if x[3] == '1':
            yield '?'
            yield x[0]
        yield from '>' * (B-1)

    def tail():
        yield y[2]
        yield '?'
        yield from '1' * (40+int(y[4]))
        yield '>'

    def hold():
        yield x[1]
        if x[3] == '1':
            yield from '>' * (B * (1+int(x[4])))

    def finish():
        yield y[3]
        last = yield '?'
        for _ in range(2, B):
            yield '>'
            yield y[last]
            last = yield '?'
        yield from local(y)

    return (open_all, change_zero, change_one, tail, hold, finish)


def run(B, x, y, stats):
    curs = 0
    pending, closed, touches = ([[] for _ in range(B)] for _ in range(3))
    visits, turns, trace = [], [], []
    for a, code in enumerate(scripts(B, x, y)):
        start, count, seen = curs, 0, {curs}
        stream, reply, history = code(), None, []
        while True:
            try:
                op = stream.send(reply)
            except StopIteration:
                break
            reply = None
            if op == '>':
                count += 1
                curs = (curs+1) % B
                seen.add(curs)
            elif op == '?':
                w = ''.join(bit for _, bit in pending[curs])
                reply = oracle(w)
                closed[curs].append((pending[curs], reply))
                pending[curs] = []
                stats['empty submissions'] += not w
            else:
                assert op in '01'
                pending[curs].append((a, op))
            history.append((op, reply))
        turns.append(count)
        visits.append((start, curs, min(B, count+1)))
        trace.append(history)
        for i in seen:
            touches[i].append((a, len(closed[i]), len(pending[i])))
    assert len(pending[0]) >= 40
    slots, total = geometry(B, turns)
    assert all({(s+i) % B for i in range(k)} == z
               for (s, _, k), z in zip(visits, slots))
    # The submission ordinal below is NOT part of the record.
    links, names = [], []
    for i in range(B):
        obs = touches[i]
        assert [a for a, _, _ in obs] == [a for a, z in enumerate(slots) if i in z]
        prev = None
        for (a, idx, size), (b, _, _) in zip(obs, obs[1:]):
            stats['skipped visits'] += b > a+1
            if not size:
                links.append(('empty',))
            elif idx == len(closed[i]):
                links.append(('tail',))
                stats['tail links'] += 1
            else:
                payload, answer = closed[i][idx]
                links.append(('live', prev == idx, size, len(payload), answer))
                if prev != idx:
                    names.append((i, payload, answer))
            prev = idx if size else None
    assert len(names) <= len(links) == total

    # Rebuild the visit of each contributing bit from the public record.
    it, decoded = iter(links), []
    for i in range(B):
        occ = [a for a, z in enumerate(slots) if i in z]
        row = [next(it) for _ in occ[1:]]
        for t, entry in enumerate(row):
            if entry[0] != 'live':
                continue
            _, same, j, m, ans = entry
            if not same:
                decoded.append((i, [], m, ans))
            slot, positions, size, bit = decoded[-1]
            assert (slot, size, bit) == (i, m, ans)
            assert len(positions) <= j <= m
            positions.extend([occ[t]] * (j-len(positions)))
            if t+1 == len(row) or row[t+1][:2] != ('live', True):
                positions.extend([occ[t+1]] * (m-j))
    assert next(it, None) is None
    shape, words, tags = [], [], []
    for raw, derived in zip(names, decoded, strict=True):
        i, payload, ans = raw
        slot, pos, m, bit = derived
        assert i == slot and ans == bit and len(payload) == m
        assert pos == [a for a, _ in payload]
        owners = tuple(a % 2 for a in pos)
        w = ''.join(z for _, z in payload)
        shape.append((owners, ans))
        words.append(w)
        tags.append(label(w, owners))
    stats['histories'] += 1
    stats['links'] += total
    stats['names'] += len(names)
    return (tuple(visits), tuple(links)), trace, shape, words, tags, turns


def audit(B, stats):
    words = [format(i, '05b') for i in range(32)]
    classes, table = defaultdict(list), {}
    for x, y in product(words, repeat=2):
        rec = run(B, x, y, stats)
        classes[rec[0]].append((x, y))
        table[x, y] = rec
    for key, pairs in classes.items():
        for p, q in product(pairs, repeat=2):
            _, ltrace, shape, lw, lt, lr = table[p]
            _, rtrace, other, rw, rt, rr = table[q]
            assert shape == other
            stats['donor pairs'] += 1
            errors = set()
            for i, (owners, bit) in enumerate(shape):
                mixed = ''.join((lw, rw)[a][i][j] for j, a in enumerate(owners))
                if oracle(mixed) != bit:
                    errors.add(bit)
            stats['only NO fails'] += errors == {0}
            stats['only YES fails'] += errors == {1}
            if lt == rt:
                assert not errors
                actual = table[p[0], q[1]]
                assert actual[0] == key
                assert actual[1] == [(ltrace, rtrace)[a % 2][a]
                                     for a in range(len(ltrace))]
                stats['safe pairs'] += 1
                stats['different turn counts'] += lr != rr


def cursor_control():
    # Two prefixes with the same slot contents. Both suffixes submit
    # both slots once, but expect the one-bit replies in a different order.
    def transcript(x, y):
        buffers = ['0', '1']
        c = x
        got = []
        for _ in range(2):
            got.append(int(buffers[c]))
            c = 1-c
        return got == [y, 1-y]
    for x, y in product(range(2), repeat=2):
        assert transcript(x, y) == (x == y)


if __name__ == '__main__':
    stats = Counter()
    for B in range(1, 7):
        for turns in product(range(7), repeat=5):
            geometry(B, turns)
            stats['turn layouts'] += 1
    for B in (2, 3, 4):
        audit(B, stats)
    cursor_control()
    assert all(stats[key] > 0 for key in ('only NO fails', 'only YES fails',
                                          'different turn counts', 'skipped visits'))
    for name, value in sorted(stats.items()):
        print(name, value)
