"""Replay translated windows from just entering states on two constant phases."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def trace(rule, length):
    state = head = 0
    tape = defaultdict(int)
    snapshots = [{}]
    endpoints = [0]
    steps = []
    for phase in (0, 1):
        left = length
        while left:
            state, letter, move, advance = rule[phase, state, tape[head]]
            tape[head] = letter
            steps.append((phase, head, head+move, state, advance))
            head += move
            left -= advance
        endpoints.append(head)
        snapshots.append(dict(tape))
    return snapshots, endpoints, steps


def replay(rule, m, record):
    tape = [0] * m
    views = []
    for phase in (0, 1):
        for stage, side, state in record:
            if stage != phase:
                continue
            x = 0 if side > 0 else m-1
            while 0 <= x < m:
                state, tape[x], move, _ = rule[phase, state, tape[x]]
                x += move
        views.append(tape.copy())
    return views


def check_windows(rule, q, length, widths, stats):
    snapshots, endpoints, steps = trace(rule, length)
    low = min(min(a, b) for _, a, b, _, _ in steps)
    high = max(max(a, b) for _, a, b, _, _ in steps)
    moves = sum(a != b for _, a, b, _, _ in steps)
    stats["runs"] += 1
    stats["unit moves"] += moves
    stats["holds"] += sum(not s[4] for s in steps)
    stats["phase end exits"] += sum(a != b for i, (u, a, b, _, _) in enumerate(steps)
                                     if i+1 == len(steps) or steps[i+1][0] != u)
    for m in widths:
        records = defaultdict(list)
        for phase, a, b, state, _ in steps:
            if a != b:
                w = b if b > a else b+1-m
                assert w <= b < w+m and not w <= a < w+m
                records[w].append((phase, b-a, state))
        assert sum(map(len, records.values())) == moves
        stats["indexed entries"] += moves
        retained = {}
        for w in range(low+1-m, high+1):
            if any(w <= x < w+m for x in endpoints):
                continue
            record = tuple(records[w])
            view = replay(rule, m, record)
            assert view == [[snap.get(x, 0) for x in range(w, w+m)]
                            for snap in snapshots[1:]]
            mask = tuple(x != y for x, y in zip(*view, strict=True))
            retained[w] = record, mask
            stats["windows"] += 1
            if len({s for _, s, _ in record}) == 2:
                stats["two entry sides"] += 1
            if len({p for p, _, _ in record}) == 2:
                stats["both phases"] += 1
        diff = {x for x in range(low, high+1)
                if snapshots[1].get(x, 0) != snapshots[2].get(x, 0)}
        tips = [x for x in diff if all(x+i not in diff for i in range(1, m))]
        r = len(tips)
        starts = [x-j for x in tips for j in range(m)]
        assert len(set(starts)) == r*m
        fibers = defaultdict(list)
        for x, j in product(tips, range(m)):
            if x-j in retained:
                record, mask = retained[x-j]
                assert max(i for i, bit in enumerate(mask) if bit) == j
                fibers[record].append(j)
        for locs in fibers.values():
            assert len(set(locs)) == 1 and len(locs) <= r
        assert sum(map(len, fibers.values())) >= r*m - 3*m
        for b in range(1, 4):
            assert b*(r*m - 3*m - r*(4*q)**b) <= moves


def combinatorics():
    # Distinct gaps with arbitrary spacing, including interior holes.
    trials = 0
    for length in range(1, 12):
        for bits in product(range(2), repeat=length):
            diff = {i for i, value in enumerate(bits) if value}
            for m in range(1, min(6, length)+1):
                tips = [x for x in diff if all(x+i not in diff for i in range(1, m))]
                starts = {x-j for x in tips for j in range(m)}
                assert len(starts) == len(tips)*m
                freq = Counter(max(y-w for y in diff if w <= y < w+m) for w in starts)
                assert all(freq[j] == len(tips) for j in range(m))
                trials += 1
    print("arbitrary mask and width cases", trials)


def pricing():
    cases = 0
    for q, exp, logm in product((2, 31, 2048), (1024, 4096), (64, 128, 256)):
        B, m = 1 << exp, 1 << logm
        p = 8
        r = B // (p*m)
        b = 0
        while 4*(4*q)**(b+1) <= m:
            b += 1
        lower = b*(r*m-3*m-r*(4*q)**b)
        assert lower >= b*r*m//2
        assert lower > 6*B//p or b < 12
        cases += 1
    print("integer gap price cases", cases)


def main():
    rng = Random(2837)
    stats = Counter()
    for i in range(260):
        q = 2+i % 9
        bias = i % 2
        rule = {}
        for phase, state, symbol in product(range(2), range(q), range(3)):
            next_state = (state+1) % q
            move = rng.choice([-1, 0, 1, 2*bias-1])
            advance = next_state == 0 or rng.randrange(4) == 0
            rule[phase, state, symbol] = next_state, rng.randint(0, 2), move, advance
        check_windows(rule, q, 8+i % 56, (1, 2, 4, 8, 13), stats)
    assert stats["both phases"] and stats["two entry sides"]
    print(dict(sorted(stats.items())))
    combinatorics()
    pricing()


if __name__ == "__main__":
    main()
