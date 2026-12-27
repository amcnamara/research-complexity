"""Replay complete choices on a fixed local table. Run with assertions enabled."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


if not __debug__:
    raise RuntimeError("enable assertions")


def addressed(n):
    s = (n-1).bit_length()
    b = 1 << s
    r = n-s
    return "".join(format(x, f"0{r}b").ljust(b, "0") for x in range(1 << r)), b


def check_factors():
    cases = 0
    for n in range(4, 19):
        word, b = addressed(n)
        assert len(word) == 2**n
        # A length 3b factor has one column toggling twice.
        # Compute a b-bit mask of the twice-toggling positions.
        mask = (1 << b)-1
        expected_col = n-(b.bit_length()-1)-1
        seen = set()
        for i in range(len(word)-3*b+1):
            w = int(word[i:i+3*b], 2)
            assert w not in seen
            seen.add(w)
            x = (w ^ (w >> b)) & ((w >> b) ^ (w >> (2*b))) & mask
            assert x == 1 << (b-1-(expected_col-i) % b)
            cases += 1
    return cases


# Before the marker this one fixed relation allows each triple (move,
# flip, take) as a local choice. Next control depends on BOTH scanned
# symbols, including on stationary, nonconsuming transitions. At the
# marker it halts accepting. This is a trace test, not a sparse language.
class HeldMismatch(Exception):
    """A stationary choice would see the wrong input symbol."""


def execute(word, choices, expect=None):
    tape = set()
    pos = q = cursor = 0
    ports, old, ptr, cuts = [], [], [], [0]
    for k, (move, flip, take) in enumerate(choices):
        held = int(word[cursor])
        bit = int(pos in tape)
        ports.append((pos, q, held))
        old.append(bit)
        ptr.append(cursor)
        if expect is not None:
            port, expected_bit = expect[k]
            assert (pos, q, bit) == (port[0], port[1], expected_bit)
            if held != port[2]:
                assert not take
                raise HeldMismatch
        assert abs(move) <= 1
        if flip:
            tape.symmetric_difference_update([pos])
        q ^= held ^ bit ^ int(flip)
        pos += move
        if take:
            cursor += 1
            cuts.append(k+1)
    assert cursor == len(word)
    ports.append((pos, q, 2))
    ptr.append(cursor)
    return ports, old, ptr, cuts, tape


def script(length, rng, mode):
    # All the schedules are external witnesses of choices. The machine
    # receives neither these indices nor a copy of its input.
    moves = []
    x = 0
    for i in range(length):
        if mode == 0:
            # Singletons and neighboring cells, long holds, varying lengths.
            aim = (i // 193) % 2
            move = (aim > x) - (aim < x)
        elif mode == 1:
            # Repeated exits and reentries, changes at local epoch boundaries.
            move = 1 if x <= -6 else -1 if x >= 5 else rng.choice((-1, 0, 1))
        else:
            move = (1 if (i // 517) % 2 == 0 else -1) if i % 57 == 0 else 0
        if i % 193 == 0 or rng.random() < 0.3:
            moves.append((0, mode == 1 and i % 373 == 0, False))
        moves.append((move, mode != 0 and i % 1103 == 97, True))
        x += move
    return moves


def select(log, moves, L, stats):
    ports, _, ptr, cuts, _ = log
    pos = [p[0] for p in ports]
    last = len(moves)
    edits = [i for i, (_, changed, _) in enumerate(moves) if changed]
    dirty = set()
    # Use an ordered tree on 32 singletons with outside rays absorbed
    # into the extreme leaves. All scripted positions lie in [-14,14].
    assert -15 < min(pos) and max(pos) < 15
    units = defaultdict(list)
    for j in range(0, len(cuts)-L, L):
        a, b = cuts[j], cuts[j+L]
        if any(m[1] for m in moves[a:b]):
            dirty.add(j)
            continue
        l, r = min(pos[a:b+1]), max(pos[a:b+1])
        lo, hi, level = -16, 16, 0
        while hi-lo > 1:
            mid = (lo+hi)//2
            if r < mid:
                hi = mid
            elif l >= mid:
                lo = mid
            else:
                break
            level += 1
        units[level, lo, hi].append((a, b))
    by_level = defaultdict(list)
    stats["dirty"] += len(dirty)
    assert len(dirty) <= len(edits)
    assert sum(map(len, units.values())) + len(dirty) == (len(cuts)-1)//L

    for (level, lo, hi), rows in units.items():
        pivot = lo if hi-lo == 1 else (lo+hi)//2-1
        epochs = [0]+[i+1 for i in edits if lo <= pos[i] < hi]+[last+1]
        row = 0
        for epoch, (start, stop) in enumerate(zip(epochs, epochs[1:])):
            legal = {pivot, lo, hi-1, pos[start], pos[stop-1]}
            a = start
            while a < stop:
                if not lo <= pos[a] < hi:
                    a += 1
                    continue
                b = a
                while b+1 < stop and lo <= pos[b+1] < hi:
                    b += 1
                hits = []
                while row < len(rows) and rows[row][0] <= b:
                    u, v = rows[row]
                    assert a <= u < v <= b
                    hits.append(pos.index(pivot, u, v+1))
                    row += 1
                if hits:
                    if len(hits) < 3:
                        arcs = [(a, b)]
                        stats["whole visits"] += 1
                    else:
                        arcs = list(zip(hits[::3], hits[2::3]))
                        stats["pivot arcs"] += len(arcs)
                    assert len(hits) <= 5*len(arcs)
                    for i, j in arcs:
                        assert ptr[j]-ptr[i] >= L
                        assert pos[i] in legal and pos[j] in legal
                        assert not any(m[1] for m in moves[i:j])
                        key = (lo, hi, epoch, ports[i], ports[j])
                        by_level[level].append((i, j, key))
                a = b+1
        assert row == len(rows)
    for arcs in by_level.values():
        arcs.sort()
        assert all(x[1] <= y[0] for x, y in zip(arcs, arcs[1:]))
    return by_level


def splice(word, moves, log, arcs, replace):
    ports, old, ptr, _, final_tape = log
    # The new observed input is obtained solely by concatenating consumed words.
    order = []
    end = 0
    for idx, (i, j, _) in enumerate(arcs):
        a, b, _ = arcs[replace.get(idx, idx)]
        order.extend(range(end, i))
        order.extend(range(a, b))
        end = j
    order.extend(range(end, len(moves)))
    assert len(order) == len(moves)
    new = "".join(word[ptr[i]] for i in order if moves[i][2])
    assert len(new) == len(word)
    new_log = execute(new, [moves[i] for i in order],
                      [(ports[i], old[i]) for i in order])
    assert new_log[0][-1] == ports[-1] and new_log[-1] == final_tape
    return new

def exercise():
    stats = Counter()
    rng = Random(111118)
    for n, mode in product((11, 12, 13, 14), range(3)):
        word, b = addressed(n)
        moves = script(len(word), rng, mode)
        original = execute(word, moves)
        _, _, ptr, _, _ = original
        for arcs in select(original, moves, 3*b, stats).values():
            groups = defaultdict(list)
            weak = {}
            for i, (u, v, key) in enumerate(arcs):
                groups[key].append(i)
                # Dropping just the exit letter can allow a trailing pause
                # that reads the wrong bit on an otherwise matching visit.
                reduced = key[:-1] + (key[-1][:2],)
                if not moves[v-1][2]:
                    weak[reduced, key[-1][-1]] = i
            pairs = []
            shuffled = {}
            for group in groups.values():
                pairs.extend(zip(group[::2], group[1::2]))
                copy = group.copy()
                rng.shuffle(copy)
                shuffled.update(zip(group, copy))
            if pairs:
                stats["nontrivial levels"] += 1
                stats["pairs"] += len(pairs)
                stats["unequal"] += sum(
                    ptr[arcs[i][1]]-ptr[arcs[i][0]] != ptr[arcs[j][1]]-ptr[arcs[j][0]]
                    for i, j in pairs)
                stats["across outside edits"] += sum(
                    any(m[1] for m in moves[arcs[i][1]:arcs[j][0]]) for i, j in pairs)
                splice(word, moves, original, arcs, shuffled)
                chosen = pairs[:4]
                outcomes = set()
                for bits in product((0, 1), repeat=len(chosen)):
                    change = {}
                    for (i, j), bit in zip(chosen, bits):
                        if bit:
                            change[i], change[j] = j, i
                    outcomes.add(splice(word, moves, original, arcs, change))
                assert len(outcomes) == 2**len(chosen)
                stats["replays"] += 1+len(outcomes)
            for (key, letter), i in weak.items():
                if letter != 0 or (key, 1) not in weak:
                    continue
                j = weak[key, 1]
                try:
                    splice(word, moves, original, arcs, {i: j, j: i})
                except HeldMismatch:
                    stats["bad weak joins"] += 1
                else:
                    raise AssertionError("a trailing pause should change its observation")
    assert min(stats[name] for name in ("dirty", "unequal", "whole visits",
                                        "pivot arcs", "bad weak joins")) > 0, stats
    return dict(stats)


if __name__ == "__main__":
    print("distinct factors and phases", check_factors())
    print(exercise())
