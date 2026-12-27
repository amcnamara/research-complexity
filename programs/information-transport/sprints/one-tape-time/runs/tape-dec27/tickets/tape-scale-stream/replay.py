"""Finite controls for cut.md and travel.md. Standard library, no MCSP decisions."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby, product


@dataclass(frozen=True)
class Step:
    before: tuple
    after: tuple
    read: int
    write: int
    emission: tuple


def initial(h):
    return (h * h + h + 1) % 5 < 3


def run(word, script, early, detour):
    """A finite unrolled control. C consumes, P pauses, R returns a late bit.

    A one bit causes a delay or a detour writing on a neighbor. Early mode
    prints a zero at each consumption of a one, postponing a zero for a zero
    until the next instruction. The register pending records one such debt.
    """
    tape, trace, output = {}, [], []
    i = j = phase = pending = 0
    head = script[0][0]

    def public():
        sym = word[i] if i < len(word) else 2
        return (j, phase, pending, head, i, sym, len(output))

    while j < len(script):
        before = public()
        _, _, _, h, _, sym, _ = before
        assert phase == 3 or script[j][0] + (phase == 2) == h
        op = script[j][1]
        old = tape.get(h, int(initial(h)))
        new = old
        emit = ()
        if phase == 3:
            head = script[j][0]
            phase = 0
        elif phase == 0 and sym == 1:
            phase = 1
            if detour and j % 3 == 1:
                phase = 2
                head += 1
        elif phase == 2:
            phase = 1
            head -= 1
            new ^= 1
            if op == "C" and not early:
                # Consume on the detour, so local counts depend on the word.
                i += 1
                j += 1
                phase = 0
                if j < len(script) and script[j][0] != head:
                    phase = 3
        else:
            phase = 0
            if pending:
                emit = (0,)
                pending = 0
            if op == "C":
                assert sym < 2
                new ^= sym
                i += 1
                if early:
                    if sym == 1:
                        emit += (0,)
                    else:
                        pending = 1
            elif op == "P":
                if sym < 2:
                    new = sym
            else:
                assert op == "R" and sym == 2 and j == len(script) - 1
                emit += (old,)
            j += 1
            if j < len(script):
                head = script[j][0]
        assert abs(h - head) <= 1
        tape[h] = new
        output.extend(emit)
        trace.append(Step(before, public(), old, new, emit))
    assert i == len(word)
    assert len(output) == 1 + early * len(word)
    return tuple(output), tuple(trace)


def partition(trace, width, k, stats):
    """Use actual old heads. All snapshots are reconstructed by writing the tape."""
    moves = sum(s.before[3] != s.after[3] for s in trace)

    def slab(h):
        return (h + shift) // width

    prices = []
    for shift in range(width):
        prices.append(sum(slab(s.before[3]) != slab(s.after[3]) for s in trace))
    assert sum(prices) == moves
    shift = prices.index(min(prices))
    counts, labels = Counter(), []
    for s in trace:
        u = slab(s.before[3])
        labels.append((u, counts[u] // k))
        counts[u] += s.after[4] - s.before[4]
    visits = [(p, tuple(ii)) for p, ii in groupby(range(len(trace)), labels.__getitem__)]
    L = sum(counts.values())
    assert len(visits) <= 1 + moves // width + L // k
    nbits = Counter()
    pieces = defaultdict(list)
    for v, (p, ii) in enumerate(visits):
        pieces[p].append(v)
        nbits[p] += trace[ii[-1]].after[4] - trace[ii[0]].before[4]
    pack = {}
    b = size = 0
    for p in pieces:  # first visit order
        assert nbits[p] <= k
        pack[p] = b
        size += nbits[p]
        if size >= k:
            b += 1
            size = 0
    assert len(set(pack.values())) <= 1 + L // k
    rows = defaultdict(list)
    tape = {}
    used = set()
    snapshots = 0

    def snapshot(u):
        start = u * width - shift
        return tuple(tape.get(h, int(initial(h))) for h in range(start, start + width))

    for v, (p, ii) in enumerate(visits):
        u, idx = p
        start = trace[ii[0]].before
        end = trace[ii[-1]].after
        incoming = snapshot(u) if v == pieces[p][0] and idx > 0 else None
        for t in ii:
            s = trace[t]
            assert slab(s.before[3]) == u
            assert s.read == tape.get(s.before[3], int(initial(s.before[3])))
            tape[s.before[3]] = s.write
        outgoing = snapshot(u) if v == pieces[p][-1] and (u, idx + 1) in pieces else None
        snapshots += (incoming is not None) + (outgoing is not None)
        header = (shift, p, start, end, incoming, outgoing)
        rows[pack[p]].append((v, header, tuple(trace[t] for t in ii)))
        stats["empty visits"] += start[4] == end[4]
    assert snapshots <= 2 * (L // k)
    stats["snapshots"] += snapshots
    stats["disconnected pieces"] += sum(len(x) > 1 for x in pieces.values())
    result = []
    for items in rows.values():
        ids, headers, steps = zip(*items)
        positions = tuple(i for _, _, st, en, _, _ in headers for i in range(st[4], en[4]))
        assert len(positions) <= 2 * k and used.isdisjoint(positions)
        used.update(positions)
        stats["mixed slabs"] += len({h[1][0] for h in headers}) > 1
        result.append((headers, positions, ids, steps))
    assert used == set(range(L))
    return result


def exercise(script, width, k, early, detour, stats):
    L = sum(action == "C" for _, action in script)
    pool = defaultdict(dict)
    refs = {}
    shapes = set()
    for word in product((0, 1), repeat=L):
        y, trace = run(word, script, early, detour)
        packets = partition(trace, width, k, stats)
        shapes.add(tuple(h for h, _ in groupby(step.before[3] for step in trace)))
        key = []
        for rec, indices, ids, steps in packets:
            subword = tuple(word[i] for i in indices)
            pool[y, rec][subword] = (steps, len(packets))
            key.append((rec, indices, ids))
        refs[y, tuple(key)] = trace
        stats["inputs"] += 1
    assert (len(shapes) > 1) == detour
    stats["head schedules by script"] += len(shapes)
    # A single reference per distinct ordered record tuple suffices.
    for (y, key), trace in refs.items():
        choices = [pool[y, rec].items() for rec, _, _ in key]
        stats["products with multiple varying packets"] += sum(len(c) > 1 for c in choices) > 1
        images = set()
        for pick in product(*choices):
            hybrid = [None] * L
            schedule = {}
            for (_, positions, ids), (subword, (steps, np)) in zip(key, pick, strict=True):
                stats["different donor packet count"] += np != len(key)
                for i, bit in zip(positions, subword, strict=True):
                    hybrid[i] = bit
                schedule.update(zip(ids, steps, strict=True))
            hybrid = tuple(hybrid)
            assert hybrid not in images
            images.add(hybrid)
            replay = tuple(s for j in range(len(schedule)) for s in schedule[j])
            stats["duration changes"] += len(replay) != len(trace)
            assert run(hybrid, script, early, detour) == (y, replay)
            stats["hybrids"] += 1
        stats["references"] += 1


def cut_checks():
    # Any collision of labels at two prefixes of length <= e forces equality
    # of their emitted lengths if the cross itself still has total length M.
    count = 0
    for M in range(1, 6):
        words = list(product((0, 1), repeat=M))
        for x, y in product(words, repeat=2):
            for e in range(M + 1):
                if x[:e] != y[:e]:
                    continue
                for i, j in product(range(e + 1), repeat=2):
                    cross = x[:i] + y[j:]
                    assert (len(cross) == M) == (i == j)
                    if len(cross) == M:
                        assert cross == y
                    count += 1
    return count


def main():
    stats = Counter()
    scripts = [
        (2, 2, [0, 1, 2, 3, 3, 2, 1, 0, -1, -2, -1, 0, 1], "CCPCPCCCPCCPR"),
        (2, 3, [0, 1, 2, 3, 2, 1, 0, -1, -2, -3, -2, -1, 0, 1, 2, 3, 2, 1, 0],
         "CPCPCPCCPCCPCCPCPPR"),
        (3, 2, list(range(8)) + list(range(7, -1, -1)), "CCCCCCCCPPPPPPPR"),
    ]
    for w, k, heads, ops in scripts:
        for early in (False, True):
            for detour in (False, True):
                exercise(list(zip(heads, ops, strict=True)), w, k, early, detour, stats)
    for label in ("duration changes", "mixed slabs", "disconnected pieces", "empty visits",
                  "different donor packet count", "snapshots", "products with multiple varying packets"):
        assert stats[label] > 0, label
    print("fixed-length crosses", cut_checks())
    for label in sorted(stats):
        print(label, stats[label])


if __name__ == "__main__":
    main()
