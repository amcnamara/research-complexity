"""Finite stack records for the movement bound. Actions and lengths are tiny."""
from collections import Counter
from itertools import accumulate


def answer(w):
    # Both polarities occur, with a fixed answer outside the tested range.
    return len(w) <= 8 and (w == w[::-1]) != (len(w) % 2 == 1)


def legal(size, depth=0):
    if size == 0:
        yield ''
        return
    for c in '.' + ('+' if depth < 3 else '') + ('01!' if depth else ''):
        for rest in legal(size-1, depth + (c == '+') - (c == '!')):
            yield c + rest


def encode(path, sizes, stats):
    # Frame numbers and the operations themselves are never sent.
    stack, word, replies, record, snapshots, visits = [], {}, {}, [], [], []
    start = 0
    for j, stop in enumerate(accumulate(sizes)):
        low, local = len(stack), []
        for k in range(start, stop):
            c = path[k]
            reply = None
            if c == '+':
                stack.append(k)
                word[k] = []
            if c in '01':
                word[stack[-1]].append((j % 2, c))
            if c == '!':
                key = stack.pop()
                reply = answer(''.join(c for _, c in word[key]))
                replies[key] = reply
            low = min(low, len(stack))
            local.append((c, reply))
        visits.append(tuple(local))
        snapshots.append((low, [(key, len(word[key])) for key in stack]))
        start = stop
    assert start == len(path)
    names, named = [], set()
    for j, (low, current) in enumerate(snapshots):
        d = len(current)
        floor = min([d] + [s[0] for s in snapshots[j+1:]])
        report = []
        for i, (key, p) in enumerate(current, start=1):
            assert (key in replies) == (i > floor)
            if i <= floor:
                stats['permanent entries'] += 1
                continue
            if not p:
                stats['future empty prefixes'] += 1
                continue
            if key not in named:
                names.append(key)
                named.add(key)
            report.append((i, p, len(word[key]), replies[key]))
        record.append((low, d, floor, tuple(report)))
    # Recovery solely from height and productive-prefix fields.
    open_ids, shaped, actual = {}, [], []
    for j, (low, height, floor, report) in enumerate(record):
        nxt = {}
        for i, p, m, bit in report:
            assert floor < i <= height
            if i <= low and i in open_ids:
                ordinal = open_ids[i]
                stats['continuations'] += 1
            else:
                stats['live rebuilds'] += i in open_ids
                ordinal = len(shaped)
                shaped.append(([], m, bit))
            owners, size, label = shaped[ordinal]
            assert m == size and bit == label and len(owners) <= p
            owners.extend([j % 2] * (p-len(owners)))
            nxt[i] = ordinal
        for i, ordinal in open_ids.items():
            if i > low:
                owners, size, _ = shaped[ordinal]
                owners.extend([j % 2] * (size-len(owners)))
            else:
                assert nxt[i] == ordinal
        open_ids = nxt
    assert not open_ids and len(shaped) == len(names)
    for key, (owners, m, bit) in zip(names, shaped):
        assert owners == [p for p, _ in word[key]]
        assert len(owners) == m and replies[key] == bit
        side = int(owners.count(0) > owners.count(1))
        actual.append(''.join(c for p, c in word[key] if p == side))
    stats['names'] += len(names)
    return tuple(record), tuple(actual), tuple(visits)


def pasted(x, y):
    frames = []
    for j, visit in enumerate(x):
        for c, bit in (y[j] if j % 2 else visit):
            if c == '+':
                frames.append('')
            if c in '01':
                frames[-1] += c
            if c == '!':
                actual = answer(frames.pop())
                if actual != bit:
                    return False
            assert len(frames) <= 3
    return True


def main():
    stats = Counter()
    first, safe = {}, {}
    for path in legal(8):
        for sizes in ((2, 3, 1, 2), (1, 2, 3, 2), (2, 2, 2, 2)):
            stats['paths with cuts'] += 1
            rec, tags, visits = encode(path, sizes, stats)
            blind = first.setdefault(rec, visits)
            anchor = safe.setdefault((rec, tags), visits)
            if visits != anchor:
                assert pasted(visits, anchor) and pasted(anchor, visits)
                stats['safe directed tests'] += 2
            if blind != visits:
                stats['failures without products'] += int(not pasted(blind, visits))
                stats['failures without products'] += int(not pasted(visits, blind))
    assert stats['failures without products'] and stats['live rebuilds']
    stats['bare records'], stats['labeled records'] = len(first), len(safe)
    for key, value in sorted(stats.items()):
        print(key, value)


if __name__ == '__main__':
    main()
