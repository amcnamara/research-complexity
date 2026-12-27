"""Incidences of charged prefixes with moves. No decision problem or oracle search."""
from bisect import bisect_left
from collections import Counter
from itertools import product
from random import Random

from visits import scripts, oracle


def trace(slots, left, right, rng):
    """Adaptive operations on a unit walk. Append and submit use departing cells."""
    words = [[] for _ in range(slots)]
    slot = 0
    pos = [0]
    closed = {}
    live = {}
    for code in scripts(slots, left, right):
        stream, answer = code(), None
        direction = rng.choice((-1, 1))
        while True:
            try:
                op = stream.send(answer)
            except StopIteration:
                break
            answer = None
            step = len(pos) - 1
            if op == '>':
                slot = (slot + 1) % slots
            elif op == '?':
                steps = [t for t, _ in words[slot]]
                closed[step] = slot, steps
                if steps:
                    for j in range(steps[0], step):
                        assert (j, slot) not in live
                        live[j, slot] = step, sum(t <= j for t in steps)
                answer = oracle(''.join(x for t, x in words[slot]))
                words[slot] = []
            else:
                assert op in '01'
                words[slot].append((step, op))
            move = rng.choice((direction, direction, direction, -direction, 0))
            pos.append(pos[-1] + move)
    assert sum(p for _, p in live.values()) >= sum(
        len(a) * (len(a) + 1) // 2 for _, a in closed.values())
    return pos, closed, live


def audit(slots, data, stop, counts):
    pos, closed, live = data
    mid = pos[len(pos) // 2]
    if stop is None:
        family = [(u,) for u in range(min(pos), max(pos))]
    else:
        reach = max(mid - min(pos), max(pos) - mid)
        family = [(mid - 1 - i, mid + i) for i in range(reach)]
    all_walls = [u for walls in family for u in walls]
    assert len(all_walls) == len(set(all_walls))
    counts['wide cuts' if stop is None else 'narrow cuts'] += len(family)
    payments = {}
    by_word = Counter()
    for walls in family:
        def owner(t):
            if stop is None:
                return int(pos[t] <= walls[0])
            return int(t <= stop and walls[0] < pos[t] <= walls[1])

        jumps = {t for t in range(len(pos)-1)
                 if pos[t] != pos[t+1] and min(pos[t], pos[t+1]) in walls
                 and (stop is None or t <= stop)}
        if stop is not None:
            counts['stops at a crossing'] += stop in jumps
            jumps.add(stop)
        jumps = sorted(jumps)
        stop_slots = set()
        for e, (slot, appends) in closed.items():
            if not appends:
                continue
            parts = sum(owner(t) for t in appends)
            price = min(parts, len(appends) - parts)
            if not price:
                continue
            idx = bisect_left(jumps, e)
            assert idx
            j = jumps[idx-1]
            assert all(owner(t) == owner(e) for t in appends if t > j)
            assert live[j, slot] == (e, sum(t <= j for t in appends))
            assert price <= live[j, slot][1]
            if j == stop:
                assert slot not in stop_slots
                stop_slots.add(slot)
                counts['discarded stop charges'] += 1
                continue
            assert pos[j] != pos[j+1] and (j, slot) not in payments
            assert stop is None or e <= stop
            payments[j, slot] = price
            counts['wide charges' if stop is None else 'narrow charges'] += 1
            counts['submit itself moves'] += pos[e] != pos[e+1]
            counts['append itself carries'] += j in appends
            for threshold in range(1, price + 1):
                by_word[e, threshold] += 1
        assert len(stop_slots) <= slots
    total = sum(p for (j, _), (_, p) in live.items() if pos[j] != pos[j+1])
    assert sum(payments.values()) <= total
    for (e, threshold), ncuts in by_word.items():
        cells = sorted(pos[t] for t in closed[e][1])
        k = (threshold + 1) // 2
        assert ncuts <= cells[-k] - cells[k-1]
        counts['quantile checks'] += 1


if __name__ == '__main__':
    rng = Random(50421)
    counts = Counter()
    bits = [format(i, '05b') for i in range(32)]
    for slots, left, right in product((2, 3, 4), bits, bits):
        data = trace(slots, left, right, rng)
        counts['histories'] += 1
        audit(slots, data, None, counts)
        audit(slots, data, rng.randrange(1, len(data[0]) - 1), counts)
    assert all(v > 0 for v in counts.values())
    for key, value in sorted(counts.items()):
        print(key, value)
