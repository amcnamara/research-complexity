"""Adverse tests for the inverse map in tiny.md. No membership predicate."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import product
from random import Random

from labels import prescribed


def execute(mode, word, coins):
    """Feed a coin to each step, including the ignored setup tosses."""
    tape = {}
    changes, positions, offsets, states = [], [], [], []
    pos = ptr = step = parity = streak = 0
    direction = 1
    setup = [] if mode == "blank" else [-1]*3 + [1]*6 + [-1]
    while ptr < len(word):
        positions.append(pos)
        offsets.append(ptr)
        bit = int(word[ptr])
        states.append((min(step, len(setup)), parity, streak, direction, bit))
        symbol = tape.get(pos, 0)
        toss = coins[step]
        if step < len(setup):
            if step in (3, 9):
                tape[pos] = 1
                changes.append((step, pos, 1))
            pos += setup[step]
        else:
            parity ^= bit ^ (symbol & 1)
            if toss:
                ptr += 1
                streak = 0
            elif mode == "blank":
                pos += 2*bit-1
            elif mode == "whole" and streak < 4:
                streak += 1
            else:
                streak = 0
                if symbol:
                    direction *= -1
                    if mode == "whole" and direction == 1:
                        tape[pos] ^= 2
                        changes.append((step, pos, tape[pos]))
                pos += direction
        step += 1
    positions.append(pos)
    offsets.append(ptr)
    states.append(("halt", parity))
    return positions, offsets, states, changes


def walls(trace):
    locations = sorted({p for _, p, _ in trace[3]})
    left, right = locations
    return (left+right)//2, right


def pairs(mode, trace, L):
    x, a, q, changes = trace
    cuts = [bisect_left(a, i) for i in range(0, a[-1]+1, L)]
    units = list(zip(cuts, cuts[1:]))
    if mode == "blank":
        slots = units
    elif mode == "pivot":
        pivot, _ = walls(trace)
        assert changes[-1][0] < cuts[1]
        hits = [x.index(pivot, i, j+1) for i, j in units[1:] if pivot in x[i:j+1]]
        slots = list(zip(hits[::3], hits[2::3]))
    else:
        pivot, right = walls(trace)
        assert all(p < pivot for _, p, _ in changes[2:])
        # Use the fixed right interval only after both wall writes.
        slots = []
        i = changes[1][0]+1
        while i < len(a):
            if not pivot <= x[i] <= right:
                i += 1
                continue
            j = i
            while j+1 < len(a) and pivot <= x[j+1] <= right:
                j += 1
            if a[j]-a[i] >= L:
                slots.append((i, j))
            i = j+1
    classes = defaultdict(list)
    for i, j in slots[::2]:
        assert a[j]-a[i] >= L
        if mode == "blank":
            assert j < len(a)-1
            key = (q[i][:-1], q[j][:-1], x[j]-x[i])
        else:
            key = (x[i], q[i], x[j], q[j])
        classes[key].append((i, j))
    candidates = [pair for seq in classes.values() for pair in zip(seq[::2], seq[1::2])]
    # Prefer adverse trials with different input and temporal lengths.
    def score(pair):
        (i, j), (k, m) = pair
        return (a[j]-a[i] != a[m]-a[k], j-i != m-k, abs(x[i]-x[k]))
    return sorted(candidates, key=score, reverse=True)[:3]


def transpose(stream, spans, perm):
    """Permute both endpoints of every selected segment as one piece."""
    result = []
    cursor = 0
    for (i, j), donor in zip(spans, perm):
        assert cursor <= i < j
        s, t = spans[donor]
        result.extend((stream[cursor:i], stream[s:t]))
        cursor = j
    result.append(stream[cursor:])
    return stream[:0].join(result)


def invert_cuts(mode, target, description, perm):
    # Reconstruct using target trace, original input spans and permutation.
    # There are no times, coordinates or control records in description.
    x, a, _, changes = target
    if mode != "blank":
        pivot, right = walls(target)
    barriers = {t for t, _, _ in changes}
    recovered = []
    shift = 0
    for (u, v), donor in zip(description, perm):
        s, t = description[donor]
        start = u+shift
        end = start+(t-s)
        shift = end-v
        if mode == "whole":
            i = bisect_left(a, start+1)-1
            j = i+1
            assert pivot <= x[i] <= right and pivot <= x[j] <= right
            while i and i-1 not in barriers and pivot <= x[i-1] <= right:
                i -= 1
            while j+1 < len(a) and j not in barriers and pivot <= x[j+1] <= right:
                j += 1
        else:
            i, j = bisect_left(a, start), bisect_left(a, end)
            if mode == "pivot":
                i = x.index(pivot, i)
                j = x.index(pivot, j)
        assert (a[i], a[j]) == (start, end)
        recovered.append((i, j))
    assert shift == 0
    return recovered


def exercise(mode, n, seed, stats):
    word = prescribed(n)
    L = 3 << (n-1).bit_length()
    rng = Random(seed)
    tosses = bytes(rng.getrandbits(1) for _ in range(4*len(word)))
    source = execute(mode, word, tosses)
    x, a, _, changes = source
    tosses = tosses[:len(a)-1]
    selected = pairs(mode, source, L)
    assert selected, (mode, n, seed)
    spans = sorted(span for pair in selected for span in pair)
    description = [(a[i], a[j]) for i, j in spans]
    assert all(s-v >= L for (_, v), (s, _) in zip(description, description[1:]))
    words = set()
    for mask in product(range(2), repeat=len(selected)):
        perm = list(range(len(spans)))
        for ((i, j), (k, m)), use in zip(selected, mask):
            if use:
                l, r = spans.index((i, j)), spans.index((k, m))
                perm[l], perm[r] = r, l
                stats["pairs swapped"] += 1
                stats["different durations"] += j-i != m-k
                stats["different advances"] += a[j]-a[i] != a[m]-a[k]
                stats["translated"] += x[i] != x[k]
                stats["intervening edits"] += any(j <= e < k for e, _, _ in changes)
                if mode != "blank":
                    stats["paused cuts"] += sum(a[t] == a[t-1] for t in (i, j, k, m))
        target_word = transpose(word, description, perm)
        target_tosses = transpose(tosses, spans, perm)
        assert len(target_word) == len(word) and target_word not in words
        words.add(target_word)
        target = execute(mode, target_word, target_tosses)
        assert len(target[1])-1 == len(tosses) == len(target_tosses)
        assert [e[1:] for e in target[3]] == [e[1:] for e in changes]
        inverse = invert_cuts(mode, target, description, perm)
        assert transpose(target_tosses, inverse, perm) == tosses
        target_offsets = [(target[1][i], target[1][j]) for i, j in inverse]
        assert transpose(target_word, target_offsets, perm) == word
        stats["masks"] += 1


if __name__ == "__main__":
    for mode in ("blank", "pivot", "whole"):
        stats = Counter()
        for n in (12, 13, 14):
            for seed in range(3):
                exercise(mode, n, seed, stats)
        print(mode, dict(stats))
        assert stats["different durations"]
        if mode == "blank":
            assert stats["translated"]
        else:
            assert stats["different advances"] and stats["paused cuts"]
        if mode == "whole":
            assert stats["intervening edits"]
